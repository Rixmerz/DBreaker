"""Normalized SQL values and their JSON encoding.

All components work with the same value domain:
``None`` (NULL), ``Decimal`` (NUMBER), ``str`` (VARCHAR2/CHAR),
``datetime`` (DATE, second precision) and ``bool`` (IR only).
"""
from __future__ import annotations

import decimal
from datetime import date, datetime
from decimal import Decimal
from typing import Any

# Oracle NUMBER has 38 digits of precision; the IR uses the same.
CTX = decimal.Context(prec=38, rounding=decimal.ROUND_HALF_UP)
decimal.setcontext(CTX)


def norm(v: Any) -> Any:
    """Bring a value from any driver into the common domain."""
    if v is None or isinstance(v, (str, bool)):
        return None if v == "" else v
    if isinstance(v, Decimal):
        return v
    if isinstance(v, int):
        return Decimal(v)
    if isinstance(v, float):
        return Decimal(repr(v))
    if isinstance(v, datetime):
        return v.replace(microsecond=0, tzinfo=None)
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day)
    raise TypeError(f"unsupported value type: {type(v).__name__}")


def canon(v: Any) -> Any:
    """Hashable canonical form for comparison (100.00 == 100)."""
    if isinstance(v, Decimal):
        if v == v.to_integral_value():
            return ("n", str(v.quantize(Decimal(1))))
        return ("n", str(v.normalize()))
    if isinstance(v, datetime):
        return ("t", v.isoformat())
    if isinstance(v, bool):
        return ("b", v)
    return v


def same(a: Any, b: Any) -> bool:
    return canon(norm_any(a)) == canon(norm_any(b))


def norm_any(v: Any) -> Any:
    try:
        return norm(v)
    except TypeError:
        return v


def encode(v: Any) -> Any:
    """Value -> JSON."""
    if isinstance(v, bool) or v is None or isinstance(v, str):
        return v
    if isinstance(v, Decimal):
        return {"$n": str(v)}
    if isinstance(v, datetime):
        return {"$t": v.isoformat()}
    if isinstance(v, dict):
        return {k: encode(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [encode(x) for x in v]
    if isinstance(v, (int, float)):
        return {"$n": str(norm(v))}
    raise TypeError(f"cannot encode {type(v).__name__}")


def decode(v: Any) -> Any:
    """JSON -> value."""
    if isinstance(v, dict):
        if set(v) == {"$n"}:
            return Decimal(v["$n"])
        if set(v) == {"$t"}:
            return datetime.fromisoformat(v["$t"])
        return {k: decode(x) for k, x in v.items()}
    if isinstance(v, list):
        return [decode(x) for x in v]
    return v


def show(v: Any) -> str:
    """Compact, readable representation for prompts and reports."""
    if v is None:
        return "NULL"
    if isinstance(v, Decimal):
        return format(v, "f")
    if isinstance(v, datetime):
        if v.hour == v.minute == v.second == 0:
            return v.strftime("%Y-%m-%d")
        return v.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(v, str):
        return repr(v)
    return str(v)
