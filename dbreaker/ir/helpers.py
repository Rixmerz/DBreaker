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


# --------------------------------------------------------------------------
# Text, date and number functions (Oracle semantics: '' is NULL, NULL in -> NULL out)
# --------------------------------------------------------------------------
def _nz(s):
    return None if s == "" else s


def upper(s):
    return None if s is None else _nz(s.upper())


def lower(s):
    return None if s is None else _nz(s.lower())


def trim(s):
    return None if s is None else _nz(s.strip(" "))


def ltrim(s, chars=" "):
    return None if s is None or chars is None else _nz(s.lstrip(chars))


def rtrim(s, chars=" "):
    return None if s is None or chars is None else _nz(s.rstrip(chars))


def replace(s, old, new=None):
    """REPLACE(s, old[, new]): NULL old leaves s unchanged; NULL new removes old."""
    if s is None:
        return None
    if not old:
        return s
    return _nz(s.replace(old, new or ""))


def instr(s, sub, start=1, occurrence=1):
    """INSTR: 1-based position of the occurrence-th `sub` from `start` (0 if absent)."""
    if s is None or sub is None or start is None or occurrence is None:
        return None
    start, occurrence = int(start), int(occurrence)
    if start < 1 or occurrence < 1:
        raise AppError(-1428, "argument is out of range")
    pos = start - 1
    for _ in range(occurrence):
        pos = s.find(sub, pos)
        if pos < 0:
            return Decimal(0)
        pos += 1
    return Decimal(pos)


def lpad(s, n, pad=" "):
    if s is None or n is None or pad is None:
        return None
    n = int(n)
    if n <= 0:
        return None
    if len(s) >= n:
        return s[:n]
    fill = (pad * n)[: n - len(s)]
    return fill + s


def rpad(s, n, pad=" "):
    if s is None or n is None or pad is None:
        return None
    n = int(n)
    if n <= 0:
        return None
    if len(s) >= n:
        return s[:n]
    return s + (pad * n)[: n - len(s)]


def to_number(s):
    if s is None:
        return None
    if isinstance(s, Decimal):
        return s
    try:
        return Decimal(str(s).strip())
    except Exception:  # noqa: BLE001
        raise AppError(-1722, "invalid number") from None


def ceil(x):
    return None if x is None else _d(x).to_integral_value(rounding="ROUND_CEILING")


def floor(x):
    return None if x is None else _d(x).to_integral_value(rounding="ROUND_FLOOR")


def sign(x):
    return None if x is None else Decimal((x > 0) - (x < 0))


def power(x, y):
    if x is None or y is None:
        return None
    return _d(x) ** _d(y)


def mod(a, b):
    """MOD of Oracle: a - b*TRUNC(a/b); MOD(a, 0) = a."""
    if a is None or b is None:
        return None
    a, b = _d(a), _d(b)
    if b == 0:
        return a
    return a - b * (a / b).to_integral_value(rounding="ROUND_DOWN")


def nvl2(a, b, c):
    return c if a is None else b


def decode(x, *pairs):
    """DECODE(x, s1, r1, s2, r2, ..., [default]): NULL matches NULL (unlike '=')."""
    default = pairs[-1] if len(pairs) % 2 else None
    for i in range(0, len(pairs) - 1, 2):
        s = pairs[i]
        if (x is None and s is None) or (x is not None and s is not None and x == s):
            return pairs[i + 1]
    return default


_MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
DATE_TOKENS = ["YYYY", "HH24", "MON", "DY", "YY", "MM", "DD", "HH", "MI", "SS"]


def _tokens(fmt: str) -> list[str]:
    out, i = [], 0
    while i < len(fmt):
        for tok in DATE_TOKENS:
            if fmt[i:i + len(tok)].upper() == tok:
                out.append(tok)
                i += len(tok)
                break
        else:
            out.append(fmt[i])
            i += 1
    return out


def to_char_date(d, fmt):
    """TO_CHAR(date, fmt) for YYYY YY MM MON DD DY HH24 HH MI SS (NLS English)."""
    if d is None or fmt is None:
        return None
    out = []
    for t in _tokens(fmt):
        out.append({
            "YYYY": f"{d.year:04d}", "YY": f"{d.year % 100:02d}", "MM": f"{d.month:02d}",
            "MON": _MONTHS[d.month - 1], "DD": f"{d.day:02d}", "DY": _DAYS[d.weekday()],
            "HH24": f"{d.hour:02d}", "HH": f"{(d.hour % 12) or 12:02d}", "MI": f"{d.minute:02d}",
            "SS": f"{d.second:02d}"}.get(t, t))
    return _nz("".join(out))


def to_date(s, fmt):
    """TO_DATE(s, fmt) for the same mask elements as to_char_date."""
    if s is None or fmt is None:
        return None
    vals = {"YYYY": 1, "MM": 1, "DD": 1, "HH24": 0, "MI": 0, "SS": 0}
    i = 0
    try:
        for t in _tokens(fmt):
            if t == "MON":
                vals["MM"] = _MONTHS.index(s[i:i + 3].upper()) + 1
                i += 3
            elif t in ("YYYY", "YY", "MM", "DD", "HH24", "HH", "MI", "SS"):
                n = 4 if t == "YYYY" else 2
                vals["HH24" if t == "HH" else ("YYYY" if t == "YY" else t)] = int(s[i:i + n]) + (2000 if t == "YY" else 0)
                i += n
            else:
                i += len(t)
        return datetime(vals["YYYY"], vals["MM"], vals["DD"], vals["HH24"], vals["MI"], vals["SS"])
    except (ValueError, IndexError):
        raise AppError(-1861, "literal does not match format string") from None


def months_between(a, b):
    """MONTHS_BETWEEN of Oracle (31-day month for the fractional part)."""
    if a is None or b is None:
        return None
    months = (a.year - b.year) * 12 + (a.month - b.month)
    if a.day == b.day or (last_day(a).day == a.day and last_day(b).day == b.day):
        return Decimal(months)
    secs = (a.day - b.day) * 86400 + (a.hour - b.hour) * 3600 + (a.minute - b.minute) * 60 + (a.second - b.second)
    # one single division, as the PL/pgSQL compat version does (same 38-digit rounding)
    return (Decimal(months) * Decimal(86400 * 31) + Decimal(secs)) / Decimal(86400 * 31)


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
    "upper": upper, "lower": lower, "trim": trim, "ltrim": ltrim, "rtrim": rtrim,
    "replace": replace, "instr": instr, "lpad": lpad, "rpad": rpad, "to_number": to_number,
    "ceil": ceil, "floor": floor, "sign": sign, "power": power, "mod": mod,
    "nvl2": nvl2, "decode": decode, "to_char_date": to_char_date, "to_date": to_date,
    "months_between": months_between,
    "abs": abs,
    "min": least,
    "max": greatest,
    "_add": _add, "_sub": _sub, "_mul": _mul, "_div": _div, "_mod": _mod, "_neg": _neg,
    "_cmp": _cmp, "_in": _in, "_and": _and, "_or": _or, "_not": _not,
    "Decimal": Decimal,
}
