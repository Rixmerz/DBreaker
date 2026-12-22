"""How strong is the evidence behind a handler? Mutation testing over the observations.

A certificate says that the handler matched every observation. It does not say that the
observations would have noticed a slightly different rule. Here small errors are injected
into the handler (``>`` instead of ``>=``, 1% on a threshold, ``and`` instead of ``or``)
and replayed: an error that no observation notices marks a spot the evidence does not pin
down, typically an exact boundary nobody probed.
"""
from __future__ import annotations

import ast
import copy
import sys
from dataclasses import dataclass

from .infer.verifier import compare, replay
from .ir import Handler, parse
from .model import Observation, ProcInfo

_SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}
_LOOKUP = {"__lt": "__le", "__le": "__lt", "__gt": "__ge", "__ge": "__gt"}
_NOT_RULES = {"fail", "rnd", "trunc", "substr", "lpad", "rpad", "range"}  # their numbers are not thresholds


@dataclass
class Mutant:
    line: int
    kind: str      # boundary | value | logic
    text: str      # the original expression
    source: str


def _is_clamp(node: ast.AST) -> bool:
    """``if x < y: x = y``: changing < to <= cannot alter the result."""
    return (isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and len(node.body) == 1
            and not node.orelse and isinstance(node.body[0], ast.Assign)
            and ast.dump(node.body[0].value) == ast.dump(node.test.comparators[0]))


def mutants(h: Handler) -> list[Mutant]:
    tree = h.tree
    nodes = list(ast.walk(tree))
    skip = {id(n.test) for n in nodes if _is_clamp(n)}
    for n in nodes:
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _NOT_RULES:
            args = n.args[:1] if n.func.id in ("fail", "range") else n.args[1:]
            skip |= {id(x) for a in args for x in ast.walk(a)}
    out: list[Mutant] = []

    def add(i, n, kind, change):
        c = copy.deepcopy(tree)
        change(list(ast.walk(c))[i])
        out.append(Mutant(getattr(n, "lineno", 0), kind, ast.unparse(n), ast.unparse(c)))

    for i, n in enumerate(nodes):
        if id(n) in skip:
            continue
        if isinstance(n, ast.Compare) and type(n.ops[0]) in _SWAP:
            eq = isinstance(n.ops[0], (ast.Eq, ast.NotEq))
            add(i, n, "logic" if eq else "boundary", lambda m: m.ops.__setitem__(0, _SWAP[type(m.ops[0])]()))
        elif isinstance(n, ast.BoolOp):
            add(i, n, "logic", lambda m: setattr(m, "op", ast.Or() if isinstance(m.op, ast.And) else ast.And()))
        elif isinstance(n, ast.Constant) and type(n.value) in (int, float) and n.value not in (0, 1):
            add(i, n, "value", lambda m: setattr(
                m, "value", m.value + 1 if isinstance(m.value, int) else round(m.value * 1.01, 6)))
        elif isinstance(n, ast.Dict):
            for j, k in enumerate(n.keys):
                if isinstance(k, ast.Constant) and isinstance(k.value, str) and k.value[-4:] in _LOOKUP:
                    out_n = len(out)
                    add(i, n, "boundary", lambda m, j=j: setattr(
                        m.keys[j], "value", m.keys[j].value[:-4] + _LOOKUP[m.keys[j].value[-4:]]))
                    out[out_n].text = k.value
    return out


def survivors(h: Handler, proc: ProcInfo, observations: list[Observation]) -> tuple[list[Mutant], int]:
    """(mutants that every observation fails to notice, number of mutants tried)."""
    alive, tried = [], 0
    explained = {id(o) for o, got in replay(h, proc, observations) if not compare(o, got)}
    for m in mutants(h):
        try:
            mh = parse(m.source)
        except Exception:  # noqa: BLE001 - not a valid handler any more
            continue
        tried += 1
        if all(id(o) not in explained or not compare(o, got) for o, got in replay(mh, proc, observations)):
            alive.append(m)
    return alive, tried


def executed_lines(h: Handler, proc: ProcInfo, observations: list[Observation]) -> dict[int, int]:
    """Handler line -> number of observations that executed it."""
    hits: dict[int, int] = {}
    seen: set[int] = set()

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<handler>":
            return None
        if event == "line":
            seen.add(frame.f_lineno)
        return tracer
    old = sys.gettrace()
    it = replay(h, proc, observations)
    while True:
        seen.clear()
        sys.settrace(tracer)
        try:
            next(it)
        except StopIteration:
            break
        finally:
            sys.settrace(old)
        for ln in seen:
            hits[ln] = hits.get(ln, 0) + 1
    return hits
