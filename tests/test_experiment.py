"""Regresión del experimento ciego: los handlers del agente siguen explicando
su corpus (tráfico + sondas propias) y el holdout de certificación, sin base de datos."""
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
