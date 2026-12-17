"""Cutover router: send each call to the migrated code only where it is certified.

Readiness is known per *behavior region* (trace path + outcome), but a router must decide
*before* executing, from the call's inputs alone. We learn a small decision tree that maps
inputs (and clock features) to "lands in a ready region" using every observation available,
then route to the new system only through leaves that are pure (every observation in them
is in a ready region) and have enough support. Everything else stays on the legacy system.
This is deliberately conservative: a wrong "legacy" costs nothing but delay, a wrong "new"
is a production incident.

The tree is exported as JSON, readable rules, a Python callable and a PL/pgSQL function
that a gateway can call per request.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from .generate.plpgsql import PG_TYPE, pg_routine_name
from .infer.verifier import compare, replay
from .ir import Handler
from .model import Observation, ProcInfo
from .postgres.target import PostgresTarget
from .values import show


def features(o_inputs: dict, clock: datetime, lookups: dict | None = None,
             fetch=None) -> dict[str, Any]:
    """Inputs, clock features and columns of rows looked up by input keys.

    ``lookups`` maps an input parameter to (table, key column); ``fetch(table, col, value)``
    returns that row (or None). The router's gateway can do these lookups because the data
    is replicated to the target during a migration.
    """
    f = dict(o_inputs)
    f["@hour"] = Decimal(clock.hour)
    f["@isodow"] = Decimal(clock.isoweekday())
    f["@day"] = Decimal(clock.day)
    for param, (table, key) in (lookups or {}).items():
        row = fetch(table, key, o_inputs.get(param)) if fetch else None
        f[f"{table}.@exists"] = "Y" if row else "N"
        for c, v in (row or {}).items():
            if c != key:
                f[f"{table}.{c}"] = v
    return f


def discover_lookups(proc: ProcInfo, obs: list[Observation]) -> dict[str, tuple[str, str]]:
    """Input parameters that act as keys of rows the routine reads (seen in the prior state)."""
    out = {}
    for a in proc.signature.inputs:
        for t, info in proc.tables.items():
            if len(info.pk) != 1:
                continue
            key = info.pk[0]
            relevant = [o for o in obs if o.inputs.get(a.name) is not None and t in o.pre_state]
            if len(relevant) < 10:
                continue
            hits = sum(1 for o in relevant if any(r.get(key) == o.inputs[a.name] for r in o.pre_state[t]))
            if hits / len(relevant) >= 0.5:
                out[a.name] = (t, key)
                break
    return out


def _fetch_from(o: Observation):
    def fetch(table, key, value):
        if value is None:
            return None
        return next((r for r in o.pre_state.get(table, []) if r.get(key) == value), None)
    return fetch


@dataclass
class Node:
    leaf: bool
    decision: str = "legacy"       # leaves: new | legacy
    n: int = 0
    safe: int = 0
    feature: str = ""
    kind: str = ""                 # le | eq | null
    value: Any = None
    yes: "Node | None" = None
    no: "Node | None" = None

    def to_json(self) -> dict:
        d = {"leaf": self.leaf, "n": self.n, "safe": self.safe}
        if self.leaf:
            d["decision"] = self.decision
        else:
            v = self.value
            d.update(feature=self.feature, kind=self.kind,
                     value=str(v) if isinstance(v, Decimal) else v,
                     yes=self.yes.to_json(), no=self.no.to_json())
        return d


def _test(kind: str, x, value) -> bool:
    if kind == "null":
        return x is None
    if x is None:
        return False
    if kind == "eq":
        return x == value
    return isinstance(x, Decimal) and x <= value


def _gini(rows) -> float:
    n = len(rows)
    if not n:
        return 0.0
    p = sum(s for _, s in rows) / n
    return 1 - p * p - (1 - p) ** 2


def _candidates(rows, feat):
    vals = [f.get(feat) for f, _ in rows]
    out = []
    if any(v is None for v in vals) and any(v is not None for v in vals):
        out.append(("null", None))
    nums = sorted({v for v in vals if isinstance(v, Decimal)})
    if len(nums) > 1:
        # Thresholds are observed values (x <= a), never midpoints: the "yes" side is then
        # bounded by what was actually seen, which is the conservative choice for cutover.
        step = max(1, len(nums) // 32)
        out += [("le", a) for a in nums[:-1:step]]
    strs = sorted({v for v in vals if isinstance(v, str)})
    out += [("eq", s) for s in strs[:32]]
    return out


def grow(rows, depth: int, max_depth: int, min_support: int) -> Node:
    n = len(rows)
    safe = sum(s for _, s in rows)
    if n == 0 or safe in (0, n) or depth >= max_depth or n < 2 * min_support:
        return Node(leaf=True, n=n, safe=safe,
                    decision="new" if n >= min_support and safe == n else "legacy")
    best = None
    base = _gini(rows)
    feats = sorted({k for f, _ in rows for k in f})
    for feat in feats:
        for kind, value in _candidates(rows, feat):
            yes = [r for r in rows if _test(kind, r[0].get(feat), value)]
            no = [r for r in rows if not _test(kind, r[0].get(feat), value)]
            if not yes or not no:
                continue
            gain = base - (len(yes) * _gini(yes) + len(no) * _gini(no)) / n
            if best is None or gain > best[0] + 1e-12:
                best = (gain, feat, kind, value, yes, no)
    if best is None or best[0] <= 0:
        return Node(leaf=True, n=n, safe=safe, decision="new" if n >= min_support and safe == n else "legacy")
    _, feat, kind, value, yes, no = best
    return Node(leaf=False, n=n, safe=safe, feature=feat, kind=kind, value=value,
                yes=grow(yes, depth + 1, max_depth, min_support),
                no=grow(no, depth + 1, max_depth, min_support))


class Router:
    def __init__(self, proc: ProcInfo, root: Node, ready_regions: set[str], regions: dict[str, bool],
                 lookups: dict | None = None):
        self.proc = proc
        self.root = root
        self.ready_regions = ready_regions
        self.regions = regions
        self.lookups = lookups or {}

    def route(self, inputs: dict, clock: datetime, fetch=None) -> str:
        f = features(inputs, clock, self.lookups, fetch)
        node = self.root
        while not node.leaf:
            node = node.yes if _test(node.kind, f.get(node.feature), node.value) else node.no
        return node.decision

    # ------------------------------------------------------------- exports
    def rules(self) -> list[str]:
        out = []

        def walk(node, conds):
            if node.leaf:
                if node.decision == "new":
                    out.append(" AND ".join(conds) or "always")
                return
            c = _cond_text(node)
            walk(node.yes, conds + [c])
            walk(node.no, conds + [f"NOT ({c})"])
        walk(self.root, [])
        return out

    def to_plpgsql(self, schema: str = "mig") -> str:
        params = [f"{a.name} {PG_TYPE.get(a.data_type, 'text')}" for a in self.proc.signature.inputs]
        name = f"{schema}.route__{pg_routine_name(self.proc.signature.name)}"

        def expr(node) -> str:
            if node.leaf:
                return f"'{node.decision}'"
            return f"CASE WHEN {_cond_sql(node, self.lookups)} THEN {expr(node.yes)} ELSE {expr(node.no)} END"
        joins = "".join(
            f"\n  LEFT JOIN {schema}.{t} AS lk_{t} ON lk_{t}.{k} = {param}"
            for param, (t, k) in self.lookups.items())
        return (f"CREATE OR REPLACE FUNCTION {name}({', '.join(params + ['p_clock timestamp DEFAULT localtimestamp'])})\n"
                f"RETURNS text LANGUAGE sql STABLE AS $$\n  SELECT {expr(self.root)}\n"
                f"  FROM (SELECT 1) AS one{joins}\n$$;")

    def save(self, out_dir: Path, evaluation: dict) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "router.json").write_text(json.dumps(
            {"proc": self.proc.name, "tree": self.root.to_json(), "regions": self.regions,
             "evaluation": evaluation}, indent=2))
        (out_dir / "router.sql").write_text(self.to_plpgsql() + "\n")
        lines = [f"# Cutover router: {self.proc.name}", "",
                 f"Regions ready: {sum(self.regions.values())}/{len(self.regions)}. "
                 "Calls go to the **new** system only when they match one of these rules; "
                 "everything else stays on the **legacy** system.", ""]
        lines += [f"- {r}" for r in self.rules()] or ["- (no rule: everything stays on legacy)"]
        lines += ["", "## Evaluation on held-out observations", ""]
        lines += [f"- {k}: {v}" for k, v in evaluation.items()]
        (out_dir / "ROUTER.md").write_text("\n".join(lines) + "\n")


def _cond_text(node: Node) -> str:
    if node.kind == "null":
        return f"{node.feature} IS NULL"
    if node.kind == "eq":
        return f"{node.feature} = {node.value!r}"
    return f"{node.feature} <= {show(node.value)}"


def _cond_sql(node: Node, lookups: dict) -> str:
    f = {"@hour": "extract(hour from p_clock)", "@isodow": "extract(isodow from p_clock)",
         "@day": "extract(day from p_clock)"}.get(node.feature, node.feature)
    if "." in node.feature:
        table, col = node.feature.split(".", 1)
        key = next((k for t, k in lookups.values() if t == table), "id")
        f = (f"(CASE WHEN lk_{table}.{key} IS NULL THEN 'N' ELSE 'Y' END)" if col == "@exists"
             else f"lk_{table}.{col}")
    if node.kind == "null":
        return f"{f} IS NULL"
    if node.kind == "eq":
        return f"{f} IS NOT DISTINCT FROM '{node.value}'"
    return f"coalesce({f} <= {node.value}, false)"


def region_readiness(proc: ProcInfo, obs: list[Observation], handler: Handler | None = None,
                     sql: str | None = None) -> tuple[dict[str, bool], list[bool]]:
    """Per region: does the candidate implementation reproduce every observation in it?"""
    if handler is not None:
        matches = [not compare(o, got) for o, got in replay(handler, proc, obs)]
    else:
        pg = PostgresTarget()
        try:
            pg.install(proc, sql)
            matches = [not compare(o, pg.run(proc, o)) for o in obs]
        finally:
            pg.close()
    regions: dict[str, bool] = {}
    for o, ok in zip(obs, matches):
        regions[o.path] = regions.get(o.path, True) and ok
    return regions, matches


def _leaf_for(node: Node, f: dict) -> Node:
    while not node.leaf:
        node = node.yes if _test(node.kind, f.get(node.feature), node.value) else node.no
    return node


def build(proc: ProcInfo, train: list[Observation], test: list[Observation], regions: dict[str, bool],
          max_depth: int = 5, min_support: int = 10, validation: float = 0.3) -> tuple[Router, dict]:
    lookups = discover_lookups(proc, train)
    rows = [(features(o.inputs, o.clock, lookups, _fetch_from(o)), 1 if regions.get(o.path) else 0)
            for o in train if not o.session or o.step == 0]
    # Deterministic split: every k-th row goes to validation.
    k = max(2, round(1 / validation)) if validation else 0
    fit = [r for i, r in enumerate(rows) if not k or i % k]
    val = [r for i, r in enumerate(rows) if k and not i % k]
    root = grow(fit, 0, max_depth, min_support)
    # Validation pruning: a "new" leaf that receives any unsafe validation row is demoted,
    # and so is one that no validation row confirms.
    confirmed: dict[int, int] = {}
    for f, safe in val:
        leaf = _leaf_for(root, f)
        if leaf.decision == "new":
            if not safe:
                leaf.decision = "legacy"
            confirmed[id(leaf)] = confirmed.get(id(leaf), 0) + safe

    def demote_unconfirmed(node):
        if node.leaf:
            if node.decision == "new" and val and not confirmed.get(id(node)):
                node.decision = "legacy"
            return
        demote_unconfirmed(node.yes)
        demote_unconfirmed(node.no)
    demote_unconfirmed(root)
    router = Router(proc, root, {r for r, ok in regions.items() if ok}, regions, lookups)
    routed_new = [o for o in test if router.route(o.inputs, o.clock, _fetch_from(o)) == "new"]
    unsafe = [o for o in routed_new if not regions.get(o.path, False)]
    ev = {
        "held-out calls": len(test),
        "routed to new": f"{len(routed_new)} ({100 * len(routed_new) / max(1, len(test)):.0f}%)",
        "routed to new but in a region that is NOT ready": len(unsafe),
        "calls in ready regions": sum(1 for o in test if regions.get(o.path, False)),
        "state lookups used": ", ".join(f"{p} -> {t}.{k}" for p, (t, k) in lookups.items()) or "none",
    }
    return router, ev
