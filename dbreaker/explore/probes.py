"""Probe generator that never reads the source.

A probe = (clock, state mutations, inputs). It is built only from what is
observable: signature, value domains seen in the traffic and in the
baseline, calendar pivots (month end, year end, leap year) and edge values.
It serves two purposes:

- exploration: the agent/engine uses it to exercise rare branches;
- certification (holdout): fresh probes, generated AFTER inference,
  that the engine has never seen.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from decimal import Decimal

from ..model import Observation, ProcInfo
from ..values import canon


@dataclass
class Probe:
    inputs: dict
    clock: datetime
    patch: list[dict] = field(default_factory=list)
    note: str = ""
    # Further calls in the same session: (inputs, minutes after the first call).
    more: list[tuple[dict, int]] = field(default_factory=list)

    def steps(self) -> list[tuple[dict, datetime]]:
        return [(self.inputs, self.clock)] + [(i, self.clock + timedelta(minutes=m)) for i, m in self.more]


def calendar_pivots(year: int) -> list[datetime]:
    days = []
    for m in range(1, 13):
        first = datetime(year, m, 1)
        nxt = datetime(year + (m == 12), m % 12 + 1, 1)
        days += [first, nxt - timedelta(days=1), nxt - timedelta(days=2)]
    days.append(datetime(2028, 2, 29))
    return days


def _domains(baseline: dict[str, list[dict]]) -> dict[tuple[str, str], list]:
    dom: dict[tuple[str, str], list] = {}
    for t, rows in baseline.items():
        for r in rows:
            for c, v in r.items():
                lst = dom.setdefault((t, c), [])
                if v is not None and canon(v) not in {canon(x) for x in lst[:200]}:
                    lst.append(v)
    return dom


def _num_variants(rng: random.Random, v: Decimal) -> Decimal:
    choice = rng.random()
    if choice < 0.25:
        return v + rng.choice([Decimal("-1"), Decimal("1"), Decimal("-0.01"), Decimal("0.01")])
    if choice < 0.6:
        return (v * Decimal(str(round(rng.uniform(0.3, 1.8), 3)))).quantize(Decimal("0.01"))
    if choice < 0.75:
        return Decimal(0)
    return (Decimal(rng.choice([1, 5, 10, 50])) * Decimal(10) ** rng.randint(2, 7)).quantize(Decimal(1))


class ProbeGenerator:
    def __init__(self, proc: ProcInfo, traffic: list[Observation], baseline: dict[str, list[dict]],
                 seed: int):
        self.proc = proc
        self.rng = random.Random(seed)
        self.baseline = baseline
        self.dom = _domains({t: baseline.get(t, []) for t in proc.tables})
        self.inputs_seen: dict[str, list] = {}
        for o in traffic:
            for k, v in o.inputs.items():
                self.inputs_seen.setdefault(k, []).append(v)
        clocks = [o.clock for o in traffic] or [datetime(2026, 1, 5, 12)]
        self.cmin, self.cmax = min(clocks), max(clocks)

    def _clock(self) -> datetime:
        r = self.rng
        if r.random() < 0.35:
            d = r.choice(calendar_pivots(self.cmin.year) + calendar_pivots(self.cmin.year + 1))
        else:
            span = (self.cmax - self.cmin).days + 60
            d = self.cmin + timedelta(days=r.randint(0, max(span, 1)))
        return datetime(d.year, d.month, d.day, r.randint(0, 23), r.randint(0, 59), r.randint(0, 59))

    def _input(self, arg) -> object:
        r = self.rng
        seen = self.inputs_seen.get(arg.name, [])
        if arg.data_type in ("NUMBER", "INTEGER"):
            pool = list(seen)
            for (t, c), vals in self.dom.items():
                if c == "id" or arg.name.endswith(c) or arg.name.endswith(t.rstrip("s") + "_id"):
                    pool += [v for v in vals if isinstance(v, Decimal)]
            pool = [v for v in pool if isinstance(v, Decimal)]
            x = r.random()
            if x < 0.06:
                return None
            if not pool or x < 0.2:
                return _num_variants(r, Decimal(r.choice(pool)) if pool else Decimal(100))
            return r.choice(pool)
        if arg.data_type in ("VARCHAR2", "CHAR"):
            if not seen:  # no traffic (forensic mode): borrow strings from the data itself
                seen = [v for (t, c), vals in self.dom.items() for v in vals if isinstance(v, str)]
            if not seen or r.random() < 0.08:
                return None
            v = r.choice(seen)
            if isinstance(v, str) and r.random() < 0.25:
                v = v[: r.randint(0, len(v))] or None  # short / empty strings (= NULL in Oracle)
            return v
        if arg.data_type == "DATE":
            return self._clock()
        return None

    def _patch(self, clock: datetime) -> list[dict]:
        r = self.rng
        patches = []
        tables = [t for t in self.proc.tables if self.baseline.get(t)]
        for _ in range(r.choice([0, 1, 1, 2, 3])):
            if not tables:
                break
            t = r.choice(tables)
            info = self.proc.tables[t]
            row = r.choice(self.baseline[t])
            cols = [c for c in info.columns if c.name not in info.pk]
            if not cols:
                continue
            c = r.choice(cols)
            if c.data_type == "NUMBER":
                base = row[c.name] if row[c.name] is not None else Decimal(1000)
                v = r.choice(self.dom.get((t, c.name), [base])) if r.random() < 0.4 else _num_variants(r, base)
                if c.scale is not None:
                    v = Decimal(v).quantize(Decimal(1).scaleb(-c.scale))
                if v < 0:
                    v = -v
            elif c.data_type == "DATE":
                if c.nullable and r.random() < 0.15:
                    v = None
                else:
                    k = r.choice([-3, -2, -1, 0, 1, 2, 6, 7, 8, 29, 30, 31, 32, 45, 60, 90])
                    v = datetime(clock.year, clock.month, clock.day) - timedelta(days=k)
            else:
                vals = self.dom.get((t, c.name), [])
                if not vals:
                    continue
                v = r.choice(vals)
            patches.append({"table": t, "key": {k: row[k] for k in info.pk}, "set": {c.name: v}})
        return patches

    @property
    def stateful(self) -> bool:
        """Packaged routines may keep state in package globals: probe them as sessions."""
        return "." in self.proc.signature.name

    def generate(self, n: int) -> list[Probe]:
        out = []
        for i in range(n):
            clock = self._clock()
            inputs = {a.name: self._input(a) for a in self.proc.signature.inputs}
            more = []
            if self.stateful:
                prev = inputs
                for k in range(self.rng.choice([0, 1, 2, 3, 4, 5])):
                    nxt = dict(prev) if self.rng.random() < 0.5 else {
                        a.name: self._input(a) for a in self.proc.signature.inputs}
                    more.append((nxt, 3 * (k + 1)))
                    prev = nxt
            out.append(Probe(inputs=inputs, clock=clock, patch=self._patch(clock), note=f"gen#{i}",
                             more=more))
        return out
