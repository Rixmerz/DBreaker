"""Functions available inside an IR handler.

They follow Oracle semantics (not Python) wherever the two differ: rounding is
"half away from zero", number->text conversion mimics Oracle's implicit
conversion, etc. Each one has its counterpart in the PostgreSQL ``compat``
schema (see ``dbreaker.generate.compat``).
"""
from __future__ import annotations

import calendar
from datetime import datetime, timedelta
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


class AppError(Exception):
    """Observable application error (RAISE_APPLICATION_ERROR or ORA-nnnnn)."""

    def __init__(self, code: int, message: str):
        super().__init__(f"{code}: {message}")
        self.code = int(code)
        self.message = message


def fail(code, message):
    """Raise an application error: equivalent to RAISE_APPLICATION_ERROR."""
    raise AppError(int(code), str(message))


def _d(x) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))


def rnd(x, n=0):
    """Oracle numeric ROUND (half away from zero). NULL -> NULL."""
    if x is None:
        return None
    return _d(x).quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_HALF_UP)


def trunc(x, n=0):
    """Numeric TRUNC. NULL -> NULL."""
    if x is None:
        return None
    return _d(x).quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_DOWN)


def nvl(a, b):
    return b if a is None else a


def trunc_date(d):
    """TRUNC(date): midnight of the same day."""
    if d is None:
        return None
    return datetime(d.year, d.month, d.day)


def last_day(d):
    """LAST_DAY(date): last day of the month, keeping the time of day."""
    if d is None:
        return None
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def add_days(d, n):
    """date + n (n may be fractional, as in Oracle)."""
    if d is None or n is None:
        return None
    return d + timedelta(days=float(_d(n)))


def add_months(d, n):
    """Oracle ADD_MONTHS (end of month stays at end of month)."""
    if d is None or n is None:
        return None
    n = int(_d(n))
    y, m = divmod(d.month - 1 + n, 12)
    y += d.year
    m += 1
    last_src = calendar.monthrange(d.year, d.month)[1]
    last_dst = calendar.monthrange(y, m)[1]
    day = last_dst if d.day == last_src else min(d.day, last_dst)
    return d.replace(year=y, month=m, day=day)


def days_between(a, b):
    """a - b in days (Decimal, may be fractional), like DATE subtraction."""
    if a is None or b is None:
        return None
    delta = a - b
    return Decimal(delta.days) + Decimal(delta.seconds) / Decimal(86400)


def to_char(x):
    """Oracle implicit number->text conversion ('0.5' -> '.5', '100.00' -> '100')."""
    if x is None:
        return None
    if isinstance(x, str):
        return x
    if isinstance(x, datetime):
        raise TypeError("to_char of dates is not supported in the IR; format explicitly")
    v = _d(x)
    if v == 0:
        return "0"
    s = format(v.normalize(), "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s.startswith("0."):
        s = s[1:]
    elif s.startswith("-0."):
        s = "-" + s[2:]
    return s


def hour(d):
    """Hour of day 0-23 (TO_CHAR(d, 'HH24'))."""
    return None if d is None else Decimal(d.hour)


def iso_dow(d):
    """ISO day of week: 1=Monday ... 7=Sunday (NLS-independent)."""
    return None if d is None else Decimal(d.isoweekday())


EXTRACT_PARTS = ("year", "month", "day", "hour", "minute", "second", "isodow")


def extract(d, part):
    """EXTRACT(part FROM d): year, month, day, hour, minute, second or isodow (1=Monday)."""
    if d is None:
        return None
    part = str(part).lower()
    if part not in EXTRACT_PARTS:
        raise ValueError(f"extract: unknown part {part!r} (valid: {', '.join(EXTRACT_PARTS)})")
    if part == "isodow":
        return Decimal(d.isoweekday())
    return Decimal(getattr(d, part))


def length(s):
    """Oracle LENGTH: NULL (and '') -> NULL."""
    return None if s is None or s == "" else Decimal(len(s))


def substr(s, start, n=None):
    """Oracle SUBSTR (1-based; 0 is treated as 1; negative counts from the end)."""
    if s is None or start is None:
        return None
    start = int(start)
    if start == 0:
        start = 1
    i = start - 1 if start > 0 else len(s) + start
    if i < 0 or i >= len(s):
        return None
    if n is None:
        out = s[i:]
    else:
        n = int(n)
        if n < 1:
            return None
        out = s[i:i + n]
    return out or None


# --------------------------------------------------------------------------
# SQL semantics (three-valued logic) for handler code. The IR parser rewrites
# operators and comparisons to call these functions, so that None behaves
# like NULL, just as in Oracle and in the generated PL/pgSQL.
# --------------------------------------------------------------------------
def _is_col(x):
    return type(x).__name__ == "Col"


def _add(a, b):
    if _is_col(a) or _is_col(b):
        return a + b
    if isinstance(a, str) or isinstance(b, str):
        return (a or "") + (b or "") or None  # Oracle's || ignores NULL
    return None if a is None or b is None else a + b


def _arith(op):
    def f(a, b):
        if _is_col(a) or _is_col(b):
            return op(a, b)
        return None if a is None or b is None else op(a, b)
    return f


_sub = _arith(lambda a, b: a - b)
_mul = _arith(lambda a, b: a * b)
_div = _arith(lambda a, b: a / b)
_mod = _arith(lambda a, b: a % b)


def _neg(a):
    return None if a is None else -a


def _cmp(op, a, b):
    if a is None or b is None:
        return None
    if op == "eq":
        return a == b
    if op == "ne":
        return a != b
    return {"lt": a < b, "le": a <= b, "gt": a > b, "ge": a >= b}[op]


def _in(a, items, negate=False):
    if a is None:
        return None
    if any(x is not None and a == x for x in items):
        return not negate
    if any(x is None for x in items):
        return None
    return negate


def _and(*thunks):
    unknown = False
    for t in thunks:
        v = t()
        if v is False or (v is not None and not v):
            return False
        if v is None:
            unknown = True
    return None if unknown else True


def _or(*thunks):
    unknown = False
    for t in thunks:
        v = t()
        if v is None:
            unknown = True
        elif v:
            return True
    return None if unknown else False


def _not(a):
    return None if a is None else not a


def least(*a):
    """Oracle LEAST: NULL if any argument is NULL."""
    return None if any(x is None for x in a) else min(a)


def greatest(*a):
    return None if any(x is None for x in a) else max(a)


def _range(*a):
    return range(*(int(x) for x in a))


def _fs(x):
    """f-string interpolation with Oracle semantics: NULL -> '' and numbers as to_char."""
    if x is None:
        return ""
    if isinstance(x, (Decimal, int, float)) and not isinstance(x, bool):
        return to_char(x)
    return str(x)


HELPERS = {
    "_fs": _fs,
    "fail": fail,
    "rnd": rnd,
    "trunc": trunc,
    "nvl": nvl,
    "trunc_date": trunc_date,
    "last_day": last_day,
    "add_days": add_days,
    "add_months": add_months,
    "days_between": days_between,
    "to_char": to_char,
    "hour": hour,
    "extract": extract,
    "iso_dow": iso_dow,
    "length": length,
    "substr": substr,
    "range": _range,
    "abs": abs,
    "min": least,
    "max": greatest,
    "_add": _add, "_sub": _sub, "_mul": _mul, "_div": _div, "_mod": _mod, "_neg": _neg,
    "_cmp": _cmp, "_in": _in, "_and": _and, "_or": _or, "_not": _not,
    "Decimal": Decimal,
}
