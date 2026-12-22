"""Business logic specification: a formal, plain-English document of what the routines do.

The rules are rendered deterministically from the handlers that reproduce the observed
behavior (no LLM writes them), so the text cannot say something the evidence was not
replayed against. A glossary may supply titles, purposes and friendlier names; those are
editorial and never change a rule. Every routine closes with its evidence and with the
points the evidence does not pin down (see ``strength.py``).

No target database is needed: only the observations and the handler.
"""
from __future__ import annotations

import ast
import html
import json
import re
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

from .infer.verifier import verify
from .ir import Handler, parse
from .model import Observation, ProcInfo
from .strength import executed_lines, survivors
from .workspace import Workspace

CMP = {ast.Eq: "is", ast.NotEq: "is not", ast.Lt: "is less than", ast.LtE: "is at most",
       ast.Gt: "is greater than", ast.GtE: "is at least"}
LOOKUP = {"eq": "is", "ne": "is not", "lt": "is less than", "le": "is at most", "gt": "is greater than",
          "ge": "is at least", "in": "is one of"}
OPS = {ast.Add: "+", ast.Sub: "−", ast.Mult: "×", ast.Div: "÷", ast.Mod: "modulo"}
NATIVE = {-1403: "a required record does not exist", -1422: "more than one record matches where one was expected",
          -1400: "a mandatory value is missing", -1: "the record already exists", -1476: "division by zero",
          -12899: "a text is too long", -1438: "a number is too large"}


def number(v) -> str:
    if isinstance(v, bool):
        return "yes" if v else "no"
    d = Decimal(repr(v)) if isinstance(v, float) else Decimal(v)
    s = f"{d:,f}"
    return s.rstrip("0").rstrip(".") if "." in s else s


def words(name: str) -> str:
    return re.sub(r"^(p|v|tbl|seq|pr|fn|usp)_", "", name.lower()).replace("_", " ").replace(".", " ").strip()


def singular(table: str) -> str:
    w = words(table)
    if w.endswith("ies"):
        return w[:-3] + "y"
    return w[:-1] if w.endswith("s") and not w.endswith("ss") else w


class Narrator:
    """Handler AST -> nested plain-English steps."""

    def __init__(self, h: Handler, proc: ProcInfo, glossary: dict, entry: dict):
        self.h, self.proc, self.g, self.entry = h, proc, glossary, entry
        self.names: dict[str, str] = {}     # local name -> wording
        self.rows: set[str] = set()         # names holding a record
        self.inline: dict[str, str] = {}    # names replaced by their meaning (now, today)
        self.rejections: list[dict] = []
        self.reads: dict[str, set] = {}
        self.writes: dict[str, set] = {}
        self.fn = next(n for n in h.tree.body if isinstance(n, ast.FunctionDef))
        self.keys: dict[tuple, str] = {}    # (table, key expression) -> record already named
        self.assigned: dict[str, int] = {}  # how many times each local is assigned
        for node in ast.walk(self.fn):
            t = node.targets[0] if isinstance(node, ast.Assign) else node.target if isinstance(node, ast.AugAssign) else None
            if isinstance(t, ast.Name):
                self.assigned[t.id] = self.assigned.get(t.id, 0) + 1
        for a in proc.signature.args:
            self.names[a.name] = self.label("params", a.name, words(a.name))

    # ------------------------------------------------------------- wording
    def label(self, section: str, key: str, default: str) -> str:
        return self.entry.get(section, {}).get(key) or self.g.get(section, {}).get(key) or default

    def noun(self, table: str) -> str:
        return self.label("tables", table, singular(table))

    def column(self, col: str) -> str:
        return self.label("columns", col, words(col))

    def article(self, noun: str) -> str:
        return ("an " if noun[:1] in "aeiou" else "a ") + noun

    def local(self, name: str) -> str:
        return self.names.setdefault(name, self.label("locals", name, words(name)))

    # --------------------------------------------------------- expressions
    def text_parts(self, e) -> list[str] | None:
        """Text concatenation as a template: 'Account {account id} does not exist'."""
        if isinstance(e, ast.Constant) and isinstance(e.value, str):
            return [e.value]
        if isinstance(e, ast.BinOp) and isinstance(e.op, ast.Add):
            a, b = self.text_parts(e.left), self.text_parts(e.right)
            if a is None and b is None:
                return None
            return (a or ["{" + self.x(e.left) + "}"]) + (b or ["{" + self.x(e.right) + "}"])
        if isinstance(e, ast.JoinedStr):
            return [v.value if isinstance(v, ast.Constant) else "{" + self.x(v.value) + "}" for v in e.values]
        return None

    def x(self, e, parent: int = 0) -> str:  # noqa: C901 - one branch per construct
        parts = self.text_parts(e) if isinstance(e, (ast.BinOp, ast.JoinedStr)) else None
        if parts is not None:
            return "“" + "".join(parts) + "”"
        if isinstance(e, ast.Constant):
            if e.value is None:
                return "empty"
            return f"“{e.value}”" if isinstance(e.value, str) else number(e.value)
        if isinstance(e, ast.Name):
            return self.inline.get(e.id) or self.local(e.id)
        if isinstance(e, ast.Attribute):
            if isinstance(e.value, ast.Attribute):
                return f"the {words(e.value.attr)}'s {self.column(e.attr)}"
            who = self.names.get(e.value.id, "the " + words(e.value.id))
            return self.column(e.attr) if who == "" else f"{who}'s {self.column(e.attr)}"
        if isinstance(e, ast.UnaryOp):
            if isinstance(e.op, ast.Not):
                return f"it is not true that {self.x(e.operand)}"
            return "−" + self.x(e.operand, 3)
        if isinstance(e, ast.BinOp):
            m = self.modulo(e)
            if m:
                return f"the remainder of {self.x(m[0])} divided by {self.x(m[1])}"
            prec = 1 if isinstance(e.op, (ast.Add, ast.Sub)) else 2
            s = f"{self.x(e.left, prec)} {OPS[type(e.op)]} {self.x(e.right, prec + 1)}"
            return f"({s})" if parent > prec else s
        if isinstance(e, (ast.Compare, ast.BoolOp)):
            return self.cond(e)
        if isinstance(e, ast.IfExp):
            return f"{self.x(e.body)} when {self.cond(e.test)}, otherwise {self.x(e.orelse)}"
        if isinstance(e, (ast.Tuple, ast.List)):
            return ", ".join(self.x(v) for v in e.elts)
        if isinstance(e, ast.Call):
            s = self.call(e)
            return f"({s})" if parent and " " in s and ("rounded" in s or "×" in s) else s
        return ast.unparse(e)

    @staticmethod
    def modulo(e):
        """a - trunc(a / k, 0) * k  is  a mod k."""
        try:
            t = e.right.left
            if (isinstance(e.op, ast.Sub) and isinstance(e.right.op, ast.Mult) and t.func.id == "trunc"
                    and ast.dump(t.args[0].left) == ast.dump(e.left)
                    and ast.dump(t.args[0].right) == ast.dump(e.right.right)):
                return e.left, e.right.right
        except AttributeError:
            pass
        return (e.left, e.right) if isinstance(e.op, ast.Mod) else None

    def call(self, e: ast.Call) -> str:  # noqa: C901
        f, a = e.func, e.args
        if isinstance(f, ast.Attribute):
            return self.db(e)
        n = f.id
        x = [self.x(v) for v in a]
        if n in ("rnd", "trunc"):
            d = int(a[1].value) if len(a) > 1 else 0
            how = "rounded" if n == "rnd" else "cut"
            return f"{x[0]}, {how} to " + (f"{d} decimals" if d else "a whole number")
        if n == "trunc_date":
            return {"the current date and time": "today"}.get(x[0], f"the date of {x[0]}")
        if n == "last_day":
            return "the last day of the month" if x[0] in ("today", "the current date and time") \
                else f"the last day of the month of {x[0]}"
        if n == "nvl":
            return x[0] if x[1] == "“”" else f"{x[0]} ({x[1]} if there is none)"
        fmt = {"to_char": "{0}", "hour": "the hour of {0}", "iso_dow": "the weekday of {0}", "abs": "the absolute value of {0}",
               "add_days": "{0} plus {1} day(s)", "add_months": "{0} plus {1} month(s)",
               "days_between": "the days elapsed from {1} to {0}", "months_between": "the months elapsed from {1} to {0}",
               "length": "the length of {0}", "upper": "{0} in upper case", "lower": "{0} in lower case",
               "trim": "{0} without surrounding spaces", "replace": "{0} with {1} replaced by {2}",
               "to_char_date": "{0} written as {1}", "mod": "the remainder of {0} divided by {1}",
               "power": "{0} to the power of {1}", "ceil": "{0} rounded up", "floor": "{0} rounded down",
               "min": "the smaller of {all}", "max": "the larger of {all}", "nvl2": "{1} if {0} is present, otherwise {2}"}
        if n == "extract":
            return f"the {a[1].value} of {x[0]}"
        if n == "substr" and len(x) == 3:
            return f"the first {x[2]} characters of {x[0]}" if x[1] == "1" else f"{x[2]} characters of {x[0]} from position {x[1]}"
        if n in ("lpad", "rpad"):
            fill = f" with {x[2]}" if len(x) > 2 else ""
            return f"{x[0]} filled{fill} to {x[1]} characters"
        if n == "decode":
            pairs = "; ".join(f"{x[i]} → {x[i + 1]}" for i in range(1, len(x) - 1, 2))
            return f"a value according to {x[0]}: {pairs}" + (f"; any other → {x[-1]}" if len(x) % 2 == 0 else "")
        if n in fmt:
            try:
                return fmt[n].format(*x, all=" and ".join(x))
            except IndexError:
                pass
        return f"{n.replace('_', ' ')}({', '.join(x)})"

    # ------------------------------------------------------------ data access
    def kw(self, e: ast.Call, name: str, pos: int):
        return next((k.value for k in e.keywords if k.arg == name), e.args[pos] if len(e.args) > pos else None)

    def tables_in(self, e: ast.Call) -> dict[str, str]:
        out = {}
        specs = [e.args[0].value]
        for kw in ("join", "left_join"):
            j = self.kw(e, kw, 99)
            specs += [i.elts[0].value for i in (j.elts if j is not None else [])]
        for s in specs:
            t, _, alias = s.partition(" ")
            out[alias or t] = t
        return out

    def filters(self, node, aliases: dict[str, str]) -> str:
        if node is None:
            return ""
        out = []
        for k, v in zip(node.keys, node.values):
            ref, _, op = k.value.partition("__")
            alias, _, col = ref.rpartition(".")
            main = next(iter(aliases))
            t = aliases.get(alias or main)
            self.reads.setdefault(t, set()).add(col)
            who = f"the {self.noun(t)}'s " if alias and alias != main else ""
            if op == "isnull":
                out.append(f"{who}{self.column(col)} is {'' if v.value else 'not '}empty")
            else:
                out.append(f"{who}{self.column(col)} {LOOKUP[op or 'eq']} {self.x(v)}")
        return " and ".join(out)

    def db(self, e: ast.Call) -> str:
        m = e.func.attr
        if m == "sysdate":
            return "the current date and time"
        if m == "nextval":
            return "the next number in sequence"
        if m == "col":
            return "its current " + self.column(e.args[0].value)
        if m == "session_get":
            d = self.x(e.args[1]) if len(e.args) > 1 else "empty"
            return f"the session's {self.label('locals', e.args[0].value, words(e.args[0].value))} (starts at {d})"
        al = self.tables_in(e)
        main = next(iter(al.values()))
        plural = self.label("plurals", main, words(main))
        if m == "count":
            w = self.filters(self.kw(e, "where", 1), al)
            return f"the number of {plural}" + (f" {self.whose(al)} {w}" if w else "")
        if m in ("sum", "max", "min", "avg"):
            col = e.args[1].value.rpartition(".")[2]
            self.reads.setdefault(main, set()).add(col)
            w = self.filters(self.kw(e, "where", 2), al)
            what = {"sum": "total", "max": "highest", "min": "lowest", "avg": "average"}[m]
            return f"the {what} {self.column(col)} of the {plural}" + (f" {self.whose(al)} {w}" if w else "")
        return ast.unparse(e)

    # ------------------------------------------------------------ conditions
    def cond(self, e) -> str:  # noqa: C901
        if isinstance(e, ast.BoolOp):
            sep = " and " if isinstance(e.op, ast.And) else " or "
            vals = list(e.values)
            if isinstance(e.op, ast.And):  # "x is present and x equals y" -> "x equals y"
                guards = {ast.dump(v.left) for v in vals if isinstance(v, ast.Compare) and isinstance(v.ops[0], ast.IsNot)}
                rest = [v for v in vals if not (isinstance(v, ast.Compare) and isinstance(v.ops[0], ast.IsNot))]
                if rest and guards and all(any(g in ast.dump(r) for r in rest) for g in guards):
                    vals = rest
            return sep.join(f"({self.cond(v)})" if isinstance(v, ast.BoolOp) else self.cond(v) for v in vals)
        if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.Not):
            return f"it is not true that {self.cond(e.operand)}"
        if not isinstance(e, ast.Compare):
            return self.x(e)
        out, left = [], e.left
        for op, right in zip(e.ops, e.comparators):
            out.append(self.compare(left, op, right))
            left = right
        return " and ".join(out)

    def compare(self, left, op, right) -> str:
        call = left.func.id if isinstance(left, ast.Call) and isinstance(left.func, ast.Name) else ""
        if isinstance(op, (ast.Is, ast.IsNot)):
            if isinstance(left, ast.Name) and left.id in self.rows:
                return f"{self.x(left)} {'does not exist' if isinstance(op, ast.Is) else 'exists'}"
            return f"{self.x(left)} is {'missing' if isinstance(op, ast.Is) else 'present'}"
        if isinstance(op, (ast.In, ast.NotIn)):
            if call == "iso_dow" and sorted(v.value for v in right.elts) == [6, 7]:
                return f"{self.x(left.args[0])} {'falls' if isinstance(op, ast.In) else 'does not fall'} on a weekend"
            return f"{self.x(left)} is {'' if isinstance(op, ast.In) else 'not '}one of {self.x(right)}"
        const = right.value if isinstance(right, ast.Constant) else None
        if call == "iso_dow" and isinstance(op, ast.GtE) and const == 6:
            return f"{self.x(left.args[0])} falls on a weekend"
        is_hour = call == "hour" or (isinstance(left, ast.Name) and self.inline.get(left.id, "").startswith("the hour of the current"))
        if is_hour and isinstance(const, int):
            t = {ast.GtE: f"{const:02d}:00 or later", ast.Lt: f"before {const:02d}:00",
                 ast.Gt: f"{const + 1:02d}:00 or later", ast.LtE: f"before {const + 1:02d}:00"}.get(type(op))
            if t:
                return f"the time is {t}"
        m = self.modulo(left) if isinstance(left, ast.BinOp) else None
        if m and const == 0 and isinstance(op, (ast.Eq, ast.NotEq)):
            return f"{self.x(m[0])} is {'' if isinstance(op, ast.Eq) else 'not '}a multiple of {self.x(m[1])}"
        if isinstance(op, ast.Eq) and isinstance(left, ast.Call) and "last_day" in ast.dump(right):
            return f"{self.x(left)} is the last day of the month"
        lt, rt = self.x(left), self.x(right)
        if isinstance(op, (ast.Eq, ast.NotEq)) and const is None:
            return f"{lt} and {rt} are {'the same' if isinstance(op, ast.Eq) else 'different'}"
        return f"{lt} {CMP[type(op)]} {rt}"

    # ------------------------------------------------------------ statements
    def steps(self, body: list, path: list[str]) -> list:
        """Returns [(text, line, substeps)]."""
        out = []
        for i, st in enumerate(body):
            nxt = body[i + 1] if i + 1 < len(body) else None
            s = self.step(st, path, nxt)
            if s is None:
                continue
            out += s if isinstance(s, list) else [s]
            if isinstance(st, ast.If) and not st.orelse and self.ends(st.body):
                path = path + ["not (" + self.cond(st.test) + ")"]
        return out

    @staticmethod
    def ends(body) -> bool:
        last = body[-1]
        return isinstance(last, ast.Return) or (isinstance(last, ast.Expr) and isinstance(last.value, ast.Call)
                                                and isinstance(last.value.func, ast.Name) and last.value.func.id == "fail")

    def record(self, var: str, e: ast.Call) -> str:
        """Name the record found by select_one after the key that finds it."""
        self.rows.add(var)
        t = e.args[0].value.split()[0]
        noun = self.noun(t)
        where = self.kw(e, "where", 1)
        name = f"the {noun}"
        params = {a.name for a in self.proc.signature.args}
        for v in where.values if where is not None else []:
            if isinstance(v, ast.Name) and v.id in params:
                role = re.sub(r" ?\bid\b", "", words(v.id)).strip()
                if role and role != noun and noun not in role and role not in noun:
                    name = f"the {role} {noun}"
                break
            if isinstance(v, ast.Attribute) and isinstance(v.value, ast.Name) and v.attr.endswith("_id"):
                name = f"{self.names.get(v.value.id, v.value.id)}'s {noun}"
                break
        self.names[var] = self.entry.get("locals", {}).get(var) or name
        k = self.key(where)
        if k:
            self.keys[(t, k)] = self.names[var]
        return self.names[var]

    @staticmethod
    def key(where) -> str | None:
        """The expression that identifies one record (where={"id": ...}), if that is the whole filter."""
        if where is not None and len(where.keys) == 1 and where.keys[0].value == "id":
            return ast.dump(where.values[0])
        return None

    def target(self, t: str, where) -> str:
        k = self.key(where)
        known = self.keys.get((t, k)) if k else None
        v = where.values[0] if k else None
        if not known and isinstance(v, ast.Attribute) and isinstance(v.value, ast.Name) and v.value.id in self.rows and v.attr == "id":
            known = self.names[v.value.id]
        return known or f"the {self.noun(t)} whose {self.filters(where, {t: t})}"

    def fail(self, e: ast.Call, path: list[str], line: int) -> str:
        code = ast.literal_eval(e.args[0])
        msg = self.x(e.args[1])
        when = path[-1] if path and not path[-1].startswith("not (") else "always"
        self.rejections.append({"code": code, "message": msg, "when": when, "line": line})
        if code in NATIVE:
            return f"Stop with a system error: {NATIVE[code]} (code {code})"
        return f"**Reject** with {msg} (code {code})"

    def values(self, node) -> str:
        out = []
        for k, v in zip(node.keys, node.values):
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr == "nextval":
                continue
            col, val = self.column(k.value), self.x(v)
            if col == val:  # "amount = amount" says nothing: tell where it comes from
                val = "as given" if v.id in {a.name for a in self.proc.signature.args} else "as calculated"
            out.append(f"{col} = {val}")
        return "; ".join(out)

    def write(self, e: ast.Call, line: int):
        m = e.func.attr
        if m == "session_set":
            return (f"Remember for the rest of the session: {self.label('locals', e.args[0].value, words(e.args[0].value))}"
                    f" = {self.x(e.args[1])}.", line, [])
        t = e.args[0].value
        noun = self.noun(t)
        if m in ("insert", "autonomous_insert"):
            vals = self.kw(e, "values", 1)
            self.writes.setdefault(t, set()).add("adds")
            kept = " This entry is kept even if the operation is rejected." if m == "autonomous_insert" else ""
            return f"Record a new {noun}: {self.values(vals)}.{kept}", line, []
        where = self.kw(e, "where", 1)
        w = self.filters(where, {t: t})
        if m == "delete":
            self.writes.setdefault(t, set()).add("deletes")
            return f"Delete every {noun} whose {w}.", line, []
        vals = self.kw(e, "values", 2)
        self.writes.setdefault(t, set()).add("changes " + ", ".join(self.column(k.value) for k in vals.keys))
        return f"Update {self.target(t, where)}: {self.values(vals)}.", line, []

    def first_row(self, st: ast.For):
        """for r in select_all(...): x = r | r.col; break  ->  take the first matching record."""
        b = st.body
        if len(b) == 2 and isinstance(b[1], ast.Break) and isinstance(b[0], ast.Assign):
            v = b[0].value
            if isinstance(v, ast.Name) and v.id == st.target.id:
                return b[0].targets[0].id, None
            if isinstance(v, ast.Attribute) and isinstance(v.value, ast.Name) and v.value.id == st.target.id:
                return b[0].targets[0].id, v.attr
        return None

    @staticmethod
    def whose(aliases) -> str:
        return "whose" if len(aliases) == 1 else "where"

    def order(self, node) -> str:
        if node is None:
            return ""
        return ", ".join(self.column(o.value.lstrip("-").rpartition(".")[2]) + (" (highest first)" if o.value.startswith("-") else "")
                         for o in node.elts)

    def step(self, st, path, nxt):  # noqa: C901
        line = getattr(st, "lineno", 0)
        if isinstance(st, ast.Assign):
            var, v = st.targets[0].id, st.value
            if isinstance(v, ast.Constant) and v.value is None and isinstance(nxt, ast.For) and self.first_row(nxt):
                return None  # initialization of a "first matching record" search
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute):
                m = v.func.attr
                if m == "select_one":
                    al = self.tables_in(v)
                    w = self.filters(self.kw(v, "where", 1), al)
                    name, noun = self.record(var, v), self.noun(next(iter(al.values())))
                    where = self.kw(v, "where", 1)
                    if self.key(where) and isinstance(where.values[0], ast.Name):
                        return f"Find {name} by its number.", line, []
                    return f"Find {name} (the {noun} {self.whose(al)} {w}).", line, []
                if m in ("update", "delete"):
                    s, _, _ = self.write(v, line)
                    self.names[var] = "the number of records affected"
                    return s, line, []
                if m == "nextval":
                    self.names[var] = "the new number" if len(self.proc.sequences) < 2 else \
                        f"the new {words(v.args[0].value)} number"
                    return None
            meaning = self.x(v)
            if self.assigned.get(var) == 1 and (
                    meaning in ("the current date and time", "today") or meaning.startswith("the hour of the current")
                    or isinstance(v, (ast.Compare, ast.BoolOp))):
                self.inline[var] = meaning
                return None
            return f"Set **{self.local(var)}** to {meaning}.", line, []
        if isinstance(st, ast.AugAssign):
            v = self.x(st.value)
            verb = {ast.Add: "Add {v} to **{n}**", ast.Sub: "Subtract {v} from **{n}**", ast.Mult: "Multiply **{n}** by {v}"}
            return verb[type(st.op)].format(v=v, n=self.local(st.target.id)) + ".", line, []
        if isinstance(st, ast.If):
            return self.branch(st, path, line)
        if isinstance(st, ast.For):
            return self.loop(st, path, line)
        if isinstance(st, ast.Return):
            if st.value is None or not st.value.keys:
                return "Finish.", line, []
            outs = []
            for k, v in zip(st.value.keys, st.value.values):
                name, val = self.names.get(k.value, words(k.value)), self.x(v)
                outs.append(val if k.value == "return" or name == val else f"{name} = {val}")
            return f"Return {'; '.join(outs)}.", line, []
        if isinstance(st, ast.Break):
            return "Stop repeating.", line, []
        if isinstance(st, ast.Continue):
            return "Go on with the next one.", line, []
        if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call):
            c = st.value
            if isinstance(c.func, ast.Name) and c.func.id == "fail":
                return self.fail(c, path, line) + ".", line, []
            return self.write(c, line)
        return None

    def branch(self, st: ast.If, path, line):
        out, first = [], True
        while True:
            c = self.cond(st.test)
            sub = self.steps(st.body, path + [c])
            lead = "If" if first else "Otherwise, if"
            if len(sub) == 1 and not sub[0][2] and not sub[0][0].startswith("If "):
                t = sub[0][0]
                keep = t.startswith(("**", "“"))
                out.append((f"{lead} {c}: {t if keep else t[:1].lower() + t[1:]}", sub[0][1], []))
            else:
                out.append((f"{lead} {c}:", st.body[0].lineno, sub))
            if len(st.orelse) == 1 and isinstance(st.orelse[0], ast.If):
                st, first = st.orelse[0], False
                continue
            if st.orelse:
                sub = self.steps(st.orelse, path)
                if len(sub) == 1 and not sub[0][2] and not sub[0][0].startswith("If "):
                    out.append((f"Otherwise: {sub[0][0][:1].lower() + sub[0][0][1:]}", sub[0][1], []))
                else:
                    out.append(("Otherwise:", st.orelse[0].lineno, sub))
            return out

    def loop(self, st: ast.For, path, line):
        it = st.iter
        if isinstance(it.func, ast.Name):  # range(N)
            return f"Repeat (at most {number(it.args[0].value)} times):", line, self.steps(st.body, path)
        al = self.tables_in(it)
        main = next(iter(al.values()))
        w = self.filters(self.kw(it, "where", 1), al)
        o = self.order(self.kw(it, "order_by", 2))
        noun = self.noun(main)
        fr = self.first_row(st)
        if fr:
            var, col = fr
            if col is None:
                self.rows.add(var)
                self.names[var] = self.entry.get("locals", {}).get(var) or f"the {noun}"
                return f"Find {self.names[var]}: the first {noun} whose {w}, by {o}.", line, []
            return f"Take **{self.local(var)}** from the first {noun} whose {w}, by {o}.", line, []
        self.rows.add(st.target.id)
        if it.func.attr == "aggregate":
            gb = self.kw(it, "group_by", 99)
            by = ", ".join(self.column(g.value.rpartition(".")[2]) for g in (gb.elts if gb is not None else []))
            ag = self.kw(it, "aggs", 99)
            for k, v in zip(ag.keys, ag.values):
                fn, c = v.elts[0].value, v.elts[1].value.rpartition(".")[2]
                self.names.setdefault(k.value, k.value)
                self.g.setdefault("_agg", {})[k.value] = {"count": "number of " + self.label("plurals", main, words(main))}.get(
                    fn, {"sum": "total ", "max": "highest ", "min": "lowest ", "avg": "average "}.get(fn, "") + self.column(c))
            self.names[st.target.id] = "the group"
            saved = self.column
            agg = self.g["_agg"]
            self.column = lambda c: agg.get(c) or saved(c)  # type: ignore[method-assign]
            sub = self.steps(st.body, path)
            self.column = saved  # type: ignore[method-assign]
            return (f"Group the {self.label('plurals', main, words(main))} {self.whose(al)} {w} by {by}. For each group"
                    + (f", in order of {o}" if o else "") + ":", line, sub)
        self.names[st.target.id] = f"the {noun}"
        return f"For each {noun}" + (f" whose {w}" if w else "") + (f", in order of {o}" if o else "") + ":", line, self.steps(st.body, path)

    def run(self) -> list:
        return self.steps(self.fn.body, [])


# --------------------------------------------------------------------- document
def show_value(v) -> str:
    if v is None:
        return "(empty)"
    if isinstance(v, datetime):
        return v.strftime("%Y-%m-%d" if (v.hour, v.minute, v.second) == (0, 0, 0) else "%Y-%m-%d %H:%M")
    return number(v) if isinstance(v, (int, float, Decimal)) else str(v)


def constants(n: Narrator, weak: dict) -> list[list[str]]:
    """Business numbers written into the logic (not read from a table)."""
    out, seen = [], set()
    skip = set()
    for node in ast.walk(n.fn):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in (
                "fail", "rnd", "trunc", "substr", "lpad", "rpad", "range"):
            args = node.args[:1] if node.func.id in ("fail", "range") else node.args[1:]
            skip |= {id(x) for a in args for x in ast.walk(a)}

    def visit(node, where, line):
        if isinstance(node, ast.Compare):
            where, line = n.x(node), node.lineno
            if any(isinstance(c, ast.Call) and getattr(c.func, "id", "") == "iso_dow" for c in ast.walk(node)):
                return  # weekday numbers are not business values
            weak_here = weak.get((node.lineno, ast.unparse(node)), False)
        else:
            weak_here = False
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id not in n.inline:
            where, line = f"{n.local(node.targets[0].id)} = {n.x(node.value)}", node.lineno
        if isinstance(node, ast.Dict):
            for k, v in zip(node.keys, node.values):
                label = f"{n.column(k.value)} = {n.x(v)}" if isinstance(k, ast.Constant) else where
                visit(ast.Expr(value=v), label, line)  # wrapped so that a bare number is seen as a child
            return
        for c in ast.iter_child_nodes(node):
            if isinstance(c, ast.Constant) and type(c.value) in (int, float) and c.value not in (0, 1) and id(c) not in skip:
                key = (c.value, where)
                if key not in seen:
                    seen.add(key)
                    w = weak_here or weak.get((c.lineno, ast.unparse(c)), False)
                    out.append([number(c.value), where, "exact value not confirmed" if w else "confirmed"])
            else:
                visit(c, where, line)
    for st in n.fn.body:
        visit(st, "", 0)
    return out


def example(n: Narrator, o: Observation) -> list[str]:
    ins = "; ".join(f"{n.names.get(k, words(k))} {show_value(v)}" for k, v in o.inputs.items()) or "(no inputs)"
    if o.error:
        res = f"Rejected: {o.error['message']}" if -20999 <= o.error["code"] <= -20000 else NATIVE.get(
            o.error["code"], o.error["message"]).capitalize()
    else:
        res = "; ".join(f"{'result' if k == 'return' else n.names.get(k, words(k))} {show_value(v)}"
                        for k, v in (o.outputs or {}).items()) or "Completed"
    ch = []
    for t, d in o.diff.items():
        for kind, verb in (("ins", "added"), ("upd", "changed"), ("del", "removed")):
            if d.get(kind):
                ch.append(f"{len(d[kind])} {n.noun(t) if len(d[kind]) == 1 else n.label('plurals', t, words(t))} {verb}")
    return [show_value(o.clock), ins, res, ", ".join(ch) or "nothing"]


def routine(ws: Workspace, name: str, handler_path: Path | None, glossary: dict) -> dict:
    proc = ws.proc(name)
    path = handler_path or ws.handler_path(name)
    h = parse(Path(path).read_text())
    training, holdout = ws.training(name), ws.store(name, "holdout").load()
    obs = training + holdout
    rep = verify(h, proc, obs)
    weak, tried = survivors(h, proc, obs)
    lines = executed_lines(h, proc, obs)
    n = Narrator(h, proc, glossary, glossary.get("routines", {}).get(name, {}))
    steps = n.run()
    cert = ws.dir(name) / "certificate.json"
    return {"name": name, "proc": proc, "n": n, "steps": steps, "weak": weak, "tried": tried, "lines": lines,
            "obs": obs, "training": len(training), "holdout": len(holdout), "report": rep,
            "cert": json.loads(cert.read_text()) if cert.exists() else None,
            "title": n.entry.get("title") or words(name).capitalize(), "purpose": n.entry.get("purpose", "")}


def build(title: str, routines: list[dict]) -> list[tuple]:  # noqa: C901
    b: list[tuple] = [("h", 1, title)]
    total = sum(len(r["obs"]) for r in routines)
    passed = sum(r["report"].passed for r in routines)
    b += [("table", None, [["Document", "Business logic specification"], ["Date", date.today().isoformat()],
                           ["Scope", f"{len(routines)} operations"],
                           ["Basis", f"{total:,} recorded executions of the original system; the rules below reproduce {passed:,} of them"]]),
          ("h", 2, "How to read this document"),
          ("p", "This document describes what the system does, in business terms, for people who need to understand, "
                "approve or re-implement it. It was obtained by observing the system at work, not by reading its source code."),
          ("p", "Each operation has the same parts: what it is for, what it needs and returns, the rules step by step, "
                "when it refuses to proceed, the fixed business values it applies, the information it reads and changes, "
                "real examples, and how solid the evidence is. Titles and purposes are editorial; the rules are generated "
                "from a model that was checked against every recorded execution."),
          ("p", "Steps marked **(never observed)** come from the model but no recorded execution went through them."),
          ("h", 2, "Summary of operations"),
          ("table", ["#", "Operation", "Purpose", "System name"],
           [[str(i), f"**{r['title']}**", r["purpose"] or "—", f"`{r['name']}`"] for i, r in enumerate(routines, 1)])]
    for i, r in enumerate(routines, 1):
        n, proc = r["n"], r["proc"]
        weak = {(m.line, m.text): True for m in r["weak"]}
        b += [("h", 2, f"{i}. {r['title']}")]
        if r["purpose"]:
            b.append(("p", r["purpose"]))
        ins = [[n.names[a.name].capitalize(), "needs", kind(a.data_type)] for a in proc.signature.args if a.mode != "OUT"]
        ins += [[n.names[a.name].capitalize(), "returns", kind(a.data_type)] for a in proc.signature.args if a.mode != "IN"]
        if proc.signature.kind == "FUNCTION":
            ins.append([n.label("params", "return", "Result").capitalize(), "returns", kind(proc.signature.return_type)])
        b += [("h", 3, "Information needed and returned"), ("table", ["Item", "Direction", "Type"], ins),
              ("h", 3, "Rules, step by step"), ("steps", mark(r["steps"], r["lines"]))]
        codes: dict[int, int] = {}
        for o in r["obs"]:
            if o.error:
                codes[o.error["code"]] = codes.get(o.error["code"], 0) + 1
        if n.rejections:
            rows, seen = [], set()
            for x in n.rejections:
                if (x["code"], x["when"]) in seen:
                    continue
                seen.add((x["code"], x["when"]))
                rows.append([x["when"][:1].upper() + x["when"][1:], x["message"] if x["code"] not in NATIVE else NATIVE[x["code"]].capitalize(),
                             str(x["code"]), f"{codes.get(x['code'], 0):,}"])
            b += [("h", 3, "When it refuses to proceed"),
                  ("table", ["Situation", "Message", "Code", "Times seen (by code)"], rows)]
        cs = constants(n, weak)
        if cs:
            b += [("h", 3, "Fixed business values"),
                  ("p", "These numbers are written into the logic; changing them means changing the system."),
                  ("table", ["Value", "Where it applies", "Evidence"], cs)]
        data = [[n.label("plurals", t, words(t)).capitalize(),
                 ", ".join(sorted(n.column(c) for c in n.reads.get(t, ()))) or "—",
                 "; ".join(sorted(n.writes.get(t, ()))) or "—"] for t in sorted(set(n.reads) | set(n.writes))]
        b += [("h", 3, "Information read and changed"), ("table", ["Information", "Looked up by / read", "Effect"], data)]
        ex, seen_o = [], set()
        for o in sorted(r["obs"], key=lambda o: (o.origin != "traffic",)):
            key = (o.error or {}).get("code", tuple(sorted(o.diff)))
            if key not in seen_o and len(ex) < 6:
                seen_o.add(key)
                ex.append(example(n, o))
        b += [("h", 3, "Real examples"), ("table", ["When", "Input", "Result", "Changes made"], ex),
              ("h", 3, "How solid this is"), ("p", evidence(r))]
        pts = open_points(r)
        if pts:
            b += [("p", "Points the evidence does not settle, to confirm with someone who knows the business:"), ("list", pts)]
    b += cross(routines)
    return b


def kind(t: str | None) -> str:
    return {"NUMBER": "number", "INTEGER": "whole number", "DATE": "date", "VARCHAR2": "text", "CHAR": "text"}.get(t or "", (t or "").lower())


def mark(steps, lines) -> list:
    out = []
    for t, ln, sub in steps:
        flag = "" if lines.get(ln, 0) else " **(never observed)**"
        out.append((t + flag, mark(sub, lines)))
    return out


def evidence(r) -> str:
    rep, c = r["report"], r["cert"]
    s = f"The rules reproduce **{rep.passed:,} of {rep.total:,}** recorded executions exactly: result, messages and data changes."
    if c and c["verdict"] == "EQUIVALENT":
        s += f" {c['holdout_total']:,} of those were new tests generated after the rules were written, none of which contradicted them."
    caught = r["tried"] - len(r["weak"])
    if not rep.ok:
        s += f" **{rep.total - rep.passed:,} executions contradict these rules: this section is not final.**"
    if r["tried"]:
        s += (f" As a check on the evidence itself, {r['tried']} deliberate small errors were introduced into the rules, "
              f"one at a time; the recorded executions exposed {caught} of them.")
    return s


def open_points(r) -> list[str]:
    n = r["n"]
    by = {(x.lineno, ast.unparse(x)): x for x in ast.walk(n.fn) if isinstance(x, (ast.Compare, ast.BoolOp, ast.Constant))}
    out = []
    for m in r["weak"]:
        node = by.get((m.line, m.text))
        if m.text[-4:] in ("__lt", "__le", "__gt", "__ge"):
            out.append(f"No case fell exactly on the limit of “{n.column(m.text[:-4].rpartition('.')[2])}”, so whether the limit itself "
                       "is included is not confirmed.")
        elif m.kind == "boundary" and node is not None:
            out.append(f"“{n.cond(node)}”: no case fell exactly on the limit, so whether the limit itself is included is not confirmed.")
        elif m.kind == "value" and node is not None:
            ctx = next((x for x in ast.walk(n.fn) if isinstance(x, (ast.Compare, ast.Assign)) and x.lineno == m.line), None)
            where = f" in “{n.cond(ctx)}”" if isinstance(ctx, ast.Compare) else ""
            out.append(f"The exact value {number(node.value)}{where} is not confirmed: a nearby value would explain the same cases.")
        elif node is not None:
            out.append(f"“{n.cond(node)}”: no case separates the combined conditions.")
    return list(dict.fromkeys(out))


def cross(routines) -> list[tuple]:
    data: dict[str, dict[str, list[str]]] = {}
    for r in routines:
        n = r["n"]
        for t in set(n.reads) | set(n.writes):
            d = data.setdefault(n.label("plurals", t, words(t)).capitalize(), {"r": [], "w": []})
            d["w" if t in n.writes else "r"].append(r["title"])
    rows = [[t, ", ".join(d["w"]) or "—", ", ".join(d["r"]) or "—"] for t, d in sorted(data.items())]
    return [("h", 2, "Appendix: which operations touch which information"),
            ("p", "Use this table to see what else may be affected before changing an operation."),
            ("table", ["Information", "Changed by", "Only read by"], rows)]


# --------------------------------------------------------------------- output
def to_markdown(blocks) -> str:
    out = []

    def steps(items, depth):
        for k, (t, sub) in enumerate(items, 1):
            out.append(f"{'    ' * depth}{k}. {t}")
            steps(sub, depth + 1)
    for b in blocks:
        if b[0] == "h":
            out += ["#" * b[1] + " " + b[2], ""]
        elif b[0] == "p":
            out += [b[1], ""]
        elif b[0] == "list":
            out += [f"- {x}" for x in b[1]] + [""]
        elif b[0] == "steps":
            steps(b[1], 0)
            out.append("")
        elif b[0] == "table":
            def cell(c):
                return str(c).replace("|", "\\|")
            head = b[1] or ["", ""]
            out += ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
            out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in b[2]] + [""]
    return "\n".join(out)


CSS = """body{font:16px/1.55 Georgia,serif;color:#1d232b;background:#fff;max-width:54rem;margin:0 auto;padding:3rem 1.25rem}
h1,h2,h3,table{font-family:system-ui,sans-serif}h1{font-size:2rem;line-height:1.2;margin:0 0 1.25rem}
h2{font-size:1.4rem;margin:3rem 0 .75rem;padding-top:1.25rem;border-top:2px solid #1f4e79}
h3{font-size:1.02rem;color:#1f4e79;margin:1.75rem 0 .5rem}.t{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:.86rem;line-height:1.4}th,td{border-bottom:1px solid #d5dbe1;padding:.45rem .6rem;text-align:left;vertical-align:top}
th{background:#eef3f8}li{margin:.3rem 0}ol ol{list-style:lower-alpha}ol ol ol{list-style:lower-roman}code{font-size:.85em}
@media print{body{font-size:11pt;padding:0}h2{break-before:page}table,h3{break-inside:avoid}h3{break-after:avoid}}"""


def to_html(blocks) -> str:
    def inl(t):
        t = html.escape(str(t), quote=False)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        return re.sub(r"`(.+?)`", r"<code>\1</code>", t)

    def steps(items):
        return "<ol>" + "".join(f"<li>{inl(t)}{steps(s) if s else ''}</li>" for t, s in items) + "</ol>"
    out = []
    for b in blocks:
        if b[0] == "h":
            out.append(f"<h{b[1]}>{inl(b[2])}</h{b[1]}>")
        elif b[0] == "p":
            out.append(f"<p>{inl(b[1])}</p>")
        elif b[0] == "list":
            out.append("<ul>" + "".join(f"<li>{inl(x)}</li>" for x in b[1]) + "</ul>")
        elif b[0] == "steps":
            out.append(steps(b[1]))
        else:
            head = "<tr>" + "".join(f"<th>{inl(c)}</th>" for c in b[1]) + "</tr>" if b[1] else ""
            rows = "".join("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>" for r in b[2])
            out.append(f'<div class="t"><table>{head}{rows}</table></div>')
    title = html.escape(blocks[0][2])
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,'
            f'initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body>' + "\n".join(out) + "</body></html>\n")


def write_document(routine_dirs: list[str], out: Path, title: str, glossary: dict) -> list[dict]:
    """``routine_dirs``: "<workdir>/<routine>" or "<workdir>/<routine>=<handler.py>"."""
    rs = []
    for spec in routine_dirs:
        d, _, hp = spec.partition("=")
        p = Path(d)
        rs.append(routine(Workspace(p.parent), p.name, Path(hp) if hp else None, glossary))
    blocks = build(title, rs)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".md").write_text(to_markdown(blocks))
    out.with_suffix(".html").write_text(to_html(blocks))
    return rs
