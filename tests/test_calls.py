"""Real call logs: harvesting calls from application traces and loading call logs."""
import json
from pathlib import Path

import pytest

from dbreaker.calls import harvest_calls, load_calls
from dbreaker.model import Argument, ProcInfo, Signature

FIX = Path(__file__).parent / "fixtures"
PAGO = ProcInfo(Signature("pr_aplicar_pago", "PROCEDURE", [
    Argument("p_cuenta_id", "IN", "NUMBER"), Argument("p_monto", "IN", "NUMBER"),
    Argument("p_saldo_final", "OUT", "NUMBER")]), {}, [], True)


def test_harvest_positional_and_named_calls_from_app_trace():
    calls = harvest_calls([(FIX / "app_session.trc").read_text()], {"pr_aplicar_pago": PAGO})
    assert len(calls) == 60
    assert all(set(c["inputs"]) == {"p_cuenta_id", "p_monto"} for c in calls)  # OUT args dropped
    assert all(c["clock"] and c["proc"] == "pr_aplicar_pago" for c in calls)
    # named-notation calls (every third one in the simulated app) are mapped by name
    assert {c["inputs"]["p_monto"] for c in calls[::3]} <= {"0", "500", "1000", "25000"}


def test_load_calls_validates_lines(tmp_path):
    p = tmp_path / "calls.jsonl"
    p.write_text(json.dumps({"proc": "x", "inputs": {}}) + "\n# comment\n\n")
    assert load_calls(p) == [{"proc": "x", "inputs": {}}]
    p.write_text('{"inputs": {}}\n')
    with pytest.raises(ValueError):
        load_calls(p)
