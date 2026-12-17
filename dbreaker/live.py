"""Live shadow mode: compare every production call as it happens.

The legacy system stays the source of truth: each call is executed on Oracle and its
result is returned to the caller unchanged. In the background the same call is replayed
on the migrated PostgreSQL code with the same prior state, clock and sequences, and the
two outcomes are compared. Mismatches are logged per behavior region, so a team can watch
equivalence on real traffic before and during cutover.

In a real deployment the PostgreSQL side is kept in sync by replication (CDC); here the
prior state captured from Oracle for each call stands in for perfectly synced data.
"""
from __future__ import annotations

import json
import time
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from .infer.verifier import compare
from .model import Observation, ObservationStore, ProcInfo
from .oracle.clone import OracleClone
from .postgres.target import PostgresTarget


@dataclass
class RegionStats:
    calls: int = 0
    matched: int = 0
    examples: list[str] = field(default_factory=list)


class LiveShadow:
    """Drop-in wrapper around an OracleClone: same call API, plus shadow comparison."""

    def __init__(self, clone: OracleClone, code: dict[str, str], store_dir: str | Path,
                 pg: PostgresTarget | None = None, max_examples: int = 5):
        self.clone = clone
        self.cur = clone.cur
        self.pg = pg or PostgresTarget()
        self.code = code
        self.dir = Path(store_dir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.max_examples = max_examples
        self.stats: dict[str, dict[str, RegionStats]] = defaultdict(lambda: defaultdict(RegionStats))
        self.latency_ms: list[float] = []
        self._installed: set[str] = set()

    # --- OracleClone-compatible surface used by workloads
    def proc(self, name: str) -> ProcInfo:
        info = self.clone.proc(name)
        if name not in self._installed and name in self.code:
            self.pg.install(info, self.code[name])
            self._installed.add(name)
        return info

    def restore_baseline(self) -> None:
        self.clone.restore_baseline()

    def call(self, proc: ProcInfo, *a, **kw) -> Observation:
        o = self.clone.call(proc, *a, **kw)
        self._shadow(proc, [o])
        return o

    def call_session(self, proc: ProcInfo, *a, **kw) -> list[Observation]:
        obs = self.clone.call_session(proc, *a, **kw)
        self._shadow(proc, obs)
        return obs

    # --- comparison
    def _shadow(self, proc: ProcInfo, obs: list[Observation]) -> None:
        if proc.name not in self._installed:
            return
        for o in obs:
            t0 = time.perf_counter()
            reasons = compare(o, self.pg.run(proc, o))
            self.latency_ms.append((time.perf_counter() - t0) * 1000)
            region = f"{o.path} {'ERROR ' + str(o.error['code']) if o.error else 'OK'}"
            st = self.stats[proc.name][region]
            st.calls += 1
            if not reasons:
                st.matched += 1
            elif len(st.examples) < self.max_examples:
                st.examples.append(o.summary() + "\n  " + "\n  ".join(reasons))
        ObservationStore(self.dir / f"{proc.name}.live.jsonl.gz").append(obs)

    def report(self) -> str:
        lines = ["# Live shadow report", ""]
        for proc, regions in self.stats.items():
            calls = sum(r.calls for r in regions.values())
            ok = sum(r.matched for r in regions.values())
            lines += [f"## `{proc}` — {ok}/{calls} live calls matched", "",
                      "| region | calls | matched | status |", "| --- | --- | --- | --- |"]
            for name, r in sorted(regions.items(), key=lambda kv: -kv[1].calls):
                lines.append(f"| `{name}` | {r.calls} | {r.matched} | "
                             f"{'ready' if r.matched == r.calls else '**NOT ready**'} |")
            for name, r in regions.items():
                for e in r.examples:
                    lines += ["", f"Mismatch in `{name}`:", "```", e, "```"]
            lines.append("")
        if self.latency_ms:
            s = sorted(self.latency_ms)
            lines.append(f"Shadow replay latency: p50 {s[len(s) // 2]:.1f} ms, "
                         f"p95 {s[int(len(s) * 0.95)]:.1f} ms over {len(s)} calls.")
        text = "\n".join(lines)
        (self.dir / "LIVE_REPORT.md").write_text(text)
        (self.dir / "live_stats.json").write_text(json.dumps(
            {p: {k: vars(v) for k, v in r.items()} for p, r in self.stats.items()}, indent=2))
        return text
