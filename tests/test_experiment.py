"""Blind-experiment regression: the agent's handlers still explain their
corpus (traffic + their own probes) and the certification holdout, without a database."""
from pathlib import Path

import pytest

from dbreaker.infer.verifier import verify
from dbreaker.ir import parse
from dbreaker.workspace import Workspace

RUNS = Path(__file__).resolve().parents[1] / "runs"
PROCS = ["pr_apply_payment", "pr_calculate_interest", "pr_evaluate_delinquency", "fn_risk_category"]


@pytest.mark.parametrize("proc", PROCS)
def test_agent_handler_explains_training_and_holdout(proc):
    ws = Workspace(RUNS)
    h = parse(ws.handler_path(proc).read_text())
    info = ws.proc(proc)
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, info, ws.store(proc, kind).load())
        assert rep.ok, (kind, [m.explain() for m in rep.mismatches[:2]])


EFFORT = [(lv, p) for lv in ("low", "medium", "high") for p in ("pr_transfer", "pr_reverse_transfer")]


@pytest.mark.parametrize("level,proc", EFFORT)
def test_effort_handlers_explain_their_corpus_and_holdout(level, proc):
    ws = Workspace(RUNS.parent / f"runs_eff_{level}")
    h = parse(ws.handler_path(proc).read_text())
    info = ws.proc(proc)
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, info, ws.store(proc, kind).load())
        assert rep.ok, (level, kind, [m.explain() for m in rep.mismatches[:2]])


@pytest.mark.parametrize("level", ["low", "medium", "high"])
def test_v3_package_state_handlers(level):
    ws = Workspace(RUNS.parent / f"runs3_eff_{level}")
    proc = "pkg_teller.withdraw"
    h = parse(ws.handler_path(proc).read_text())
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, ws.proc(proc), ws.store(proc, kind).load())
        assert rep.ok, (level, kind, [m.explain() for m in rep.mismatches[:2]])


OTHER_ENGINES = [("runs_pg_agent", "fn_register_sale"), ("runs_mssql_agent", "usp_transfer_stock"),
                 ("runs_v4_agent", "pr_customer_statement")]


@pytest.mark.parametrize("workdir,proc", OTHER_ENGINES)
def test_other_engine_agent_handlers(workdir, proc):
    ws = Workspace(RUNS.parent / workdir)
    h = parse(ws.handler_path(proc).read_text())
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, ws.proc(proc), ws.store(proc, kind).load())
        assert rep.ok, (workdir, kind, [m.explain() for m in rep.mismatches[:2]])


ALL_AGENT_RUNS = ([("runs", p) for p in PROCS] + OTHER_ENGINES
                  + [(f"runs_eff_{lv}", p) for lv, p in EFFORT]
                  + [(f"runs3_eff_{lv}", "pkg_teller.withdraw") for lv in ("low", "medium", "high")])


@pytest.mark.parametrize("workdir,proc", ALL_AGENT_RUNS)
def test_generated_plpgsql_matches_holdout(workdir, proc):
    """The PL/pgSQL generated from each agent's IR reproduces its certification holdout."""
    from conftest import pg_available
    if not pg_available():
        pytest.skip("PostgreSQL not available")
    from dbreaker.generate.plpgsql import transpile
    from dbreaker.infer.verifier import compare
    from dbreaker.postgres.target import PostgresTarget
    ws = Workspace(RUNS.parent / workdir)
    info = ws.proc(proc)
    pg = PostgresTarget(schema="mig")
    try:
        pg.install(info, transpile(parse(ws.handler_path(proc).read_text()), info))
        bad = [o.summary() for o in ws.store(proc, "holdout").load() if compare(o, pg.run(info, o))]
    finally:
        pg.close()
    assert not bad, bad[:3]
