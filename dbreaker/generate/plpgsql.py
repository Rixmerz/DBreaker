"""Deterministic IR -> PL/pgSQL translator.

It does not use an LLM: each construct of the IR subset has a fixed
translation. Conventions of the generated code:

- columns are always qualified with the alias ``t`` and ``#variable_conflict
  use_variable``: there is never ambiguity between variables and columns;
- local variables are prefixed with ``v_``; parameters keep their names;
- numeric literals are typed ``::numeric`` (no accidental integer division);
- concatenation uses ``concat()`` (ignores NULL, like ``||`` in Oracle);
- functions with Oracle semantics live in the ``compat`` schema.
"""
from __future__ import annotations

import ast

from ..ir.dsl import Handler
from ..model import ProcInfo, Table

PG_TYPE = {"NUMBER": "numeric", "INTEGER": "integer", "VARCHAR2": "text", "CHAR": "text", "DATE": "timestamp"}
OPS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}
CMP = {ast.Eq: "=", ast.NotEq: "<>", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}
LOOKUP_SQL = {"eq": "=", "ne": "<>", "lt": "<", "le": "<=", "gt": ">", "ge": ">="}


class TranspileError(ValueError):
    pass


def pg_column_type(c) -> str:
    if c.data_type == "NUMBER":
        if c.precision is not None:
            return f"numeric({c.precision},{c.scale or 0})"
        return "numeric"
    if c.data_type == "VARCHAR2":
        return f"varchar({c.length})" if c.length else "text"
    if c.data_type == "CHAR":
        return f"char({c.length})" if c.length else "char(1)"
    if c.data_type == "DATE":
        return "timestamp(0)"
    raise TranspileError(f"unsupported column type: {c.data_type}")


def pg_routine_name(name: str) -> str:
    """Packaged routines ("pkg.proc") become "pkg__proc" in the target schema."""
    return name.lower().replace(".", "__")


def schema_ddl(proc: ProcInfo, schema: str = "mig") -> str:
    out = []
    for t in proc.tables.values():
        cols = [f"  {c.name} {pg_column_type(c)}{'' if c.nullable else ' NOT NULL'}" for c in t.columns]
        cols.append(f"  PRIMARY KEY ({', '.join(t.pk)})")
        out.append(f"CREATE TABLE IF NOT EXISTS {schema}.{t.name} (\n" + ",\n".join(cols) + "\n);")
    for s in proc.sequences:
        out.append(f"CREATE SEQUENCE IF NOT EXISTS {schema}.{s};")
    return "\n".join(out)


def _lit(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


class _Gen:
    def __init__(self, h: Handler, proc: ProcInfo):
        self.h = h
        self.proc = proc
        self.tables: dict[str, Table] = proc.tables
        self.params = {a.name: PG_TYPE.get(a.data_type, "text") for a in proc.signature.args}
        self.outs = set(proc.signature.outputs)
        self.vars: dict[str, object] = {}  # IR name -> pg type | ("row", table)
        self._dml_table: str | None = None
        fn = next(n for n in h.tree.body if isinstance(n, ast.FunctionDef))
        self.fn = fn

    # -------------------------------------------------------------- names
    def ref(self, name: str) -> str:
        if name in self.params and name not in self.vars:
            return name
        return f"v_{name}"

    def table(self, node) -> Table:
        name = node.value.lower()
        if name not in self.tables:
            raise TranspileError(f"table '{name}' is not a dependency of the procedure")
        return self.tables[name]

    # ------------------------------------------------------------- types
    def coltype(self, table: str, col: str) -> str:
        t = self.tables[table]
        try:
            return PG_TYPE[t.col(col.lower()).data_type]
        except KeyError:
            raise TranspileError(f"{table}.{col} does not exist") from None

    def type_of(self, e):
        if isinstance(e, ast.Constant):
            if isinstance(e.value, bool):
                return "boolean"
            if isinstance(e.value, (int, float)):
                return "numeric"
            if isinstance(e.value, str):
                return "text"
            return None
        if isinstance(e, ast.Name):
            if e.id in ("True", "False"):
                return "boolean"
            if e.id in self.vars:
                return self.vars[e.id]
            return self.params.get(e.id)
        if isinstance(e, ast.Attribute):
            if isinstance(e.value, ast.Attribute):  # r.alias.column
                vt = self.vars.get(e.value.value.id)
                if not (isinstance(vt, tuple) and vt[0] == "join"):
                    raise TranspileError(f"'{e.value.value.id}' is not a joined row")
                return self.coltype(vt[1][e.value.attr.lower()], e.attr)
            vt = self.vars.get(e.value.id)
            if isinstance(vt, tuple) and vt[0] == "row":
                return self.coltype(vt[1], e.attr)
            if isinstance(vt, tuple) and vt[0] == "agg":
                return vt[1][e.attr.lower()]
            raise TranspileError(f"'{e.value.id}' is not a row")
        if isinstance(e, ast.BinOp):
            lt, rt = self.type_of(e.left), self.type_of(e.right)
            if "text" in (lt, rt):
                return "text"
            return "numeric"
        if isinstance(e, ast.UnaryOp):
            return "boolean" if isinstance(e.op, ast.Not) else "numeric"
        if isinstance(e, (ast.Compare, ast.BoolOp)):
            return "boolean"
        if isinstance(e, ast.IfExp):
            return self.type_of(e.body) or self.type_of(e.orelse)
        if isinstance(e, ast.JoinedStr):
            return "text"
        if isinstance(e, ast.Call):
            f = e.func
            if isinstance(f, ast.Attribute):  # db.*
                if f.attr in ("count", "sum", "avg", "nextval", "update", "delete"):
                    return "numeric"
                if f.attr in ("max", "min"):
                    _, aliases, base = self._query(e)
                    alias, _, col = e.args[1].value.lower().rpartition(".")
                    return self.coltype(aliases[alias or base].name, col)
                if f.attr == "sysdate":
                    return "timestamp"
                if f.attr == "session_get":
                    if len(e.args) < 2:
                        raise TranspileError("db.session_get needs a default value (it fixes the type)")
                    t = self.type_of(e.args[1])
                    if t is None:
                        raise TranspileError("db.session_get default must have a known type")
                    return t
                if f.attr == "col" and self._dml_table:
                    return self.coltype(self._dml_table, e.args[0].value)
                if f.attr in ("select_one", "aggregate_one"):
                    return self.row_type(e)
                raise TranspileError(f"db.{f.attr} cannot be used as an expression")
            name = f.id
            if name in ("rnd", "trunc", "abs", "days_between", "hour", "iso_dow", "length", "extract"):
                return "numeric"
            if name in ("upper", "lower", "trim", "ltrim", "rtrim", "replace", "lpad", "rpad", "to_char_date"):
                return "text"
            if name in ("instr", "to_number", "ceil", "floor", "sign", "power", "mod", "months_between"):
                return "numeric"
            if name == "to_date":
                return "timestamp"
            if name == "nvl2":
                return self.type_of(e.args[1]) or self.type_of(e.args[2])
            if name == "decode":
                for x in e.args[2::2] + ([e.args[-1]] if len(e.args) % 2 == 0 else []):
                    t = self.type_of(x)
                    if t:
                        return t
                return None
            if name in ("to_char", "substr"):
                return "text"
            if name in ("trunc_date", "last_day", "add_days", "add_months"):
                return "timestamp"
            if name in ("nvl", "min", "max"):
                for a in e.args:
                    t = self.type_of(a)
                    if t:
                        return t
                return None
        return None

    def declare(self, name: str, typ) -> None:
        if name in self.params:
            # reassigning a parameter: it is copied into a local variable
            pass
        prev = self.vars.get(name)
        if prev is None:
            self.vars[name] = typ
        elif typ is not None and prev != typ:
            raise TranspileError(f"variable '{name}' changes type ({prev} -> {typ})")

    def infer_vars(self, body) -> None:
        for st in body:
            if isinstance(st, ast.Assign):
                self.declare(st.targets[0].id, self.type_of(st.value))
            elif isinstance(st, ast.AugAssign):
                if st.target.id not in self.vars:
                    self.declare(st.target.id, self.params.get(st.target.id) or self.type_of(st.value))
            elif isinstance(st, ast.For):
                if self._is_range(st.iter):
                    self.declare(st.target.id, "numeric")
                else:
                    self.declare(st.target.id, self.row_type(st.iter))
                self.infer_vars(st.body)
            elif isinstance(st, ast.If):
                self.infer_vars(st.body)
                self.infer_vars(st.orelse)

    @staticmethod
    def _is_range(it) -> bool:
        return isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "range"

    # -------------------------------------------------------- expressions
    def expr(self, e) -> str:
        if isinstance(e, ast.Constant):
            v = e.value
            if v is None:
                return "NULL"
            if isinstance(v, bool):
                return "TRUE" if v else "FALSE"
            if isinstance(v, (int, float)):
                return f"{v!r}::numeric" if v >= 0 else f"({v!r})::numeric"
            return _lit(v)
        if isinstance(e, ast.Name):
            if e.id in ("True", "False"):
                return e.id.upper()
            if e.id == "None":
                return "NULL"
            return self.ref(e.id)
        if isinstance(e, ast.Attribute):
            if isinstance(e.value, ast.Attribute):  # r.alias.column -> v_r.alias__column
                return f"{self.ref(e.value.value.id)}.{e.value.attr.lower()}__{e.attr.lower()}"
            return f"{self.ref(e.value.id)}.{e.attr.lower()}"
        if isinstance(e, ast.BinOp):
            a, b = self.expr(e.left), self.expr(e.right)
            if isinstance(e.op, ast.Div):
                return f"compat.div({a}, {b})"
            if isinstance(e.op, ast.Mod):
                return f"mod({a}, {b})"
            if isinstance(e.op, ast.Add) and self.type_of(e) == "text":
                return f"concat({a}, {b})"
            return f"({a} {OPS[type(e.op)]} {b})"
        if isinstance(e, ast.UnaryOp):
            if isinstance(e.op, ast.Not):
                return f"(NOT {self.expr(e.operand)})"
            if isinstance(e.op, ast.USub):
                return f"(-{self.expr(e.operand)})"
            return self.expr(e.operand)
        if isinstance(e, ast.BoolOp):
            op = " AND " if isinstance(e.op, ast.And) else " OR "
            return "(" + op.join(self.expr(v) for v in e.values) + ")"
        if isinstance(e, ast.Compare):
            parts = []
            left = e.left
            for op, right in zip(e.ops, e.comparators):
                a = self.expr(left)
                if isinstance(op, ast.Is):
                    parts.append(f"({a} IS NULL)")
                elif isinstance(op, ast.IsNot):
                    parts.append(f"(NOT ({a} IS NULL))")
                elif isinstance(op, (ast.In, ast.NotIn)):
                    items = ", ".join(self.expr(x) for x in right.elts)
                    parts.append(f"({a} {'NOT IN' if isinstance(op, ast.NotIn) else 'IN'} ({items}))")
                else:
                    parts.append(f"({a} {CMP[type(op)]} {self.expr(right)})")
                left = right
            return parts[0] if len(parts) == 1 else "(" + " AND ".join(parts) + ")"
        if isinstance(e, ast.IfExp):
            return f"(CASE WHEN {self.expr(e.test)} THEN {self.expr(e.body)} ELSE {self.expr(e.orelse)} END)"
        if isinstance(e, ast.JoinedStr):
            parts = []
            for v in e.values:
                if isinstance(v, ast.Constant):
                    parts.append(_lit(v.value))
                else:
                    x = self.expr(v.value)
                    parts.append(f"compat.to_char({x})" if self.type_of(v.value) == "numeric" else x)
            return "concat(" + ", ".join(parts) + ")" if parts else "''"
        if isinstance(e, ast.Call):
            return self.call(e)
        raise TranspileError(f"unsupported expression: {ast.dump(e)[:80]}")

    def _int(self, e) -> str:
        if isinstance(e, ast.Constant) and isinstance(e.value, int):
            return str(e.value)
        return f"({self.expr(e)})::int"

    def call(self, e: ast.Call) -> str:
        f = e.func
        if isinstance(f, ast.Attribute):
            m = f.attr
            kw = {k.arg: k.value for k in e.keywords}
            if m == "sysdate":
                return "compat.sysdate()"
            if m == "nextval":
                return f"nextval({_lit(e.args[0].value.lower())})::numeric"
            if m == "col":
                return f"t.{e.args[0].value.lower()}"
            if m == "session_get":
                t = self.type_of(e)
                return (f"coalesce((compat.pkg_get({_lit(self._pkg_key(e.args[0].value))}))::{t}, "
                        f"{self.expr(e.args[1])})")
            if m in ("count", "sum", "max", "min", "avg"):
                frm, aliases, base = self._query(e)
                if m == "count":
                    agg, wpos = "count(*)::numeric", 1
                else:
                    agg, wpos = self._agg_sql(m, e.args[1].value, aliases, base), 2
                conds = self._qwhere(self._kw(e, "where", wpos), aliases, base)
                where = " WHERE " + " AND ".join(conds) if conds else ""
                return f"(SELECT {agg} FROM {frm}{where})"
            raise TranspileError(f"db.{m} cannot be used inside an expression")
        a = e.args
        n = f.id
        if n == "rnd":
            return f"round({self.expr(a[0])}, {self._int(a[1]) if len(a) > 1 else 0})"
        if n == "trunc":
            return f"trunc({self.expr(a[0])}, {self._int(a[1]) if len(a) > 1 else 0})"
        if n == "nvl":
            return f"coalesce({self.expr(a[0])}, {self.expr(a[1])})"
        if n == "abs":
            return f"abs({self.expr(a[0])})"
        if n == "min":
            return "compat.least(" + ", ".join(self.expr(x) for x in a) + ")"
        if n == "max":
            return "compat.greatest(" + ", ".join(self.expr(x) for x in a) + ")"
        if n == "trunc_date":
            return f"date_trunc('day', {self.expr(a[0])})"
        if n in ("upper", "lower"):
            return f"nullif({n}({self.expr(a[0])}), '')"
        if n == "trim":
            return f"nullif(btrim({self.expr(a[0])}, ' '), '')"
        if n in ("ltrim", "rtrim"):
            chars = self.expr(a[1]) if len(a) > 1 else "' '"
            return f"nullif({n}({self.expr(a[0])}, {chars}), '')"
        if n in ("replace", "instr", "lpad", "rpad", "to_number", "mod", "to_date", "months_between"):
            return f"compat.{n}(" + ", ".join(self.expr(x) for x in a) + ")"
        if n in ("ceil", "floor", "sign"):
            return f"{n}({self.expr(a[0])})::numeric"
        if n == "power":
            return f"power({self.expr(a[0])}, {self.expr(a[1])})::numeric"
        if n == "nvl2":
            return f"(CASE WHEN {self.expr(a[0])} IS NOT NULL THEN {self.expr(a[1])} ELSE {self.expr(a[2])} END)"
        if n == "decode":
            x = self.expr(a[0])
            rest = a[1:]
            whens = " ".join(f"WHEN {x} IS NOT DISTINCT FROM {self.expr(rest[i])} THEN {self.expr(rest[i + 1])}"
                             for i in range(0, len(rest) - 1, 2))
            default = self.expr(rest[-1]) if len(rest) % 2 else "NULL"
            return f"(CASE {whens} ELSE {default} END)"
        if n == "to_char_date":
            return f"nullif(to_char({self.expr(a[0])}, {self.expr(a[1])}), '')"
        if n == "extract":
            part = a[1].value.lower() if isinstance(a[1], ast.Constant) else None
            if part not in ("year", "month", "day", "hour", "minute", "second", "isodow"):
                raise TranspileError("extract() needs a literal part: year/month/day/hour/minute/second/isodow")
            return f"trunc(extract({part} from {self.expr(a[0])}))::numeric"
        if n == "hour":
            return f"extract(hour from {self.expr(a[0])})::numeric"
        if n == "iso_dow":
            return f"extract(isodow from {self.expr(a[0])})::numeric"
        if n == "length":
            return f"length(nullif({self.expr(a[0])}, ''))::numeric"
        if n in ("last_day", "add_days", "add_months", "days_between", "to_char", "substr"):
            return f"compat.{n}(" + ", ".join(self.expr(x) for x in a) + ")"
        if n == "fail":
            raise TranspileError("fail() only as a statement")
        raise TranspileError(f"unsupported function: {n}")

    @staticmethod
    def _kw(e: ast.Call, name: str, pos: int):
        for k in e.keywords:
            if k.arg == name:
                return k.value
        return e.args[pos] if len(e.args) > pos else None

    # ------------------------------------------------------ read queries
    def _spec(self, node) -> tuple[Table, str]:
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            raise TranspileError("table spec must be a literal 'table' or 'table alias'")
        parts = node.value.lower().split()
        if parts[0] not in self.tables:
            raise TranspileError(f"table '{parts[0]}' is not a dependency of the procedure")
        return self.tables[parts[0]], parts[1] if len(parts) > 1 else parts[0]

    def _query(self, call: ast.Call):
        """FROM/JOIN clause and alias map of a db read call."""
        t, base = self._spec(call.args[0])
        aliases = {base: t}
        sql = f"{t.name} {base}"
        for kw, kind in (("join", "JOIN"), ("left_join", "LEFT JOIN")):
            node = next((k.value for k in call.keywords if k.arg == kw), None)
            for item in (node.elts if node is not None else []):
                jt, ja = self._spec(item.elts[0])
                aliases[ja] = jt
                on = " AND ".join(f"{self._qcol(a.value, aliases, base)} = {self._qcol(b.value, aliases, base)}"
                                  for a, b in zip(item.elts[1].keys, item.elts[1].values))
                sql += f" {kind} {jt.name} {ja} ON {on}"
        return sql, aliases, base

    def _qcol(self, ref: str, aliases: dict, base: str) -> str:
        alias, _, col = ref.lower().rpartition(".")
        alias = alias or base
        if alias not in aliases:
            raise TranspileError(f"unknown alias '{alias}' in {ref!r}")
        aliases[alias].col(col)
        return f"{alias}.{col}"

    def _qwhere(self, node, aliases: dict, base: str, names: dict | None = None) -> list[str]:
        if node is None:
            return []
        if not isinstance(node, ast.Dict):
            raise TranspileError("where must be a dict literal")
        conds = []
        for k, v in zip(node.keys, node.values):
            ref, _, op = k.value.lower().partition("__")
            op = op or "eq"
            lhs = names[ref] if names is not None else self._qcol(ref, aliases, base)
            if op == "isnull":
                if not isinstance(v, ast.Constant):
                    raise TranspileError("__isnull requires a True/False literal")
                conds.append(f"{lhs} IS {'' if v.value else 'NOT '}NULL")
            elif op == "in":
                conds.append(f"{lhs} IN (" + ", ".join(self.expr(x) for x in v.elts) + ")")
            else:
                conds.append(f"{lhs} {LOOKUP_SQL[op]} {self.expr(v)}")
        return conds

    def _qorder(self, node, resolve) -> str:
        if node is None:
            return ""
        items = []
        for x in node.elts:
            s_ = x.value.lower()
            items.append(f"{resolve(s_.lstrip('-'))}{' DESC' if s_.startswith('-') else ''}")
        return " ORDER BY " + ", ".join(items)

    def _agg_sql(self, fn: str, col: str, aliases, base) -> str:
        fn = fn.lower()
        if fn == "count":
            return "count(*)::numeric" if col == "*" else f"count({self._qcol(col, aliases, base)})::numeric"
        c = self._qcol(col, aliases, base)
        if fn == "avg":
            return f"compat.div(sum({c}), count({c}))"
        if fn in ("sum", "min", "max"):
            return f"{fn}({c})"
        raise TranspileError(f"unknown aggregate {fn!r}")

    def row_type(self, call: ast.Call):
        """Variable type produced by a read call: ("row", table) | ("join", {...}) | ("agg", {...})."""
        _, aliases, base = self._query(call)
        if call.func.attr in ("aggregate", "aggregate_one"):
            out = {}
            gb = self._kw(call, "group_by", 99)
            for g in (gb.elts if gb is not None else []):
                alias, _, col = g.value.lower().rpartition(".")
                out[col] = self.coltype(aliases[alias or base].name, col)
            aggs = self._kw(call, "aggs", 99)
            for k, v in zip(aggs.keys if aggs is not None else [], aggs.values if aggs is not None else []):
                fn, col = v.elts[0].value.lower(), v.elts[1].value
                if fn in ("count", "sum", "avg"):
                    out[k.value.lower()] = "numeric"
                else:
                    alias, _, c = col.lower().rpartition(".")
                    out[k.value.lower()] = self.coltype(aliases[alias or base].name, c)
            return ("agg", out)
        if len(aliases) > 1:
            return ("join", {a: t.name for a, t in aliases.items()})
        return ("row", aliases[base].name)

    def select_sql(self, call: ast.Call) -> str:
        """Full SELECT for select_one/select_all/aggregate (without INTO)."""
        frm, aliases, base = self._query(call)
        m = call.func.attr
        conds = self._qwhere(self._kw(call, "where", 1), aliases, base)
        where = " WHERE " + " AND ".join(conds) if conds else ""
        if m in ("aggregate", "aggregate_one"):
            gb = self._kw(call, "group_by", 99)
            groups = [g.value.lower() for g in (gb.elts if gb is not None else [])]
            sel, names = [], {}
            for g in groups:
                q = self._qcol(g, aliases, base)
                names[g.rpartition(".")[2]] = q
                sel.append(f"{q} AS {g.rpartition('.')[2]}")
            aggs = self._kw(call, "aggs", 99)
            for k, v in zip(aggs.keys if aggs is not None else [], aggs.values if aggs is not None else []):
                expr = self._agg_sql(v.elts[0].value, v.elts[1].value, aliases, base)
                names[k.value.lower()] = expr
                sel.append(f"{expr} AS {k.value.lower()}")
            group = f" GROUP BY {', '.join(self._qcol(g, aliases, base) for g in groups)}" if groups else ""
            def out_name(ref: str) -> str:
                if ref in names:
                    return ref
                if ref in groups:
                    return ref.rpartition(".")[2]
                raise TranspileError(f"aggregate: {ref!r} is not a group_by column or an aggregate name")
            names.update({g: names[g.rpartition(".")[2]] for g in groups})
            hv = self._qwhere(self._kw(call, "having", 99), aliases, base, names=names)
            having = " HAVING " + " AND ".join(hv) if hv else ""
            order = self._qorder(self._kw(call, "order_by", 99), out_name)
            return f"SELECT {', '.join(sel)} FROM {frm}{where}{group}{having}{order}"
        order = self._qorder(self._kw(call, "order_by", 2), lambda n: self._qcol(n, aliases, base))
        if len(aliases) > 1:
            cols = ", ".join(f"{a}.{c} AS {a}__{c}" for a, t in aliases.items() for c in t.colnames)
        else:
            cols = f"{base}.*"
        return f"SELECT {cols} FROM {frm}{where}{order}"

    def where(self, t: Table, node) -> str:
        if node is None:
            return ""
        if not isinstance(node, ast.Dict):
            raise TranspileError("where must be a dict literal")
        conds = []
        for k, v in zip(node.keys, node.values):
            col, _, op = k.value.lower().partition("__")
            op = op or "eq"
            t.col(col)
            if op == "isnull":
                if not isinstance(v, ast.Constant):
                    raise TranspileError("__isnull requires a True/False literal")
                conds.append(f"t.{col} IS {'' if v.value else 'NOT '}NULL")
            elif op == "in":
                conds.append(f"t.{col} IN (" + ", ".join(self.expr(x) for x in v.elts) + ")")
            else:
                conds.append(f"t.{col} {LOOKUP_SQL[op]} {self.expr(v)}")
        return " WHERE " + " AND ".join(conds) if conds else ""

    def order(self, node) -> str:
        if node is None:
            return ""
        items = []
        for x in node.elts:
            s = x.value.lower()
            items.append(f"t.{s[1:]} DESC" if s.startswith("-") else f"t.{s}")
        return " ORDER BY " + ", ".join(items)

    # ---------------------------------------------------------- statements
    def block(self, body, ind: int) -> list[str]:
        out = []
        for st in body:
            out.extend(self.stmt(st, ind))
        return out or [" " * ind + "NULL;"]

    def stmt(self, st, ind: int) -> list[str]:
        p = " " * ind
        if isinstance(st, ast.Assign):
            name = st.targets[0].id
            v = st.value
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr == "aggregate_one":
                sel, rest = self.select_sql(v).split(" FROM ", 1)
                return [f"{p}{sel} INTO {self.ref(name)} FROM {rest};"]
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr == "select_one":
                sql = self.select_sql(v)
                tgt = self.ref(name)
                sel, rest = sql.split(" FROM ", 1)
                return [f"{p}BEGIN",
                        f"{p}  {sel} INTO STRICT {tgt} FROM {rest};",
                        f"{p}EXCEPTION",
                        f"{p}  WHEN no_data_found THEN {tgt} := NULL;",
                        f"{p}  WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, "
                        f"'exact fetch returned more than the requested number of rows');",
                        f"{p}END;"]
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr in ("update", "delete"):
                return self.dml(v, ind) + [f"{p}GET DIAGNOSTICS {self.ref(name)} = ROW_COUNT;"]
            return [f"{p}{self.ref(name)} := {self.expr(v)};"]
        if isinstance(st, ast.AugAssign):
            r = self.ref(st.target.id)
            fake = ast.BinOp(left=st.target, op=st.op, right=st.value)
            return [f"{p}{r} := {self.expr(fake)};"]
        if isinstance(st, ast.If):
            out = [f"{p}IF {self.expr(st.test)} THEN"] + self.block(st.body, ind + 2)
            orelse = st.orelse
            while len(orelse) == 1 and isinstance(orelse[0], ast.If):
                out += [f"{p}ELSIF {self.expr(orelse[0].test)} THEN"] + self.block(orelse[0].body, ind + 2)
                orelse = orelse[0].orelse
            if orelse:
                out += [f"{p}ELSE"] + self.block(orelse, ind + 2)
            return out + [f"{p}END IF;"]
        if isinstance(st, ast.For) and self._is_range(st.iter):
            n = st.iter.args[0].value
            return ([f"{p}FOR {self.ref(st.target.id)} IN 0..{n - 1} LOOP"] + self.block(st.body, ind + 2)
                    + [f"{p}END LOOP;"])
        if isinstance(st, ast.For):
            sql = self.select_sql(st.iter)
            return ([f"{p}FOR {self.ref(st.target.id)} IN {sql} LOOP"] + self.block(st.body, ind + 2)
                    + [f"{p}END LOOP;"])
        if isinstance(st, ast.Break):
            return [f"{p}EXIT;"]
        if isinstance(st, ast.Continue):
            return [f"{p}CONTINUE;"]
        if isinstance(st, ast.Pass):
            return [f"{p}NULL;"]
        if isinstance(st, ast.Return):
            return self.ret(st, ind)
        if isinstance(st, ast.Expr):
            c = st.value
            if isinstance(c, ast.Constant):
                return []
            if isinstance(c.func, ast.Name) and c.func.id == "fail":
                return [f"{p}PERFORM compat.raise_app_error({self.expr(c.args[0])}, "
                        f"({self.expr(c.args[1])})::text);"]
            return self.dml(c, ind)
        raise TranspileError(f"unsupported statement: {type(st).__name__}")

    def _pkg_key(self, var: str) -> str:
        """Session variables are namespaced by package, so every routine of a package
        shares them (as Oracle package globals are)."""
        owner = self.proc.signature.name.rpartition(".")[0] or self.proc.signature.name
        return f"{owner.lower()}.{var.lower()}"

    def dml(self, c: ast.Call, ind: int) -> list[str]:
        p = " " * ind
        m = c.func.attr
        if m == "session_set":
            return [f"{p}PERFORM compat.pkg_set({_lit(self._pkg_key(c.args[0].value))}, "
                    f"({self.expr(c.args[1])})::text);"]
        t = self.table(c.args[0])
        if m == "insert":
            vals = self._kw(c, "values", 1)
            cols = [k.value.lower() for k in vals.keys]
            for col in cols:
                t.col(col)
            exprs = [self.expr(v) for v in vals.values]
            return [f"{p}INSERT INTO {t.name} ({', '.join(cols)})",
                    f"{p}  VALUES ({', '.join(exprs)});"]
        if m == "autonomous_insert":
            # Autonomous transaction: committed in another session (dblink), as ora2pg does.
            vals = self._kw(c, "values", 1)
            cols = [k.value.lower() for k in vals.keys]
            for col in cols:
                t.col(col)
            exprs = [self.expr(v) for v in vals.values]
            tmpl = _lit(f"INSERT INTO {self.schema}.{t.name} ({', '.join(cols)}) VALUES ("
                        + ", ".join(["%L"] * len(cols)) + ")")
            return [f"{p}PERFORM compat.autonomous(format({tmpl}, {', '.join(exprs)}));"]
        if m == "update":
            vals = self._kw(c, "values", 2)
            self._dml_table = t.name
            sets = ", ".join(f"{k.value.lower()} = {self.expr(v)}" for k, v in zip(vals.keys, vals.values))
            self._dml_table = None
            return [f"{p}UPDATE {t.name} t SET {sets}{self.where(t, self._kw(c, 'where', 1))};"]
        if m == "delete":
            return [f"{p}DELETE FROM {t.name} t{self.where(t, self._kw(c, 'where', 1))};"]
        raise TranspileError(f"db.{m} is not a statement")

    def ret(self, st: ast.Return, ind: int) -> list[str]:
        p = " " * ind
        out = []
        ret_expr = None
        if st.value is not None:
            for k, v in zip(st.value.keys, st.value.values):
                key = k.value.lower()
                if key not in self.outs:
                    raise TranspileError(f"'{key}' is neither an OUT parameter nor 'return'")
                if key == "return":
                    ret_expr = self.expr(v)
                else:
                    out.append(f"{p}{key} := {self.expr(v)};")
        if self.proc.signature.kind == "FUNCTION":
            out.append(f"{p}RETURN {ret_expr or 'NULL'};")
        else:
            out.append(f"{p}RETURN;")
        return out

    # ---------------------------------------------------------- everything
    def generate(self, schema: str) -> str:
        self.schema = schema
        sig = self.proc.signature
        for a in self.fn.args.args[1:]:
            if a.arg not in self.params:
                raise TranspileError(f"parameter '{a.arg}' does not exist in the signature {sig.describe()}")
        self.infer_vars(self.fn.body)
        for name, typ in self.vars.items():
            if typ is None:
                raise TranspileError(f"could not infer the type of '{name}'")
        decls = []
        init = []
        for name, typ in self.vars.items():
            if isinstance(typ, tuple):
                pg = f"{schema}.{typ[1]}%ROWTYPE" if typ[0] == "row" else "record"
            else:
                pg = typ
            decls.append(f"  v_{name} {pg};")
            if name in self.params:
                init.append(f"  v_{name} := {name};")
        body = init + self.block(self.fn.body, 2)
        params = []
        for a in sig.args:
            mode = {"IN": "IN", "OUT": "OUT", "IN/OUT": "INOUT"}[a.mode]
            params.append(f"{mode} {a.name} {PG_TYPE.get(a.data_type, 'text')}")
        head = f"CREATE OR REPLACE {sig.kind} {schema}.{pg_routine_name(sig.name)}({', '.join(params)})"
        if sig.kind == "FUNCTION":
            head += f"\nRETURNS {PG_TYPE.get(sig.return_type, 'text')}"
            body.append("  PERFORM compat.raise_app_error(-6503, 'PL/SQL: Function returned without value');")
        lines = [head, "LANGUAGE plpgsql", f"SET search_path = {schema}, pg_catalog, compat", "AS $body$",
                 "#variable_conflict use_variable"]
        if decls:
            lines += ["DECLARE"] + decls
        lines += ["BEGIN"] + body + ["END;", "$body$;"]
        return "\n".join(lines)


def transpile(h: Handler, proc: ProcInfo, schema: str = "mig") -> str:
    return _Gen(h, proc).generate(schema)
