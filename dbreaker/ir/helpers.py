"""Funciones disponibles dentro de un handler del IR.

Tienen semántica Oracle (no Python) cuando ambas difieren: el redondeo es
"half away from zero", la conversión número->texto imita la implícita de
Oracle, etc. Cada una tiene su equivalente en el esquema ``compat`` de
PostgreSQL (ver ``dbreaker.generate.compat``).
"""
from __future__ import annotations

import calendar
from datetime import datetime, timedelta
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal


class AppError(Exception):
    """Error de aplicación observable (RAISE_APPLICATION_ERROR o ORA-nnnnn)."""

    def __init__(self, code: int, message: str):
        super().__init__(f"{code}: {message}")
        self.code = int(code)
        self.message = message


def fail(code, message):
    """Lanza un error de aplicación: equivale a RAISE_APPLICATION_ERROR."""
    raise AppError(int(code), str(message))


def _d(x) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))


def rnd(x, n=0):
    """ROUND numérico de Oracle (half away from zero). NULL -> NULL."""
    if x is None:
        return None
    return _d(x).quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_HALF_UP)


def trunc(x, n=0):
    """TRUNC numérico. NULL -> NULL."""
    if x is None:
        return None
    return _d(x).quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_DOWN)


def nvl(a, b):
    return b if a is None else a


def trunc_date(d):
    """TRUNC(fecha): medianoche del mismo día."""
    if d is None:
        return None
    return datetime(d.year, d.month, d.day)


def last_day(d):
    """LAST_DAY(fecha): último día del mes, conservando la hora."""
    if d is None:
        return None
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def add_days(d, n):
    """fecha + n (n puede ser fraccionario, como en Oracle)."""
    if d is None or n is None:
        return None
    return d + timedelta(days=float(_d(n)))


def add_months(d, n):
    """ADD_MONTHS de Oracle (fin de mes se mantiene en fin de mes)."""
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
    """a - b en días (Decimal, puede ser fraccionario), como resta de DATE."""
    if a is None or b is None:
        return None
    delta = a - b
    return Decimal(delta.days) + Decimal(delta.seconds) / Decimal(86400)


def to_char(x):
    """Conversión implícita de Oracle número->texto ('0.5' -> '.5', '100.00' -> '100')."""
    if x is None:
        return None
    if isinstance(x, str):
        return x
    if isinstance(x, datetime):
        raise TypeError("to_char de fechas no soportado en el IR; formatee explícitamente")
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
    """Hora del día 0-23 (TO_CHAR(d, 'HH24'))."""
    return None if d is None else Decimal(d.hour)


def iso_dow(d):
    """Día de la semana ISO: 1=lunes ... 7=domingo (independiente de NLS)."""
    return None if d is None else Decimal(d.isoweekday())


def length(s):
    """LENGTH de Oracle: NULL (y '') -> NULL."""
    return None if s is None or s == "" else Decimal(len(s))


def substr(s, start, n=None):
    """SUBSTR de Oracle (1-based; 0 se trata como 1; negativo cuenta desde el final)."""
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
# Semántica SQL (lógica trivalente) para el código del handler. El parser del
# IR reescribe operadores y comparaciones para llamar a estas funciones, de
# modo que None se comporte como NULL igual que en Oracle y en el PL/pgSQL.
# --------------------------------------------------------------------------
def _is_col(x):
    return type(x).__name__ == "Col"


def _add(a, b):
    if _is_col(a) or _is_col(b):
        return a + b
    if isinstance(a, str) or isinstance(b, str):
        return (a or "") + (b or "") or None  # || de Oracle ignora NULL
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
    """LEAST de Oracle: NULL si algún argumento es NULL."""
    return None if any(x is None for x in a) else min(a)


def greatest(*a):
    return None if any(x is None for x in a) else max(a)


def _range(*a):
    return range(*(int(x) for x in a))


def _fs(x):
    """Interpolación en f-strings con semántica Oracle: NULL -> '' y números como to_char."""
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
