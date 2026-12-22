"""In-memory database with Oracle storage semantics.

This is the substrate where the verifier replays an IR handler against the
pre-state of each observation, without a server and in milliseconds.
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
    """The handler misused the IR API (not behavior of the system under study)."""


class Row:
    """Immutable row with attribute access: ``acct.debt_balance``."""

    __slots__ = ("_t", "_d")

    def __init__(self, table: str, data: dict):
        object.__setattr__(self, "_t", table)
        object.__setattr__(self, "_d", dict(data))

    def __getattr__(self, name: str) -> Any:
        try:
            return self._d[name.lower()]
        except KeyError:
            raise IRError(f"table {self._t} has no column '{name}' "
                          f"(columns: {', '.join(self._d)})") from None

    def __getitem__(self, name: str) -> Any:
        return self.__getattr__(name)

    def __setattr__(self, *_):
        raise IRError("rows are read-only; use db.update(...)")

    def __repr__(self) -> str:
        return f"Row({self._t}, {self._d})"


class JoinedRow:
    """Result row of a join: ``r.alias.column``."""

    __slots__ = ("_rows",)

    def __init__(self, rows: dict):
        object.__setattr__(self, "_rows", rows)

    def __getattr__(self, alias: str):
        try:
            return self._rows[alias.lower()]
        except KeyError:
            raise IRError(f"no alias '{alias}' in this join (aliases: {', '.join(self._rows)})") from None

    def __setattr__(self, *_):
        raise IRError("rows are read-only; use db.update(...)")


class Col:
    """Reference to a column inside ``db.update(values=...)``.

    Allows ``{"balance": db.col("balance") + x}`` -> ``SET balance = balance + x``.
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
        return False  # SQL three-valued logic: comparing with NULL is not true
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
            raise IRError(f"unknown lookup '__{op}' (valid: {', '.join(LOOKUPS)})")
        if isinstance(v, (Row, Col, JoinedRow)):
            raise IRError(f"invalid value in where[{k!r}]")
        out.append((col, op, v))
    return out


class InMemoryDB:
    def __init__(self, tables: dict[str, Table], state: dict[str, list[dict]],
                 clock: datetime, seq_start: dict[str, int], session: dict | None = None):
        self.tables = {k.lower(): v for k, v in tables.items()}
        self.before = {t: [dict(r) for r in state.get(t, [])] for t in self.tables}
        self.data = copy.deepcopy(self.before)
        self.clock = clock
        self.seq = {k.lower(): int(v) for k, v in seq_start.items()}
        self.reads: list[tuple[str, str]] = []
        self.autonomous: list[tuple[str, dict]] = []
        # Package state of the database session: shared by the calls of one session and
        # NOT transactional (it survives errors), like package globals in Oracle.
        self.session = session if session is not None else {}

    # ---------------------------------------------------------------- reads
    def _table(self, name: str) -> Table:
        t = self.tables.get(name.lower())
        if t is None:
            raise IRError(f"unknown table '{name}' (known: {', '.join(self.tables)})")
        return t

    def _match(self, t: Table, row: dict, conds) -> bool:
        for col, op, v in conds:
            if col not in row:
                raise IRError(f"table {t.name} has no column '{col}'")
            if not _cmp(op, row[col], v):
                return False
        return True

    # ------------------------------------------------------------ query engine
    # A source is "table" or "table alias"; joins are [("table alias", {"a.col": "b.col"}), ...].
    # Rows of a single-table query are plain Rows; with joins each result is a JoinedRow
    # (``r.alias.column``), and a left-join miss gives a row whose columns are all NULL.
    def _source(self, spec: str) -> tuple[Table, str]:
        parts = spec.split()
        if len(parts) not in (1, 2):
            raise IRError(f"bad table spec {spec!r}: use 'table' or 'table alias'")
        t = self._table(parts[0])
        return t, (parts[1] if len(parts) == 2 else parts[0]).lower()

    def _resolve(self, env: dict, ref: str, base: str):
        alias, _, col = ref.lower().rpartition(".")
        alias = alias or base
        if alias not in env:
            raise IRError(f"unknown alias '{alias}' in {ref!r} (aliases: {', '.join(env)})")
        row = env[alias]
        info = self._aliases[alias]
        if col not in info.colnames:
            raise IRError(f"table {info.name} has no column '{col}'")
        return None if row is None else row[col]

    def _envs(self, source: str, join=None, left_join=None, where=None) -> tuple[list[dict], str]:
        t, base = self._source(source)
        self._aliases = {base: t}
        envs = [{base: r} for r in self.data[t.name]]
        for kind, specs in (("inner", join), ("left", left_join)):
            for spec in specs or []:
                if not (isinstance(spec, (tuple, list)) and len(spec) == 2 and isinstance(spec[1], dict)):
                    raise IRError("join items must be ('table alias', {'a.col': 'b.col', ...})")
                jt, ja = self._source(spec[0])
                if ja in self._aliases:
                    raise IRError(f"duplicate alias '{ja}'")
                self._aliases[ja] = jt
                out = []
                for env in envs:
                    hits = []
                    for r in self.data[jt.name]:
                        cand = {**env, ja: r}
                        if all(_cmp("eq", self._resolve(cand, a, base), self._resolve(cand, b, base))
                               for a, b in spec[1].items()):
                            hits.append(cand)
                    if hits:
                        out += hits
                    elif kind == "left":
                        out.append({**env, ja: None})
                envs = out
        conds = parse_where(where)
        self.reads.append((source, repr(conds)))
        envs = [e for e in envs if all(_cmp(op, self._resolve(e, col, base), v) for col, op, v in conds)]
        return envs, base

    def _wrap(self, env: dict, base: str):
        if len(env) == 1:
            return Row(self._aliases[base].name, env[base])
        return JoinedRow({a: (Row(self._aliases[a].name, r) if r is not None
                              else Row(self._aliases[a].name, {c: None for c in self._aliases[a].colnames}))
                          for a, r in env.items()})

    def _order(self, items: list, order_by, key):
        for spec in reversed(list(order_by or [])):
            desc = spec.startswith("-")
            name = spec.lstrip("-").lower()
            nulls = [x for x in items if key(x, name) is None]
            vals = sorted((x for x in items if key(x, name) is not None), key=lambda x: key(x, name), reverse=desc)
            # Oracle and PostgreSQL: NULLS LAST for ASC, NULLS FIRST for DESC
            items = nulls + vals if desc else vals + nulls
        return items

    def _rows(self, table: str, where) -> list[dict]:
        envs, base = self._envs(table, where=where)
        return [e[base] for e in envs]

    def select_one(self, table: str, where: dict | None = None, join=None, left_join=None):
        """One row or None. More than one row is an error (TOO_MANY_ROWS)."""
        envs, base = self._envs(table, join, left_join, where)
        if len(envs) > 1:
            raise AppError(-1422, "exact fetch returned more than the requested number of rows")
        return self._wrap(envs[0], base) if envs else None

    def select_all(self, table: str, where: dict | None = None, order_by=None, join=None, left_join=None):
        envs, base = self._envs(table, join, left_join, where)
        envs = self._order(envs, order_by, lambda e, n: self._resolve(e, n, base))
        return [self._wrap(e, base) for e in envs]

    def _agg_values(self, table, column, where, join, left_join):
        envs, base = self._envs(table, join, left_join, where)
        return [self._resolve(e, column, base) for e in envs]

    def count(self, table: str, where: dict | None = None, join=None, left_join=None) -> Decimal:
        envs, _ = self._envs(table, join, left_join, where)
        return Decimal(len(envs))

    def sum(self, table: str, column: str, where: dict | None = None, join=None, left_join=None):
        vals = [v for v in self._agg_values(table, column, where, join, left_join) if v is not None]
        return sum(vals, Decimal(0)) if vals else None

    def max(self, table: str, column: str, where: dict | None = None, join=None, left_join=None):
        vals = [v for v in self._agg_values(table, column, where, join, left_join) if v is not None]
        return max(vals) if vals else None

    def min(self, table: str, column: str, where: dict | None = None, join=None, left_join=None):
        vals = [v for v in self._agg_values(table, column, where, join, left_join) if v is not None]
        return min(vals) if vals else None

    def avg(self, table: str, column: str, where: dict | None = None, join=None, left_join=None):
        vals = [v for v in self._agg_values(table, column, where, join, left_join) if v is not None]
        return (sum(vals, Decimal(0)) / Decimal(len(vals))) if vals else None

    def aggregate_one(self, table: str, aggs=None, where: dict | None = None, join=None, left_join=None):
        """Several aggregates in one query (no GROUP BY): a single row, e.g. ``t.n``, ``t.total``."""
        return self.aggregate(table, None, aggs, where, join, left_join)[0]

    def aggregate(self, table: str, group_by=None, aggs=None, where: dict | None = None, join=None,
                  left_join=None, order_by=None, having: dict | None = None):
        """GROUP BY: rows with the group columns (by their column name) and the named aggregates.

        aggs = {"total": ("sum", "m.amount"), "n": ("count", "*"), "top": ("max", "m.amount")}
        """
        envs, base = self._envs(table, join, left_join, where)
        group_by = [g.lower() for g in (group_by or [])]
        names = [g.rpartition(".")[2] for g in group_by]
        if len(set(names)) != len(names):
            raise IRError("group_by columns must have distinct column names")
        outputs = set(names) | {k.lower() for k in (aggs or {})}

        def resolve(ref: str) -> str:
            """order_by/having may name an output ('kind', 'total') or a grouped column ('c.kind')."""
            r = ref.lower()
            if r in outputs:
                return r
            if r in group_by:
                return r.rpartition(".")[2]
            raise IRError(f"aggregate: {ref!r} is not a group_by column or an aggregate name "
                          f"(available: {', '.join(sorted(outputs))})")
        groups: dict = {}
        for e in envs:
            key = tuple(canon(self._resolve(e, g, base)) for g in group_by)
            groups.setdefault(key, (tuple(self._resolve(e, g, base) for g in group_by), []))[1].append(e)
        if not group_by and not groups:
            groups[()] = ((), [])  # SQL: an aggregate without GROUP BY returns one row
        out = []
        for vals, members in groups.values():
            row = dict(zip(names, vals))
            for name, spec in (aggs or {}).items():
                if not (isinstance(spec, (tuple, list)) and len(spec) == 2):
                    raise IRError(f"aggs[{name!r}] must be (function, column)")
                fn, col = spec[0].lower(), spec[1]
                if fn not in ("sum", "count", "min", "max", "avg"):
                    raise IRError(f"unknown aggregate {fn!r} (sum, count, min, max, avg)")
                xs = ([Decimal(1)] * len(members) if col == "*" else
                      [v for v in (self._resolve(e, col, base) for e in members) if v is not None])
                if fn == "count":
                    row[name.lower()] = Decimal(len(xs))
                elif not xs:
                    row[name.lower()] = None
                elif fn == "sum":
                    row[name.lower()] = sum(xs, Decimal(0))
                elif fn == "avg":
                    row[name.lower()] = sum(xs, Decimal(0)) / Decimal(len(xs))
                else:
                    row[name.lower()] = (min if fn == "min" else max)(xs)
            conds = [(resolve(c), op, v) for c, op, v in parse_where(having)]
            if all(_cmp(op, row.get(c), v) for c, op, v in conds):
                out.append(row)
        out = self._order(out, [("-" if o.startswith("-") else "") + resolve(o.lstrip("-")) for o in (order_by or [])],
                          lambda r, n: r.get(n))
        return [Row("aggregate", r) for r in out]

    def col(self, name: str) -> Col:
        n = name.lower()
        return Col(lambda r: r[n], n)

    # ---------------------------------------------------------------- writes
    def _coerce(self, t: Table, col: str, v: Any) -> Any:
        try:
            c = t.col(col)
        except KeyError:
            raise IRError(f"table {t.name} has no column '{col}'") from None
        if isinstance(v, (Row, Col)):
            raise IRError(f"invalid value for {t.name}.{col}")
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
                raise AppError(-1722, f"invalid type for {t.name}.{col}: use to_char()")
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
        """INSERT in an autonomous transaction: survives even if the call ends in error."""
        before_n = len(self.data[self._table(table).name])
        self.insert(table, values)
        t = self._table(table).name
        if len(self.data[t]) > before_n:
            self.autonomous.append((t, dict(self.data[t][-1])))

    def update(self, table: str, where: dict | None = None, values: dict | None = None) -> Decimal:
        t = self._table(table)
        if not values:
            raise IRError("db.update requires values={...}")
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

    # ------------------------------------------------------- nondeterminism
    def nextval(self, seq: str) -> Decimal:
        s = seq.lower()
        if s not in self.seq:
            raise IRError(f"unknown sequence '{seq}' (known: {', '.join(self.seq)})")
        v = self.seq[s]
        self.seq[s] += 1
        return Decimal(v)

    def session_get(self, name: str, default=None):
        """Read a package (session) variable; ``default`` if it was never set."""
        return self.session.get(name.lower(), default)

    def session_set(self, name: str, value) -> None:
        """Write a package (session) variable."""
        if isinstance(value, (Row, Col)):
            raise IRError("session variables hold scalar values only")
        self.session[name.lower()] = norm(value) if not isinstance(value, bool) else value

    def sysdate(self) -> datetime:
        return self.clock

    # ------------------------------------------------------------------ diff
    def diff(self) -> Diff:
        return diff_tables(self.tables, self.before, self.data)

    def rollback(self) -> None:
        self.data = copy.deepcopy(self.before)
        for t, row in self.autonomous:  # autonomous work is already committed
            self.data[t].append(dict(row))
