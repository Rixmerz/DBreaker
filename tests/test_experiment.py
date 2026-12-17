"""Blind-experiment regression: the agent's handlers still explain their
corpus (traffic + their own probes) and the certification holdout, without a database."""
from pathlib import Path

import pytest

from dbreaker.infer.verifier import verify
from dbreaker.ir import parse
from dbreaker.workspace import Workspace

RUNS = Path(__file__).resolve().parents[1] / "runs"
PROCS = ["pr_aplicar_pago", "pr_calcular_interes", "pr_evaluar_mora", "fn_categoria_riesgo"]


@pytest.mark.parametrize("proc", PROCS)
def test_agent_handler_explains_training_and_holdout(proc):
    ws = Workspace(RUNS)
    h = parse(ws.handler_path(proc).read_text())
    info = ws.proc(proc)
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, info, ws.store(proc, kind).load())
        assert rep.ok, (kind, [m.explain() for m in rep.mismatches[:2]])


EFFORT = [(lv, p) for lv in ("low", "medium", "high") for p in ("pr_transferir", "pr_reversar_transferencia")]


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
    proc = "pkg_caja.retirar"
    h = parse(ws.handler_path(proc).read_text())
    for kind in ("traffic", "probes", "holdout"):
        rep = verify(h, ws.proc(proc), ws.store(proc, kind).load())
        assert rep.ok, (level, kind, [m.explain() for m in rep.mismatches[:2]])
