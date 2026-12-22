"""Real call logs: harvesting calls from application traces and loading call logs."""
import json
from pathlib import Path

import pytest

from dbreaker.calls import harvest_calls, load_calls
from dbreaker.model import Argument, ProcInfo, Signature

FIX = Path(__file__).parent / "fixtures"
PAYMENT = ProcInfo(Signature("pr_apply_payment", "PROCEDURE", [
    Argument("p_account_id", "IN", "NUMBER"), Argument("p_amount", "IN", "NUMBER"),
    Argument("p_final_balance", "OUT", "NUMBER")]), {}, [], True)


def test_harvest_positional_and_named_calls_from_app_trace():
    calls = harvest_calls([(FIX / "app_session.trc").read_text()], {"pr_apply_payment": PAYMENT})
    assert len(calls) == 60
    assert all(set(c["inputs"]) == {"p_account_id", "p_amount"} for c in calls)  # OUT args dropped
    assert all(c["clock"] and c["proc"] == "pr_apply_payment" for c in calls)
    # named-notation calls (every third one in the simulated app) are mapped by name
    assert {c["inputs"]["p_amount"] for c in calls[::3]} <= {"0", "500", "1000", "25000"}


def test_executions_of_cursors_opened_before_tracing_are_reported_not_dropped_silently():
    text = (FIX / "app_session.trc").read_text()
    first = text.index("PARSING IN CURSOR")
    cut = text[:first] + text[text.index("END OF STMT", first):]  # the first cursor's text never made it to the trace
    lost: list[str] = []
    calls = harvest_calls([cut], {"pr_apply_payment": PAYMENT}, lost)
    assert lost and len(calls) + len(lost) == 60
    complete: list[str] = []
    harvest_calls([text], {"pr_apply_payment": PAYMENT}, complete)
    assert complete == []


def test_load_calls_validates_lines(tmp_path):
    p = tmp_path / "calls.jsonl"
    p.write_text(json.dumps({"proc": "x", "inputs": {}}) + "\n# comment\n\n")
    assert load_calls(p) == [{"proc": "x", "inputs": {}}]
    p.write_text('{"inputs": {}}\n')
    with pytest.raises(ValueError):
        load_calls(p)
