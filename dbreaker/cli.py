"""DBreaker CLI.

  python -m dbreaker capture   [--procs ...]        simulated production traffic -> corpus
  python -m dbreaker capture   --calls calls.jsonl  replay a real call log on the clone
  python -m dbreaker harvest-calls TRACE... --procs P  build a call log from application 10046 traces
  python -m dbreaker dossier   PROC                 dossier for the inference engine
  python -m dbreaker show      PROC [--path P] [--id I] [--origin O] [-n N]
  python -m dbreaker probe     PROC --set k=v ... [--clock ISO] [--patch JSON]
  python -m dbreaker check     PROC handler.py      does it explain every observation?
  python -m dbreaker infer     PROC                 CEGIS loop with an LLM via API
  python -m dbreaker certify   PROC [handler.py]    holdout: Oracle vs IR vs PL/pgSQL
  python -m dbreaker shadow    PROC code.sql        Phase 1: verify third-party PL/pgSQL
  python -m dbreaker live      --suite v1           live shadow of migrated code on new traffic
  python -m dbreaker router    PROC --sql f.sql     cutover router by behavior region
  python -m dbreaker document  RUNS/PROC ...        formal business logic document (no target database)
  python -m dbreaker assess    [--procs ...]        Phase 2: forensic assessment (dump only)
  python -m dbreaker report                         certificate summary
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

from .config import settings
from .workspace import Workspace

LAB = Path(__file__).resolve().parents[1] / "lab"
DEFAULT_PROCS = ["pr_apply_payment", "pr_calculate_interest", "pr_evaluate_delinquency", "fn_risk_category"]
SUITES = {
    "v1": ("run_traffic", DEFAULT_PROCS),
    "v2": ("run_traffic_v2", ["pr_transfer", "pr_reverse_transfer"]),
    "v3": ("run_traffic_v3", ["pkg_teller.withdraw"]),
    "v4": ("run_traffic_v4", ["pr_customer_statement"]),
    "pg": ("run_traffic_pg", ["fn_register_sale"]),  # with DBK_SOURCE=postgres
    "pgclock": ("run_traffic_pg", ["fn_current_price"]),  # DBK_SOURCE=postgres, libfaketime cluster
    "mssql": ("run_traffic_mssql", ["usp_transfer_stock"]),  # with DBK_SOURCE=sqlserver
}


def _value(s: str):
    if s.lower() in ("null", "none"):
        return None
    try:
        return Decimal(s)
    except Exception:  # noqa: BLE001
        pass
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return s


def _json_value(v):
    if isinstance(v, str):
        try:
            return datetime.fromisoformat(v) if len(v) >= 10 and v[4] == "-" else v
        except ValueError:
            return v
    if isinstance(v, (int, float)):
        return Decimal(str(v))
    return v


def cmd_capture(a, ws: Workspace):
    sys.path.insert(0, str(LAB))
    import workload  # noqa: PLC0415

    from .sources import open_clone
    clone = open_clone()
    try:
        if not clone.has_baseline():
            clone.save_baseline()
        if a.calls:  # a real call log instead of a lab workload
            from .calls import load_calls, replay_calls
            calls = load_calls(a.calls)
            a.procs = a.procs or sorted({c["proc"] for c in calls})
            infos = {p: clone.proc(p) for p in a.procs}
            obs = replay_calls(clone, calls, infos, independent=a.independent)
        else:
            fn_name, default_procs = SUITES[a.suite]
            a.procs = a.procs or default_procs
            obs = getattr(workload, fn_name)(clone, a.procs)
        for p in a.procs:
            ws.save_proc(clone.proc(p))
            mine = [o for o in obs if o.proc == p]
            ws.store(p, "traffic").write(mine)
            ws.store(p, "probes").write([])
            print(f"{p}: {len(mine)} observations, {len({o.path for o in mine})} paths")
        clone.restore_baseline()
    finally:
        clone.close()


def cmd_harvest_calls(a, ws):
    """Extract top-level calls from 10046 traces of application sessions into a call log."""
    from .calls import harvest_calls
    from .sources import open_clone
    clone = open_clone()
    try:
        procs = {p: clone.proc(p) for p in a.procs}
    finally:
        clone.close()
    texts = [Path(f).read_text(errors="replace") for f in a.traces]
    lost: list[str] = []
    calls = harvest_calls(texts, procs, lost)
    with open(a.output, "w") as f:
        for c in calls:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"{len(calls)} calls from {len(texts)} trace file(s) -> {a.output}")
    if lost:
        print(f"WARNING: {len(lost)} top-level executions could not be identified: their cursors were already open "
              "when tracing started. Enable tracing before the application connects to capture them.")


def cmd_dossier(a, ws):
    from .infer import dossier
    text = dossier.build(ws.proc(a.proc), ws.training(a.proc), per_path=a.per_path, limit=a.limit)
    out = ws.dir(a.proc) / "DOSSIER.md"
    out.write_text(text)
    print(text if a.print else f"wrote {out}")


def cmd_show(a, ws):
    from .infer.dossier import render_observation
    proc = ws.proc(a.proc)
    obs = ws.training(a.proc)
    if a.path:
        obs = [o for o in obs if o.path == a.path]
    if a.id:
        obs = [o for o in obs if o.id == a.id]
    if a.origin:
        obs = [o for o in obs if o.origin == a.origin]
    for o in obs[a.skip:a.skip + a.n]:
        print(render_observation(o, proc, max_events=a.events))
        print()
    print(f"({len(obs)} matching observations)")


def cmd_probe(a, ws):
    from .infer.dossier import render_observation
    from .sources import open_clone
    proc = ws.proc(a.proc)
    inputs = {a_.name: None for a_ in proc.signature.inputs}
    for kv in a.set or []:
        k, _, v = kv.partition("=")
        if k not in inputs:
            raise SystemExit(f"'{k}' is not an IN parameter of {proc.signature.describe()}")
        inputs[k] = _value(v)
    patch = json.loads(a.patch) if a.patch else []
    for p in patch:
        for part in ("key", "set", "insert", "delete"):
            if part in p:
                p[part] = {k: _json_value(v) for k, v in p[part].items()}
    clock = datetime.fromisoformat(a.clock) if a.clock else datetime(2026, 1, 15, 12, 0, 0)
    store = ws.store(a.proc, "probes")
    n = len(store.load())
    seqs = {s: 500_000 + 1000 * n + 50_000_000 * i for i, s in enumerate(proc.sequences)}
    steps = [(inputs, clock)]
    for k, spec in enumerate(a.then or [], start=1):
        nxt = dict(steps[-1][0])
        for kv in filter(None, spec.split(",")):
            key, _, v = kv.partition("=")
            if key.strip() not in nxt:
                raise SystemExit(f"'{key}' is not an IN parameter of {proc.signature.describe()}")
            nxt[key.strip()] = _value(v.strip())
        steps.append((nxt, clock + timedelta(minutes=3 * k)))
    clone = open_clone()
    try:
        if len(steps) == 1:
            obs = [clone.call(proc, inputs, clock, seqs, "probe", restore=True, patch=patch,
                              note=a.note or "")]
        else:  # several calls in ONE database session (package state carries over)
            obs = clone.call_session(proc, steps, seqs, "probe", restore=True, patch=patch,
                                     note=a.note or "")
        clone.restore_baseline()
    finally:
        clone.close()
    store.append(obs)
    for o in obs:
        print(render_observation(o, proc, max_events=a.events))
        print()


def cmd_check(a, ws):
    from .infer.loop import feedback_for
    proc = ws.proc(a.proc)
    obs = ws.training(a.proc)
    src = Path(a.handler).read_text()
    h, passed, fb = feedback_for(src, proc, obs, max_cex=a.cex)
    print(fb)
    if h is not None and passed == len(obs):
        print(f"\nOK: program size = {h.size} nodes")
        if a.save:
            ws.handler_path(a.proc).write_text(src)
            print(f"saved to {ws.handler_path(a.proc)}")
        return 0
    return 1


def cmd_infer(a, ws):
    from .infer.loop import AnthropicProposer, infer
    proc = ws.proc(a.proc)
    res = infer(proc, ws.training(a.proc), AnthropicProposer(a.model), max_iters=a.iters)
    if res.ok:
        ws.handler_path(a.proc).write_text(res.best.source)
        print(f"OK size={res.best.size}; saved to {ws.handler_path(a.proc)}")
        return 0
    print("no handler explains every observation")
    return 1


def cmd_certify(a, ws):
    from .certify import certify
    from .ir import parse
    path = Path(a.handler) if a.handler else ws.handler_path(a.proc)
    h = parse(path.read_text())
    c = certify(ws, a.proc, h, n=a.n, seed=a.seed)
    print(f"{a.proc}: {c.verdict}")
    print(f"  training:      {c.training_passed}/{c.training_total}")
    print(f"  holdout IR:    {c.holdout_ir_passed}/{c.holdout_total}")
    print(f"  holdout PG:    {c.holdout_pg_passed}/{c.holdout_total}  "
          f"(paths: {c.holdout_paths}, new vs training: {c.new_paths})")
    print("  outcomes:      " + ", ".join(f"{k}×{v}" for k, v in sorted(c.outcomes.items())))
    if c.untested_outcomes:
        print(f"  NEVER REACHED by fresh probes: {', '.join(c.untested_outcomes)} (raise -n or probe them by hand)")
    print(f"  program size: {c.handler_size} nodes; {c.seconds}s")
    for f in c.failures[:5]:
        print("  FAIL " + f)
    return 0 if c.verdict == "EQUIVALENT" else 1


def cmd_shadow(a, ws):
    from .shadow import verify_external
    rep = verify_external(ws, a.proc, a.sql, schema=a.schema)
    print(f"{a.proc}: {rep.verdict} — {rep.passed}/{rep.total} observations")
    for r in sorted(rep.regions, key=lambda r: (r.ready, -r.total)):
        print(f"  {'ready    ' if r.ready else 'NOT ready'} {r.path} {r.outcome:12s} {r.passed}/{r.total}")
    print(f"report: {ws.dir(a.proc) / 'SHADOW_REPORT.md'}")
    return 0 if rep.passed == rep.total else 1


def cmd_live(a, ws):
    """Run a simulated production period through the legacy system with live shadowing."""
    from datetime import date
    sys.path.insert(0, str(LAB))
    import workload  # noqa: PLC0415

    from .live import LiveShadow
    from .sources import open_clone
    fn_name, procs = SUITES[a.suite]
    code = {}
    for p in procs:
        path = Path(dict(kv.split("=", 1) for kv in (a.code or [])).get(p) or ws.dir(p) / f"{p}.sql")
        if path.exists():
            code[p] = path.read_text()
    if not code:
        raise SystemExit("no migrated code found: run certify first or pass --code proc=file.sql")
    clone = open_clone()
    try:
        live = LiveShadow(clone, code, ws.root / "live")
        getattr(workload, fn_name)(live, procs, start=date.fromisoformat(a.start),
                                   end=date.fromisoformat(a.end), seed=a.seed)
        print(live.report())
        clone.restore_baseline()
    finally:
        clone.close()


def cmd_document(a, ws):
    """Formal business logic specification (Markdown and printable HTML)."""
    from .document import write_document
    glossary = json.loads(Path(a.glossary).read_text()) if a.glossary else {}
    dirs = a.routines or [str(d) for d in sorted(ws.root.iterdir()) if (d / "handler.py").exists()]
    rs = write_document(dirs, Path(a.output), a.title, glossary)
    for r in rs:
        print(f"  {r['title']}: {r['report'].passed}/{r['report'].total} reproduced, "
              f"{len(r['weak'])}/{r['tried']} injected errors unnoticed")
    print(f"written: {Path(a.output).with_suffix('.md')} and .html")


def cmd_router(a, ws):
    from . import router as rt
    from .ir import parse
    proc = ws.proc(a.proc)
    train = ws.training(a.proc)
    test = ws.store(a.proc, "holdout").load()
    handler = parse(Path(a.handler).read_text()) if a.handler else None
    sql = Path(a.sql).read_text() if a.sql else None
    if not (handler or sql):
        raise SystemExit("pass --sql (third-party PL/pgSQL) or --handler (IR)")
    regions, _ = rt.region_readiness(proc, train + test, handler=handler, sql=sql)
    router, ev = rt.build(proc, train, test, regions, max_depth=a.depth, min_support=a.min_support)
    router.save(ws.dir(a.proc) / "router", ev)
    print(f"regions ready: {sum(regions.values())}/{len(regions)}")
    for r in router.rules():
        print("  NEW if", r)
    for k, v in ev.items():
        print(f"  {k}: {v}")
    print(f"files: {ws.dir(a.proc) / 'router'}/{{ROUTER.md,router.json,router.sql}}")


def cmd_assess(a, ws):
    from .assess import assess
    rows = assess(ws.root, a.procs, n=a.n, seed=a.seed)
    print(f"{len(rows)} routines; ~{sum(r.effort_hours for r in rows):.0f} h estimated; "
          f"report: {ws.root / 'ASSESSMENT.md'}")


def cmd_report(a, ws):
    rows = []
    for d in sorted(Path(ws.root).iterdir()):
        f = d / "certificate.json"
        if f.exists():
            rows.append(json.loads(f.read_text()))
    print("| procedure | verdict | training | holdout IR | holdout PL/pgSQL | size |")
    print("| --- | --- | --- | --- | --- | --- |")
    for r in rows:
        print(f"| {r['proc']} | {r['verdict']} | {r['training_passed']}/{r['training_total']} | "
              f"{r['holdout_ir_passed']}/{r['holdout_total']} | {r['holdout_pg_passed']}/{r['holdout_total']} | "
              f"{r['handler_size']} |")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="dbreaker", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workdir", default=settings.workdir)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("capture")
    s.add_argument("--suite", choices=sorted(SUITES), default="v1")
    s.add_argument("--procs", nargs="+")
    s.add_argument("--calls", help="replay a real call log (JSON Lines) instead of a lab workload")
    s.add_argument("--independent", action="store_true",
                   help="with --calls: restore the baseline before every call (default: state evolves)")
    s = sub.add_parser("harvest-calls", help="extract real calls from 10046 traces of the application")
    s.add_argument("traces", nargs="+")
    s.add_argument("--procs", nargs="+", required=True)
    s.add_argument("-o", "--output", default="calls.jsonl")
    s = sub.add_parser("dossier")
    s.add_argument("proc")
    s.add_argument("--per-path", type=int, default=3)
    s.add_argument("--limit", type=int, default=30)
    s.add_argument("--print", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("proc")
    s.add_argument("--path")
    s.add_argument("--id")
    s.add_argument("--origin")
    s.add_argument("-n", type=int, default=5)
    s.add_argument("--skip", type=int, default=0)
    s.add_argument("--events", type=int, default=14)
    s = sub.add_parser("probe")
    s.add_argument("proc")
    s.add_argument("--set", action="append", help="param=value (null for NULL)")
    s.add_argument("--clock", help="SYSDATE as ISO, e.g. 2026-01-31T23:30:00")
    s.add_argument("--patch", help='JSON: [{"table":"t","key":{"id":1},"set":{"col":v}}]')
    s.add_argument("--note")
    s.add_argument("--then", action="append",
                   help="another call in the same session: 'param=value,param=value' (changes "
                        "only the given parameters); repeatable")
    s.add_argument("--events", type=int, default=14)
    s = sub.add_parser("check")
    s.add_argument("proc")
    s.add_argument("handler")
    s.add_argument("--cex", type=int, default=4)
    s.add_argument("--save", action="store_true")
    s = sub.add_parser("infer")
    s.add_argument("proc")
    s.add_argument("--model", default=settings.model)
    s.add_argument("--iters", type=int, default=8)
    s = sub.add_parser("certify")
    s.add_argument("proc")
    s.add_argument("handler", nargs="?")
    s.add_argument("-n", type=int, default=150)
    s.add_argument("--seed", type=int)
    s = sub.add_parser("shadow", help="certify third-party PL/pgSQL against observed behavior")
    s.add_argument("proc")
    s.add_argument("sql")
    s.add_argument("--schema", default="mig")
    s = sub.add_parser("live", help="live shadow: legacy serves, migrated code is compared per call")
    s.add_argument("--suite", choices=sorted(SUITES), default="v1")
    s.add_argument("--code", action="append", help="proc=file.sql (default: <workdir>/<proc>/<proc>.sql)")
    s.add_argument("--start", default="2026-04-01")
    s.add_argument("--end", default="2026-04-10")
    s.add_argument("--seed", type=int, default=99)
    s = sub.add_parser("router", help="cutover router: route calls to the new code only where certified")
    s.add_argument("proc")
    s.add_argument("--sql", help="migrated PL/pgSQL (e.g. third-party) to assess per region")
    s.add_argument("--handler", help="IR handler to assess per region")
    s.add_argument("--depth", type=int, default=5)
    s.add_argument("--min-support", type=int, default=10)
    s = sub.add_parser("assess", help="Phase 2: forensic assessment from a restored dump (no traffic)")
    s.add_argument("--procs", nargs="+")
    s.add_argument("-n", type=int, default=60, help="synthetic probes per routine")
    s.add_argument("--seed", type=int, default=1)
    s = sub.add_parser("document", help="formal business logic specification in plain English")
    s.add_argument("routines", nargs="*", help="<workdir>/<routine>[=handler.py] (default: every handler in --workdir)")
    s.add_argument("-o", "--output", default="docs/BUSINESS_LOGIC")
    s.add_argument("--title", default="Business Logic Specification")
    s.add_argument("--glossary", help="JSON with titles, purposes and friendly names (see lab/glossary.json)")
    sub.add_parser("report")
    a = ap.parse_args(argv)
    ws = Workspace(a.workdir)
    fn = globals()[f"cmd_{a.cmd.replace('-', '_')}"]
    return fn(a, ws) or 0


if __name__ == "__main__":
    sys.exit(main())
