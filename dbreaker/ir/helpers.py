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
    "abs": abs,
    "min": min,
    "max": max,
    "Decimal": Decimal,
}
