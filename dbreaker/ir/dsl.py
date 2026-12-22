"""The IR: a restricted subset of Python with explicit effects.

A handler looks like this::

    def handler(db, p_account_id, p_amount):
        acct = db.select_one("accounts", where={"id": p_account_id})
        if acct is None:
            fail(-20001, "Account " + to_char(p_account_id) + " does not exist")
        db.update("accounts", where={"id": p_account_id},
                  values={"debt_balance": acct.debt_balance - p_amount})
        return {"p_final_balance": acct.debt_balance - p_amount}

The subset is deliberately small: everything accepted here can be
(1) executed in the in-memory verifier and (2) translated deterministically
to PL/pgSQL. Numeric literals are converted to Decimal.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass

from .helpers import HELPERS

DB_METHODS = {
    "select_one", "select_all", "count", "sum", "insert", "update", "delete",
    "nextval", "sysdate", "col", "autonomous_insert", "session_get", "session_set",
    "max", "min", "avg", "aggregate", "aggregate_one",
}
DB_KWARGS = ("where", "values", "order_by", "join", "left_join", "group_by", "aggs", "having")
DB_STATEMENTS = {"insert", "update", "delete", "autonomous_insert", "session_set"}
FUNCS = {k for k in HELPERS if not k.startswith("_")} - {"Decimal", "range"}
MAX_RANGE = 1000

ALLOWED_BINOPS = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod)
ALLOWED_CMPOPS = (ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Is, ast.IsNot,
                  ast.In, ast.NotIn)


class DSLError(ValueError):
    pass


@dataclass
class Handler:
    source: str
    params: list[str]
    tree: ast.Module
    code: object

    @property
    def size(self) -> int:
        return program_size(self.tree)


def program_size(tree: ast.AST) -> int:
    """Program size = number of AST nodes (a proxy for description length)."""
    return sum(1 for n in ast.walk(tree)
               if not isinstance(n, (ast.Load, ast.Store, ast.expr_context, ast.operator,
                                     ast.cmpop, ast.boolop, ast.unaryop)))


class _Validator(ast.NodeVisitor):
    def __init__(self):
        self.errors: list[str] = []
        self.loop_depth = 0

    def err(self, node, msg):
        self.errors.append(f"line {getattr(node, 'lineno', '?')}: {msg}")

    # --- structure
    def visit_Module(self, node):
        funcs = [n for n in node.body if isinstance(n, ast.FunctionDef)]
        others = [n for n in node.body if not isinstance(n, ast.FunctionDef)
                  and not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))]
        if len(funcs) != 1 or funcs[0].name != "handler" or others:
            self.err(node, "the module must contain exactly one function named 'handler'")
            return
        f = funcs[0]
        if f.decorator_list or f.args.vararg or f.args.kwarg or f.args.kwonlyargs or f.args.defaults:
            self.err(f, "handler does not allow decorators, *args, **kwargs or default values")
        if not f.args.args or f.args.args[0].arg != "db":
            self.err(f, "the first parameter of handler must be 'db'")
        for st in f.body:
            self.visit(st)

    def generic_visit(self, node):
        self.err(node, f"construct not allowed: {type(node).__name__}")

    # --- statements
    def visit_Assign(self, node):
        if len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            self.err(node, "assignment is only allowed to a simple name")
        self.visit(node.value)

    def visit_AugAssign(self, node):
        if not isinstance(node.target, ast.Name) or not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
            self.err(node, "augmented assignment only with +=, -=, *= on a name")
        self.visit(node.value)

    def visit_If(self, node):
        self.visit(node.test)
        for st in node.body + node.orelse:
            self.visit(st)

    def visit_For(self, node):
        it = node.iter
        is_range = (isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "range"
                    and len(it.args) == 1 and not it.keywords and isinstance(it.args[0], ast.Constant)
                    and type(it.args[0].value) is int and 0 <= it.args[0].value <= MAX_RANGE)
        ok = isinstance(node.target, ast.Name) and (is_range or (
            isinstance(it, ast.Call) and isinstance(it.func, ast.Attribute) and isinstance(it.func.value, ast.Name)
            and it.func.value.id == "db" and it.func.attr in ("select_all", "aggregate")))
        if not ok or node.orelse:
            self.err(node, "for can only iterate 'for r in db.select_all(...)' or "
                           f"'for i in range(N)' with literal N <= {MAX_RANGE} (no else)")
        if not is_range:
            self.visit(it)
        self.loop_depth += 1
        for st in node.body:
            self.visit(st)
        self.loop_depth -= 1

    def visit_Break(self, node):
        if not self.loop_depth:
            self.err(node, "break outside a for loop")

    visit_Continue = visit_Break

    def visit_Pass(self, node):
        pass

    def visit_Return(self, node):
        v = node.value
        if v is None:
            return
        if not isinstance(v, ast.Dict) or not all(isinstance(k, ast.Constant) and isinstance(k.value, str)
                                                  for k in v.keys):
            self.err(node, "return must return a dict literal {'p_out': value, ...}")
            return
        for x in v.values:
            self.visit(x)

    def visit_Expr(self, node):
        c = node.value
        if isinstance(c, ast.Constant) and isinstance(c.value, str):
            return  # docstring/comment
        is_stmt = (isinstance(c, ast.Call) and (
            (isinstance(c.func, ast.Attribute) and isinstance(c.func.value, ast.Name)
             and c.func.value.id == "db" and c.func.attr in DB_STATEMENTS)
            or (isinstance(c.func, ast.Name) and c.func.id == "fail")))
        if not is_stmt:
            self.err(node, "only db.insert/update/delete(...) or fail(...) are allowed as statements")
        self.visit(c)

    # --- expressions
    def visit_Name(self, node):
        if node.id in ("True", "False", "None"):
            return

    def visit_Constant(self, node):
        if not isinstance(node.value, (int, float, str, bool, type(None))):
            self.err(node, f"literal not allowed: {node.value!r}")

    def visit_BinOp(self, node):
        if not isinstance(node.op, ALLOWED_BINOPS):
            self.err(node, f"operator not allowed: {type(node.op).__name__}")
        self.visit(node.left)
        self.visit(node.right)

    def visit_UnaryOp(self, node):
        if not isinstance(node.op, (ast.Not, ast.USub, ast.UAdd)):
            self.err(node, "unary operator not allowed")
        self.visit(node.operand)

    def visit_BoolOp(self, node):
        for v in node.values:
            self.visit(v)

    def visit_Compare(self, node):
        for op, right in zip(node.ops, node.comparators):
            if not isinstance(op, ALLOWED_CMPOPS):
                self.err(node, "comparison not allowed")
            if isinstance(op, (ast.Is, ast.IsNot)) and not (isinstance(right, ast.Constant) and right.value is None):
                self.err(node, "'is' / 'is not' is only allowed with None")
            if isinstance(op, (ast.In, ast.NotIn)) and not (
                    isinstance(right, (ast.Tuple, ast.List))
                    and all(isinstance(e, ast.Constant) for e in right.elts)):
                self.err(node, "'in' is only allowed with a tuple of literals")
        self.visit(node.left)
        for r in node.comparators:
            if not isinstance(r, (ast.Tuple, ast.List)):
                self.visit(r)

    def visit_IfExp(self, node):
        self.visit(node.test)
        self.visit(node.body)
        self.visit(node.orelse)

    def visit_Attribute(self, node):
        base = node.value
        if isinstance(base, ast.Attribute):  # joined row: r.alias.column
            base = base.value
        if not isinstance(base, ast.Name) or base.id == "db":
            self.err(node, "only reading a row's columns is allowed: row.column or row.alias.column")

    def visit_JoinedStr(self, node):
        for v in node.values:
            if isinstance(v, ast.FormattedValue):
                if v.format_spec is not None or v.conversion != -1:
                    self.err(node, "f-strings must not use format specs or conversions")
                self.visit(v.value)

    def visit_Call(self, node):
        f = node.func
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "db":
            if f.attr not in DB_METHODS:
                self.err(node, f"db.{f.attr} does not exist (methods: {', '.join(sorted(DB_METHODS))})")
            self._db_args(node)
            return
        if isinstance(f, ast.Name) and f.id in FUNCS:
            if node.keywords:
                self.err(node, f"{f.id}() does not accept keyword arguments")
            for a in node.args:
                self.visit(a)
            return
        self.err(node, "call not allowed (use db.* or the documented helper functions)")

    def _db_args(self, node):
        args = list(node.args) + [k.value for k in node.keywords]
        if node.args and not (isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
            self.err(node, "the first argument of db.* must be a literal table/sequence/column name")
        for k in node.keywords:
            if k.arg not in DB_KWARGS:
                self.err(node, f"unknown argument '{k.arg}'")
            if k.arg in ("join", "left_join"):
                ok = isinstance(k.value, (ast.List, ast.Tuple)) and all(
                    isinstance(e, ast.Tuple) and len(e.elts) == 2 and isinstance(e.elts[0], ast.Constant)
                    and isinstance(e.elts[1], ast.Dict)
                    and all(isinstance(x, ast.Constant) for x in e.elts[1].keys + e.elts[1].values)
                    for e in k.value.elts)
                if not ok:
                    self.err(node, f"{k.arg} must be [('table alias', {{'a.col': 'b.col'}}), ...] with literals")
            if k.arg == "aggs":
                ok = isinstance(k.value, ast.Dict) and all(
                    isinstance(key, ast.Constant) and isinstance(v, ast.Tuple) and len(v.elts) == 2
                    and all(isinstance(x, ast.Constant) and isinstance(x.value, str) for x in v.elts)
                    for key, v in zip(k.value.keys, k.value.values))
                if not ok:
                    self.err(node, "aggs must be {'name': ('sum'|'count'|'min'|'max'|'avg', 'alias.col' or '*')}")
        literal_kw = {id(k.value) for k in node.keywords if k.arg in ("join", "left_join", "aggs")}
        for a in args[1:] if node.args else args:
            if id(a) in literal_kw:
                continue
            if isinstance(a, ast.Dict):
                for key, val in zip(a.keys, a.values):
                    if not (isinstance(key, ast.Constant) and isinstance(key.value, str)):
                        self.err(node, "where/values keys must be literals")
                    if isinstance(val, (ast.Tuple, ast.List)):
                        for e in val.elts:
                            self.visit(e)
                    else:
                        self.visit(val)
            elif isinstance(a, (ast.List, ast.Tuple)):
                if not all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in a.elts):
                    self.err(node, "order_by must be a list of literal column names")
            elif isinstance(a, ast.Constant) and isinstance(a.value, str):
                pass
            else:
                self.visit(a)


def _call(name, *args):
    return ast.Call(func=ast.Name(id=name, ctx=ast.Load()), args=list(args), keywords=[])


def _thunk(e):
    return ast.Lambda(args=ast.arguments(posonlyargs=[], args=[], vararg=None, kwonlyargs=[],
                                         kw_defaults=[], kwarg=None, defaults=[]), body=e)


BIN = {ast.Add: "_add", ast.Sub: "_sub", ast.Mult: "_mul", ast.Div: "_div", ast.Mod: "_mod"}
CMPN = {ast.Eq: "eq", ast.NotEq: "ne", ast.Lt: "lt", ast.LtE: "le", ast.Gt: "gt", ast.GtE: "ge"}


class _Decimalize(ast.NodeTransformer):
    """Prepare the handler to run with SQL semantics.

    - numeric literals -> Decimal('...') (exact arithmetic);
    - + - * / % -> functions that propagate NULL (and || that ignores it for text);
    - comparisons, and/or/not -> three-valued logic (None = unknown).
    """

    def visit_BinOp(self, node):
        self.generic_visit(node)
        return ast.copy_location(_call(BIN[type(node.op)], node.left, node.right), node)

    def visit_AugAssign(self, node):
        self.generic_visit(node)
        load = ast.Name(id=node.target.id, ctx=ast.Load())
        return ast.copy_location(
            ast.Assign(targets=[node.target], value=_call(BIN[type(node.op)], load, node.value)), node)

    def visit_UnaryOp(self, node):
        self.generic_visit(node)
        if isinstance(node.op, ast.Not):
            return ast.copy_location(_call("_not", node.operand), node)
        if isinstance(node.op, ast.USub):
            return ast.copy_location(_call("_neg", node.operand), node)
        return node.operand

    def visit_BoolOp(self, node):
        self.generic_visit(node)
        fn = "_and" if isinstance(node.op, ast.And) else "_or"
        return ast.copy_location(_call(fn, *[_thunk(v) for v in node.values]), node)

    def visit_Compare(self, node):
        self.generic_visit(node)
        parts = []
        left = node.left
        for op, right in zip(node.ops, node.comparators):
            if isinstance(op, (ast.Is, ast.IsNot)):
                parts.append(ast.Compare(left=left, ops=[op], comparators=[right]))
            elif isinstance(op, (ast.In, ast.NotIn)):
                parts.append(_call("_in", left, ast.Tuple(elts=list(right.elts), ctx=ast.Load()),
                                   ast.Constant(isinstance(op, ast.NotIn))))
            else:
                parts.append(_call("_cmp", ast.Constant(CMPN[type(op)]), left, right))
            left = right
        out = parts[0] if len(parts) == 1 else _call("_and", *[_thunk(p) for p in parts])
        return ast.copy_location(out, node)

    def visit_Constant(self, node):
        if type(node.value) in (int, float):
            return ast.copy_location(
                ast.Call(func=ast.Name(id="Decimal", ctx=ast.Load()),
                         args=[ast.Constant(value=repr(node.value))], keywords=[]),
                node)
        return node


    def visit_FormattedValue(self, node):
        node.value = ast.Call(func=ast.Name(id="_fs", ctx=ast.Load()),
                              args=[self.visit(node.value)], keywords=[])
        return node


def parse(source: str) -> Handler:
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        raise DSLError(f"syntax error: {e}") from None
    v = _Validator()
    v.visit(tree)
    if v.errors:
        raise DSLError("handler outside the allowed subset:\n- " + "\n- ".join(v.errors))
    fn = tree.body[[isinstance(n, ast.FunctionDef) for n in tree.body].index(True)]
    params = [a.arg for a in fn.args.args[1:]]
    exec_tree = ast.fix_missing_locations(_Decimalize().visit(ast.parse(source)))
    code = compile(exec_tree, "<handler>", "exec")
    return Handler(source=source, params=params, tree=tree, code=code)


def instantiate(h: Handler):
    ns = {"__builtins__": {"True": True, "False": False, "None": None}, **HELPERS}
    exec(h.code, ns)  # noqa: S102 - code validated against the subset
    return ns["handler"]
