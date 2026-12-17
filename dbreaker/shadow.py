"""Fase 1 — oráculo de equivalencia para migraciones hechas por terceros.

No importa quién escribió el código nuevo (ora2pg, AWS SCT, un LLM, un equipo
humano): se instala en PostgreSQL y se compara en sombra contra el
comportamiento observado del Oracle original (tráfico + sondas + holdout).

El reporte agrupa por *región de comportamiento* (camino de traza + código de
error), de modo que dice qué regiones están listas para el corte y cuáles no,
con contraejemplos concretos, y cuáles nunca se observaron (cobertura).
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
            return "EQUIVALENTE en todo lo observado"
        ready = sum(r.ready for r in self.regions)
        return f"NO EQUIVALENTE ({ready}/{len(self.regions)} regiones listas)"

    def markdown(self) -> str:
        lines = [
            f"# Verificación en sombra: {self.proc}",
            "",
            f"Código verificado: `{self.source}`",
            "",
            f"**Veredicto: {self.verdict}** — {self.passed}/{self.total} observaciones coinciden "
            f"con el Oracle original.",
            "",
            "| región (camino de traza) | resultado | observaciones | coinciden | estado |",
            "| --- | --- | --- | --- | --- |",
        ]
        for r in sorted(self.regions, key=lambda r: (r.ready, -r.total)):
            orig = ", ".join(f"{k}={v}" for k, v in sorted(r.origins.items()))
            lines.append(f"| `{r.path}` | {r.outcome} | {r.total} ({orig}) | {r.passed} | "
                         f"{'listo' if r.ready else '**NO listo**'} |")
        lines += ["", "## Regiones", ""]
        for r in sorted(self.regions, key=lambda r: (r.ready, -r.total)):
            lines.append(f"### `{r.path}` — {r.outcome} — {'listo' if r.ready else 'NO listo'}")
            lines.append("SQL que ejecuta el original en esta región:")
            lines += [f"- `{s}`" for s in r.statements] or ["- (ninguno)"]
            if r.examples:
                lines.append("")
                lines.append("Contraejemplos:")
                lines += [f"```\n{e}\n```" for e in r.examples]
            lines.append("")
        lines += [
            "## Cobertura",
            "",
            "Solo se certifica lo observado. Una región que el tráfico y las sondas nunca "
            "ejercitaron no aparece en esta tabla: amplíe la exploración (`dbreaker probe`, "
            "`dbreaker certify -n`) antes del corte, o mantenga esa región en el sistema legacy "
            "mediante el router de cutover.",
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
