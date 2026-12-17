"""Phase 2 — forensic assessment: size up a migration from a dump alone.

Input: a schema restored from a dump (Data Pump export) into a clone you control, with
NO production traffic. Output: an inventory and a readiness assessment per routine, to
quote and plan a migration before full access exists. It is probabilistic by nature:

- dictionary facts: signature, wrapped or not, packaged (may keep session state),
  transitive table/sequence dependencies, table triggers reached, references to
  packages with effects outside the database (UTL_HTTP, UTL_FILE, DBMS_SCHEDULER, ...)
  and database links;
- synthetic probing: probes generated from the dump's own data domains (no traffic),
  measuring how many distinct trace paths appear and whether discovery saturates,
  which error codes occur, and whether the code commits inside (autonomous
  transactions) or fires trigger SQL;
- a rough effort estimate and a readiness tier (green / amber / red).
"""
from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

import oracledb

from .explore.probes import ProbeGenerator
from .oracle import catalog
from .oracle.clone import OracleClone

# Constructs the IR cannot express (yet): found in the traced SQL during synthetic probing.
SQL_GAPS = {
    "CONNECT BY": "hierarchical query (CONNECT BY)", " OVER (": "analytic/window function",
    "PIVOT": "PIVOT/UNPIVOT", "MERGE INTO": "MERGE statement", "ROWNUM": "ROWNUM",
    "LISTAGG": "LISTAGG", "REGEXP_": "regular expressions", "XMLTYPE": "XMLTYPE", "DBMS_LOB": "LOB API",
    "SYSTIMESTAMP": "SYSTIMESTAMP (not frozen by FIXED_DATE)",
    "CURRENT_TIMESTAMP": "CURRENT_TIMESTAMP (not frozen by FIXED_DATE)",
}

EXTERNAL_PACKAGES = {
    "UTL_HTTP": "HTTP calls", "UTL_SMTP": "e-mail", "UTL_TCP": "raw sockets", "UTL_FILE": "files",
    "UTL_MAIL": "e-mail", "DBMS_SCHEDULER": "scheduled jobs", "DBMS_JOB": "scheduled jobs",
    "DBMS_PIPE": "inter-session pipes", "DBMS_AQ": "queues", "DBMS_ALERT": "alerts",
    "DBMS_LOCK": "locks/sleep", "DBMS_SQL": "dynamic SQL", "DBMS_RANDOM": "randomness",
}


@dataclass
class RoutineAssessment:
    name: str
    kind: str
    signature: str
    wrapped: bool
    packaged: bool
    tables: list[str]
    sequences: list[str]
    triggers: list[str]
    external: dict[str, str]
    db_links: list[str]
    code_bytes: int
    probes: int = 0
    discarded: int = 0
    paths: int = 0
    saturation: list[int] = field(default_factory=list)
    saturated: bool = False
    error_codes: dict[str, int] = field(default_factory=dict)
    commits_inside: bool = False
    trigger_sql: bool = False
    tables_written: list[str] = field(default_factory=list)
    unsupported: list[str] = field(default_factory=list)  # blocks inference: types the IR has no domain for
    ir_gaps: list[str] = field(default_factory=list)      # SQL constructs that may need IR extensions
    tier: str = ""
    effort_hours: float = 0.0
    notes: list[str] = field(default_factory=list)


def _routines(conn) -> list[str]:
    cur = conn.cursor()
    names = catalog.list_procs(conn)
    cur.execute("""select lower(object_name) || '.' || lower(procedure_name) from user_procedures
                    where object_type = 'PACKAGE' and procedure_name is not null
                    order by 1""")
    return names + [r[0] for r in cur]


def _dictionary_facts(conn, name: str) -> RoutineAssessment:
    cur = conn.cursor()
    info = catalog.proc_info(conn, name)
    owner = name.rpartition(".")[0] or name
    cur.execute("""select referenced_name from user_dependencies
                    where name = upper(:o) and referenced_owner in ('SYS', 'PUBLIC')""", o=owner)
    external = {r[0]: EXTERNAL_PACKAGES[r[0]] for r in cur if r[0] in EXTERNAL_PACKAGES}
    cur.execute("""select distinct referenced_link_name from user_dependencies
                    where name = upper(:o) and referenced_link_name is not null""", o=owner)
    links = [r[0] for r in cur]
    triggers = []
    for t in info.tables:
        cur.execute("select lower(trigger_name) from user_triggers where table_name = upper(:t) "
                    "and status = 'ENABLED'", t=t)
        triggers += [r[0] for r in cur]
    unsupported = []
    pkg, _, sub = name.rpartition(".")
    cur.execute("""select argument_name, data_type from user_arguments
                    where object_name = upper(:p) and nvl(package_name, '#') = nvl(upper(:k), '#')
                      and data_level = 0 and data_type is not null""", p=sub, k=pkg or None)
    for an, dt in cur.fetchall():
        if catalog.norm_arg_type(dt) not in catalog.SUPPORTED_ARG_TYPES:
            unsupported.append(f"parameter {(an or 'RETURN').lower()} of type {dt}")
    for t, tinfo in info.tables.items():
        for c in tinfo.columns:
            if c.data_type not in ("NUMBER", "VARCHAR2", "CHAR", "DATE"):
                unsupported.append(f"column {t}.{c.name} of type {c.data_type}")
    cur.execute("select nvl(sum(length(text)), 0) from user_source where name = upper(:o)", o=owner)
    size = int(cur.fetchone()[0])
    return RoutineAssessment(
        name=name, kind=info.signature.kind, signature=info.signature.describe(), wrapped=info.wrapped,
        packaged="." in name, tables=sorted(info.tables), sequences=info.sequences,
        triggers=sorted(set(triggers)), external=external, db_links=links, code_bytes=size,
        unsupported=unsupported)


def _probe(clone: OracleClone, ra: RoutineAssessment, n: int, seed: int) -> None:
    proc = clone.proc(ra.name)
    clone.restore_baseline()
    baseline = clone.snapshot(list(proc.tables))
    gen = ProbeGenerator(proc, [], baseline, seed)
    seen: set[str] = set()
    written: set[str] = set()
    seq_base = 700_000
    for p in gen.generate(n):
        seqs = {s: seq_base + 50_000 * i for i, s in enumerate(proc.sequences)}
        seq_base += 1000
        try:
            if p.more:
                obs = clone.call_session(proc, p.steps(), seqs, "assess", restore=True, patch=p.patch)
            else:
                obs = [clone.call(proc, p.inputs, p.clock, seqs, "assess", restore=True, patch=p.patch)]
        except oracledb.DatabaseError:
            clone.conn.rollback()
            ra.discarded += 1
            continue
        ra.probes += 1
        for o in obs:
            seen.add(o.path)
            code = str(o.error["code"]) if o.error else "OK"
            ra.error_codes[code] = ra.error_codes.get(code, 0) + 1
            ra.commits_inside |= any(e.op == "COMMIT" for e in o.trace)
            ra.trigger_sql |= any(e.dep >= 2 for e in o.trace)
            for e in o.trace:
                up = " " + e.sql.upper()
                for pattern, what in SQL_GAPS.items():
                    if pattern in up and what not in ra.ir_gaps:
                        ra.ir_gaps.append(what)
            written |= set(o.diff)
        ra.saturation.append(len(seen))
    clone.restore_baseline()
    ra.paths = len(seen)
    ra.tables_written = sorted(written)
    tail = ra.saturation[int(len(ra.saturation) * 0.7):]
    ra.saturated = bool(tail) and tail[0] == tail[-1]


def _grade(ra: RoutineAssessment) -> None:
    red, amber = [], []
    if ra.external:
        red.append("effects outside the database: " + ", ".join(f"{k} ({v})" for k, v in ra.external.items()))
    if ra.db_links:
        red.append("database links: " + ", ".join(ra.db_links))
    if ra.packaged:
        amber.append("packaged: may keep session (package) state; probe as sessions")
    if ra.commits_inside:
        amber.append("commits inside the call (autonomous transaction or explicit COMMIT)")
    if ra.trigger_sql or ra.triggers:
        amber.append("trigger cascade on dependent tables")
    if not ra.saturated:
        amber.append("path discovery did not saturate: more probing/traffic needed")
    if ra.probes == 0:
        red.append("no valid probe could be run")
    if ra.unsupported:
        red.append("not expressible in the IR yet: " + "; ".join(ra.unsupported))
    if ra.ir_gaps:
        amber.append("SQL constructs that may need IR extensions or manual work: " + ", ".join(ra.ir_gaps))
    ra.tier = "red" if red else "amber" if amber else "green"
    ra.notes = red + amber
    # Deliberately simple, explainable heuristic (hours of engineering incl. certification).
    hours = 2 + 1.5 * ra.paths + 1.0 * len(ra.tables_written) + 0.5 * len(ra.tables)
    hours += 4 * ra.packaged + 3 * ra.commits_inside + 2 * bool(ra.triggers) + 8 * len(ra.external)
    hours += 4 * (not ra.saturated)
    ra.effort_hours = round(hours, 1)


def assess(workdir: str | Path, names: list[str] | None = None, n: int = 60, seed: int = 1,
           log=print) -> list[RoutineAssessment]:
    t0 = time.time()
    clone = OracleClone()
    try:
        if not clone.has_baseline():
            clone.save_baseline()
        names = names or _routines(clone.conn)
        out = []
        for name in names:
            ra = _dictionary_facts(clone.conn, name)
            _probe(clone, ra, n, seed)
            _grade(ra)
            log(f"  {name}: tier={ra.tier} paths={ra.paths} probes={ra.probes} ~{ra.effort_hours}h")
            out.append(ra)
    finally:
        clone.close()
    root = Path(workdir)
    root.mkdir(parents=True, exist_ok=True)
    (root / "assessment.json").write_text(json.dumps([asdict(r) for r in out], indent=2))
    (root / "ASSESSMENT.md").write_text(render(out, round(time.time() - t0)))
    return out


def render(rows: list[RoutineAssessment], seconds: int) -> str:
    total = sum(r.effort_hours for r in rows)
    lines = [
        "# Forensic assessment",
        "",
        f"{len(rows)} routines assessed from a restored dump with no production traffic "
        f"({seconds}s). Estimated effort: **~{total:.0f} hours** including certification. "
        "This is a sizing aid, not a certificate: only observed behavior can be certified.",
        "",
        "| routine | tier | wrapped | paths found | saturated | tables (written) | flags | est. hours |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in sorted(rows, key=lambda r: ({"red": 0, "amber": 1, "green": 2}[r.tier], -r.effort_hours)):
        flags = []
        if r.packaged:
            flags.append("package state?")
        if r.commits_inside:
            flags.append("commit inside")
        if r.triggers:
            flags.append("triggers")
        if r.external:
            flags.append("external: " + ",".join(r.external))
        if r.unsupported:
            flags.append("unsupported types")
        if r.ir_gaps:
            flags.append("IR gaps: " + ", ".join(r.ir_gaps))
        lines.append(f"| `{r.name}` | {r.tier} | {'yes' if r.wrapped else 'no'} | {r.paths} | "
                     f"{'yes' if r.saturated else 'no'} | {len(r.tables)} ({len(r.tables_written)}) | "
                     f"{'; '.join(flags) or '—'} | {r.effort_hours} |")
    lines += ["", "## Details", ""]
    for r in rows:
        lines += [
            f"### `{r.name}` — {r.tier}",
            f"- signature: `{r.signature}`",
            f"- dependencies: tables {', '.join(r.tables) or '—'}; sequences {', '.join(r.sequences) or '—'}; "
            f"triggers {', '.join(r.triggers) or '—'}",
            f"- synthetic probes: {r.probes} valid, {r.discarded} discarded; paths found over time: "
            f"{r.saturation[::max(1, len(r.saturation) // 10)]}",
            f"- outcomes: " + ", ".join(f"{k}×{v}" for k, v in sorted(r.error_codes.items())),
            f"- tables written: {', '.join(r.tables_written) or '—'}",
        ]
        lines += [f"- {note}" for note in r.notes]
        lines.append("")
    return "\n".join(lines)
