"""Integration with the Oracle lab (skipped if it is not running)."""
from datetime import datetime
from decimal import Decimal as D

import pytest


def oracle_available() -> bool:
    try:
        from dbreaker.oracle.conn import connect
        connect().close()
        return True
    except Exception:  # noqa: BLE001
        return False


pytestmark = pytest.mark.skipif(not oracle_available(), reason="Oracle lab not available")


@pytest.fixture(scope="module")
def clone():
    from dbreaker.oracle.clone import OracleClone
    c = OracleClone()
    if not c.has_baseline():
        c.save_baseline()
    yield c
    c.restore_baseline()
    c.close()


def test_procs_are_wrapped_and_catalog_is_visible(clone):
    p = clone.proc("pr_apply_payment")
    assert p.wrapped
    assert [a.mode for a in p.signature.args] == ["IN", "IN", "OUT"]
    assert set(p.tables) == {"accounts", "movements"} and p.sequences == ["seq_movements"]


def test_call_is_deterministic_and_traced(clone):
    p = clone.proc("pr_apply_payment")
    args = {"p_account_id": D(101), "p_amount": D(1000)}
    a = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movements": 777}, "test", restore=True)
    b = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movements": 777}, "test", restore=True)
    assert a.outputs == b.outputs and a.path == b.path
    assert a.diff["movements"]["ins"][0]["id"] == 777
    assert a.diff["movements"]["ins"][0]["event_date"] == datetime(2026, 2, 27, 10)
    assert [e.op for e in a.trace] == ["SELECT", "UPDATE", "INSERT"]


def test_errors_roll_back_and_are_captured(clone):
    p = clone.proc("pr_apply_payment")
    o = clone.call(p, {"p_account_id": D(999999), "p_amount": D(5)}, datetime(2026, 2, 1), {}, "test",
                   restore=True)
    assert o.error["code"] <= -20000 and o.diff == {}


def test_patch_and_restore(clone):
    p = clone.proc("fn_risk_category")
    o = clone.call(p, {"p_customer_id": D(1)}, datetime(2026, 2, 1), {}, "test", restore=True,
                   patch=[{"table": "customers", "key": {"id": D(1)}, "set": {"segment": "SMB"}}])
    row = next(r for r in o.pre_state["customers"] if r["id"] == 1)
    assert row["segment"] == "SMB"
    clone.restore_baseline()
    base = next(r for r in clone.snapshot(["customers"])["customers"] if r["id"] == 1)
    assert base["segment"] == "RETAIL"


def test_packaged_routine_catalog_and_session_state(clone):
    p = clone.proc("pkg_teller.withdraw")
    assert p.wrapped and p.signature.kind == "PROCEDURE"
    assert set(p.tables) == {"accounts", "withdrawals"}
    steps = [({"p_account_id": D(102), "p_amount": D(1000)}, datetime(2026, 2, 2, 10, k)) for k in range(3)]
    obs = clone.call_session(p, steps, {"seq_withdrawals": 100}, "test", restore=True,
                             patch=[{"table": "accounts", "key": {"id": D(102)}, "set": {"credit_balance": D(100000)}}])
    assert [o.step for o in obs] == [0, 1, 2] and len({o.session for o in obs}) == 1
    # the third call in the session carries a fee (package state), the first does not
    fees = [o.diff["withdrawals"]["ins"][0]["charge"] for o in obs]
    assert fees[0] == 0 and fees[2] > 0


def test_forensic_assessment(tmp_path, clone):
    from dbreaker.assess import assess
    rows = assess(tmp_path, ["pr_apply_payment", "pkg_teller.withdraw"], n=15, log=lambda *_: None)
    by = {r.name: r for r in rows}
    assert by["pr_apply_payment"].wrapped and by["pr_apply_payment"].paths >= 2
    assert by["pkg_teller.withdraw"].packaged and by["pkg_teller.withdraw"].tier in ("amber", "red")
    assert (tmp_path / "ASSESSMENT.md").exists()


def test_row_level_capture_matches_full_snapshots(clone, monkeypatch):
    """Flashback-based row capture yields the same diff as full snapshots, with less state."""
    p = clone.proc("pr_apply_payment")
    args = {"p_account_id": D(101), "p_amount": D(1000)}
    clone.capture_mode = "tables"
    full = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movements": 555}, "test", restore=True)
    clone.capture_mode = "rows"
    rows = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movements": 555}, "test", restore=True)
    clone.capture_mode = "auto"
    from dbreaker.model import canon_diff
    assert canon_diff(full.diff) == canon_diff(rows.diff)
    assert full.outputs == rows.outputs
    assert len(rows.pre_state["accounts"]) == 1 < len(full.pre_state["accounts"])


def test_live_shadow_compares_each_call(clone, tmp_path):
    import sys
    from datetime import date
    from pathlib import Path
    from dbreaker.live import LiveShadow
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "lab"))
    import workload
    code = {"fn_risk_category": (root / "runs" / "fn_risk_category" / "fn_risk_category.sql").read_text()}
    live = LiveShadow(clone, code, tmp_path)
    workload.run_traffic(live, ["fn_risk_category"], start=date(2026, 4, 1), end=date(2026, 4, 3),
                         progress=lambda *_: None)
    stats = live.stats["fn_risk_category"]
    assert sum(r.calls for r in stats.values()) > 0
    assert all(r.matched == r.calls for r in stats.values())
    assert "Live shadow report" in live.report()
