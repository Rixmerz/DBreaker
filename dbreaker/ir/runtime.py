"""Base de datos en memoria con semántica de almacenamiento Oracle.

Es el sustrato donde el verificador reproduce un handler del IR contra el
estado previo de cada observación, sin servidor y en milisegundos.
"""
from __future__ import annotations

import copy
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any

from ..model import Diff, Table, diff_tables
from ..values import canon, norm
from .helpers import AppError

LOOKUPS = ("lt", "le", "gt", "ge", "ne", "in", "isnull")


class IRError(Exception):
    """El handler usó mal la API del IR (no es comportamiento del sistema)."""


class Row:
    """Fila inmutable con acceso por atributo: ``cta.saldo_deuda``."""

    __slots__ = ("_t", "_d")

    def __init__(self, table: str, data: dict):
        object.__setattr__(self, "_t", table)
        object.__setattr__(self, "_d", dict(data))

    def __getattr__(self, name: str) -> Any:
        try:
            return self._d[name.lower()]
        except KeyError:
            raise IRError(f"la tabla {self._t} no tiene columna '{name}' "
                          f"(columnas: {', '.join(self._d)})") from None

    def __getitem__(self, name: str) -> Any:
        return self.__getattr__(name)

    def __setattr__(self, *_):
        raise IRError("las filas son de solo lectura; use db.update(...)")

    def __repr__(self) -> str:
        return f"Row({self._t}, {self._d})"


class Col:
    """Referencia a una columna dentro de ``db.update(values=...)``.

    Permite ``{"saldo": db.col("saldo") + x}`` -> ``SET saldo = saldo + x``.
    """

    def __init__(self, fn, text: str):
        self.fn = fn
        self.text = text

    def _bin(self, other, op, sym, rev=False):
        o = other if isinstance(other, Col) else Col(lambda r, v=other: v, repr(other))
        a, b = (o, self) if rev else (self, o)

        def fn(r):
            x, y = a.fn(r), b.fn(r)
            return None if x is None or y is None else op(x, y)
        return Col(fn, f"({a.text} {sym} {b.text})")

    def __add__(self, o): return self._bin(o, lambda x, y: x + y, "+")
    def __radd__(self, o): return self._bin(o, lambda x, y: x + y, "+", True)
    def __sub__(self, o): return self._bin(o, lambda x, y: x - y, "-")
    def __rsub__(self, o): return self._bin(o, lambda x, y: x - y, "-", True)
    def __mul__(self, o): return self._bin(o, lambda x, y: x * y, "*")
    def __rmul__(self, o): return self._bin(o, lambda x, y: x * y, "*", True)
    def __truediv__(self, o): return self._bin(o, lambda x, y: x / y, "/")


def _cmp(op: str, a, b) -> bool:
    if op == "isnull":
        return (a is None) == bool(b)
    if op == "in":
        return a is not None and any(x is not None and canon(a) == canon(x) for x in b)
    if a is None or b is None:
        return False  # lógica trivalente de SQL: comparar con NULL no es verdadero
    if op == "eq":
        return canon(a) == canon(b)
    if op == "ne":
        return canon(a) != canon(b)
    return {"lt": a < b, "le": a <= b, "gt": a > b, "ge": a >= b}[op]


def parse_where(where: dict | None) -> list[tuple[str, str, Any]]:
    out = []
    for k, v in (where or {}).items():
        col, _, op = k.lower().partition("__")
        op = op or "eq"
        if op not in LOOKUPS + ("eq",):
            raise IRError(f"lookup desconocido '__{op}' (válidos: {', '.join(LOOKUPS)})")
        if isinstance(v, Row) or isinstance(v, Col):
            raise IRError(f"valor inválido en where[{k!r}]")
        out.append((col, op, v))
    return out


class InMemoryDB:
    def __init__(self, tables: dict[str, Table], state: dict[str, list[dict]],
                 clock: datetime, seq_start: dict[str, int]):
        self.tables = {k.lower(): v for k, v in tables.items()}
        self.before = {t: [dict(r) for r in state.get(t, [])] for t in self.tables}
        self.data = copy.deepcopy(self.before)
        self.clock = clock
        self.seq = {k.lower(): int(v) for k, v in seq_start.items()}
        self.reads: list[tuple[str, str]] = []
        self.autonomous: list[tuple[str, dict]] = []

    # ---------------------------------------------------------------- lectura
    def _table(self, name: str) -> Table:
        t = self.tables.get(name.lower())
        if t is None:
            raise IRError(f"tabla desconocida '{name}' (conocidas: {', '.join(self.tables)})")
        return t

    def _match(self, t: Table, row: dict, conds) -> bool:
        for col, op, v in conds:
            if col not in row:
                raise IRError(f"la tabla {t.name} no tiene columna '{col}'")
            if not _cmp(op, row[col], v):
                return False
        return True

    def _rows(self, table: str, where) -> list[dict]:
        t = self._table(table)
        conds = parse_where(where)
        self.reads.append((t.name, repr(conds)))
        return [r for r in self.data[t.name] if self._match(t, r, conds)]

    def select_one(self, table: str, where: dict | None = None):
        """Una fila o None. Más de una fila es un error (TOO_MANY_ROWS)."""
        rows = self._rows(table, where)
        if len(rows) > 1:
            raise AppError(-1422, "exact fetch returned more than the requested number of rows")
        return Row(table.lower(), rows[0]) if rows else None

    def select_all(self, table: str, where: dict | None = None, order_by=None) -> list[Row]:
        rows = self._rows(table, where)
        for spec in reversed(list(order_by or [])):
            desc = spec.startswith("-")
            col = spec.lstrip("-").lower()
            nulls = [r for r in rows if r[col] is None]
            vals = sorted((r for r in rows if r[col] is not None), key=lambda r: r[col], reverse=desc)
            # Oracle y PostgreSQL: NULLS LAST en ASC, NULLS FIRST en DESC
            rows = nulls + vals if desc else vals + nulls
        return [Row(table.lower(), r) for r in rows]

    def count(self, table: str, where: dict | None = None) -> Decimal:
        return Decimal(len(self._rows(table, where)))

    def sum(self, table: str, column: str, where: dict | None = None):
        vals = [r[column.lower()] for r in self._rows(table, where) if r[column.lower()] is not None]
        return sum(vals, Decimal(0)) if vals else None

    def col(self, name: str) -> Col:
        n = name.lower()
        return Col(lambda r: r[n], n)

    # ------------------------------------------------------------- escritura
    def _coerce(self, t: Table, col: str, v: Any) -> Any:
        try:
            c = t.col(col)
        except KeyError:
            raise IRError(f"la tabla {t.name} no tiene columna '{col}'") from None
        if isinstance(v, (Row, Col)):
            raise IRError(f"valor inválido para {t.name}.{col}")
        v = norm(v) if not isinstance(v, bool) else v
        if v is None:
            return None
        if c.data_type == "NUMBER":
            if not isinstance(v, Decimal):
                raise AppError(-1722, "invalid number")
            if c.scale is not None:
                v = v.quantize(Decimal(1).scaleb(-c.scale), rounding=ROUND_HALF_UP)
            if c.precision is not None:
                try:
                    digits = len(v.as_tuple().digits) + v.as_tuple().exponent
                except InvalidOperation:
                    digits = 0
                if v != 0 and digits > c.precision - (c.scale or 0):
                    raise AppError(-1438, "value larger than specified precision allowed for this column")
            return v
        if c.data_type in ("VARCHAR2", "CHAR"):
            if not isinstance(v, str):
                raise AppError(-1722, f"tipo inválido para {t.name}.{col}: use to_char()")
            if c.length and len(v) > c.length:
                raise AppError(-12899, f'value too large for column "{t.name.upper()}"."{col.upper()}" '
                                       f"(actual: {len(v)}, maximum: {c.length})")
            return v
        if c.data_type == "DATE":
            if not isinstance(v, datetime):
                raise AppError(-1861, "literal does not match format string")
            return v
        return v

    def _check_row(self, t: Table, row: dict, ignore=None) -> None:
        for c in t.columns:
            if not c.nullable and row.get(c.name) is None:
                raise AppError(-1400, f'cannot insert NULL into ("{t.name.upper()}"."{c.name.upper()}")')
        k = t.key(row)
        for other in self.data[t.name]:
            if other is not ignore and t.key(other) == k:
                raise AppError(-1, "unique constraint violated")

    def insert(self, table: str, values: dict) -> None:
        t = self._table(table)
        row = {c: None for c in t.colnames}
        for k, v in values.items():
            row[k.lower()] = self._coerce(t, k.lower(), v)
        self._check_row(t, row)
        self.data[t.name].append(row)

    def autonomous_insert(self, table: str, values: dict) -> None:
        """INSERT en transacción autónoma: sobrevive aunque la llamada termine en error."""
        before_n = len(self.data[self._table(table).name])
        self.insert(table, values)
        t = self._table(table).name
        if len(self.data[t]) > before_n:
            self.autonomous.append((t, dict(self.data[t][-1])))

    def update(self, table: str, where: dict | None = None, values: dict | None = None) -> Decimal:
        t = self._table(table)
        if not values:
            raise IRError("db.update requiere values={...}")
        conds = parse_where(where)
        n = 0
        for row in self.data[t.name]:
            if self._match(t, row, conds):
                snapshot = dict(row)
                new = {k.lower(): self._coerce(t, k.lower(), v.fn(snapshot) if isinstance(v, Col) else v)
                       for k, v in values.items()}
                candidate = {**row, **new}
                self._check_row(t, candidate, ignore=row)
                row.update(new)
                n += 1
        return Decimal(n)

    def delete(self, table: str, where: dict | None = None) -> Decimal:
        t = self._table(table)
        conds = parse_where(where)
        keep = [r for r in self.data[t.name] if not self._match(t, r, conds)]
        n = len(self.data[t.name]) - len(keep)
        self.data[t.name] = keep
        return Decimal(n)

    # ---------------------------------------------------------- no determinismo
    def nextval(self, seq: str) -> Decimal:
        s = seq.lower()
        if s not in self.seq:
            raise IRError(f"secuencia desconocida '{seq}' (conocidas: {', '.join(self.seq)})")
        v = self.seq[s]
        self.seq[s] += 1
        return Decimal(v)

    def sysdate(self) -> datetime:
        return self.clock

    # ------------------------------------------------------------------ diff
    def diff(self) -> Diff:
        return diff_tables(self.tables, self.before, self.data)

    def rollback(self) -> None:
        self.data = copy.deepcopy(self.before)
        for t, row in self.autonomous:  # lo autónomo ya está confirmado
            self.data[t].append(dict(row))
