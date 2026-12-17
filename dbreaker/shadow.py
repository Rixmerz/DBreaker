"""Phase 1 — equivalence oracle for migrations done by third parties.

It does not matter who wrote the new code (ora2pg, AWS SCT, an LLM, a human
team): it is installed in PostgreSQL and compared in shadow mode against the
observed behavior of the original Oracle (traffic + probes + holdout).

The report groups by *behavior region* (trace path + error code), so it says
which regions are ready for cutover and which are not, with concrete
counterexamples, and which were never observed (coverage).
"""
from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .infer.verifier import compare
from .model import Observation, ProcInfo
from .postgres.target import PostgresTarget
from .values import show
from .workspace import Workspace


@dataclass
class Region:
    path: str
    outcome: str          # OK | ERROR <code>
    statements: list[str]
    total: int = 0
    passed: int = 0
    origins: dict = field(default_factory=dict)
    examples: list[str] = field(default_factory=list)

    @property
    def ready(self) -> bool:
        return self.total > 0 and self.passed == self.total


@dataclass
class ShadowReport:
    proc: str
    source: str
    total: int
    passed: int
    regions: list[Region]

    @property
    def verdict(self) -> str:
        if self.passed == self.total:
            return "EQUIVALENT on everything observed"
        ready = sum(r.ready for r in self.regions)
        return f"NOT EQUIVALENT ({ready}/{len(self.regions)} regions ready)"

    def markdown(self) -> str:
        lines = [
            f"# Shadow verification: {self.proc}",
            "",
            f"Verified code: `{self.source}`",
            "",
            f"**Verdict: {self.verdict}** — {self.passed}/{self.total} observations match "
            f"the original Oracle.",
            "",
            "| region (trace path) | outcome | observations | matching | status |",
            "| --- | --- | --- | --- | --- |",
        ]
        for r in sorted(self.regions, key=lambda r: (r.ready, -r.total)):
            orig = ", ".join(f"{k}={v}" for k, v in sorted(r.origins.items()))
            lines.append(f"| `{r.path}` | {r.outcome} | {r.total} ({orig}) | {r.passed} | "
                         f"{'ready' if r.ready else '**NOT ready**'} |")
        lines += ["", "## Regions", ""]
        for r in sorted(self.regions, key=lambda r: (r.ready, -r.total)):
            lines.append(f"### `{r.path}` — {r.outcome} — {'ready' if r.ready else 'NOT ready'}")
            lines.append("SQL executed by the original in this region:")
            lines += [f"- `{s}`" for s in r.statements] or ["- (none)"]
            if r.examples:
                lines.append("")
                lines.append("Counterexamples:")
                lines += [f"```\n{e}\n```" for e in r.examples]
            lines.append("")
        lines += [
            "## Coverage",
            "",
            "Only what was observed is certified. A region that traffic and probes never "
            "exercised does not appear in this table: broaden the exploration (`dbreaker probe`, "
            "`dbreaker certify -n`) before cutover, or keep that region on the legacy system "
            "through the cutover router.",
        ]
        return "\n".join(lines)


def _outcome(o: Observation) -> str:
    return f"ERROR {o.error['code']}" if o.error else "OK"


def verify_external(ws: Workspace, proc_name: str, sql_file: str | Path, schema: str = "mig",
                    kinds=("traffic", "probes", "holdout"), max_examples: int = 3) -> ShadowReport:
    proc: ProcInfo = ws.proc(proc_name)
    code = Path(sql_file).read_text()
    obs = [o for k in kinds for o in ws.store(proc_name, k).load()]
    regions: dict[str, Region] = {}
    pg = PostgresTarget(schema=schema)
    try:
        pg.install(proc, code)
        for o in obs:
            key = o.path
            r = regions.get(key)
            if r is None:
                r = regions[key] = Region(path=key, outcome=_outcome(o),
                                          statements=sorted({e.sql for e in o.trace}))
            r.total += 1
            r.origins[o.origin] = r.origins.get(o.origin, 0) + 1
            reasons = compare(o, pg.run(proc, o))
            if not reasons:
                r.passed += 1
            elif len(r.examples) < max_examples:
                r.examples.append(o.summary() + "\n  " + "\n  ".join(reasons))
    finally:
        pg.close()
    rep = ShadowReport(proc=proc_name, source=str(sql_file), total=len(obs),
                       passed=sum(r.passed for r in regions.values()), regions=list(regions.values()))
    out = ws.dir(proc_name)
    (out / "SHADOW_REPORT.md").write_text(rep.markdown())
    (out / "shadow_report.json").write_text(json.dumps(
        {**asdict(rep), "verdict": rep.verdict}, indent=2, ensure_ascii=False, default=show))
    return rep
