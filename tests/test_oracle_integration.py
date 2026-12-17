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
    p = clone.proc("pr_aplicar_pago")
    assert p.wrapped
    assert [a.mode for a in p.signature.args] == ["IN", "IN", "OUT"]
    assert set(p.tables) == {"cuentas", "movimientos"} and p.sequences == ["seq_movimientos"]


def test_call_is_deterministic_and_traced(clone):
    p = clone.proc("pr_aplicar_pago")
    args = {"p_cuenta_id": D(101), "p_monto": D(1000)}
    a = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movimientos": 777}, "test", restore=True)
    b = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movimientos": 777}, "test", restore=True)
    assert a.outputs == b.outputs and a.path == b.path
    assert a.diff["movimientos"]["ins"][0]["id"] == 777
    assert a.diff["movimientos"]["ins"][0]["fecha"] == datetime(2026, 2, 27, 10)
    assert [e.op for e in a.trace] == ["SELECT", "UPDATE", "INSERT"]


def test_errors_roll_back_and_are_captured(clone):
    p = clone.proc("pr_aplicar_pago")
    o = clone.call(p, {"p_cuenta_id": D(999999), "p_monto": D(5)}, datetime(2026, 2, 1), {}, "test",
                   restore=True)
    assert o.error["code"] <= -20000 and o.diff == {}


def test_patch_and_restore(clone):
    p = clone.proc("fn_categoria_riesgo")
    o = clone.call(p, {"p_cliente_id": D(1)}, datetime(2026, 2, 1), {}, "test", restore=True,
                   patch=[{"table": "clientes", "key": {"id": D(1)}, "set": {"segmento": "PYME"}}])
    row = next(r for r in o.pre_state["clientes"] if r["id"] == 1)
    assert row["segmento"] == "PYME"
    clone.restore_baseline()
    base = next(r for r in clone.snapshot(["clientes"])["clientes"] if r["id"] == 1)
    assert base["segmento"] == "PERSONA"


def test_packaged_routine_catalog_and_session_state(clone):
    p = clone.proc("pkg_caja.retirar")
    assert p.wrapped and p.signature.kind == "PROCEDURE"
    assert set(p.tables) == {"cuentas", "retiros"}
    steps = [({"p_cuenta_id": D(102), "p_monto": D(1000)}, datetime(2026, 2, 2, 10, k)) for k in range(3)]
    obs = clone.call_session(p, steps, {"seq_retiros": 100}, "test", restore=True,
                             patch=[{"table": "cuentas", "key": {"id": D(102)}, "set": {"saldo_favor": D(100000)}}])
    assert [o.step for o in obs] == [0, 1, 2] and len({o.session for o in obs}) == 1
    # the third call in the session carries a fee (package state), the first does not
    fees = [o.diff["retiros"]["ins"][0]["cargo"] for o in obs]
    assert fees[0] == 0 and fees[2] > 0


def test_forensic_assessment(tmp_path, clone):
    from dbreaker.assess import assess
    rows = assess(tmp_path, ["pr_aplicar_pago", "pkg_caja.retirar"], n=15, log=lambda *_: None)
    by = {r.name: r for r in rows}
    assert by["pr_aplicar_pago"].wrapped and by["pr_aplicar_pago"].paths >= 2
    assert by["pkg_caja.retirar"].packaged and by["pkg_caja.retirar"].tier in ("amber", "red")
    assert (tmp_path / "ASSESSMENT.md").exists()


def test_row_level_capture_matches_full_snapshots(clone, monkeypatch):
    """Flashback-based row capture yields the same diff as full snapshots, with less state."""
    p = clone.proc("pr_aplicar_pago")
    args = {"p_cuenta_id": D(101), "p_monto": D(1000)}
    clone.capture_mode = "tables"
    full = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movimientos": 555}, "test", restore=True)
    clone.capture_mode = "rows"
    rows = clone.call(p, args, datetime(2026, 2, 27, 10), {"seq_movimientos": 555}, "test", restore=True)
    clone.capture_mode = "auto"
    from dbreaker.model import canon_diff
    assert canon_diff(full.diff) == canon_diff(rows.diff)
    assert full.outputs == rows.outputs
    assert len(rows.pre_state["cuentas"]) == 1 < len(full.pre_state["cuentas"])


def test_live_shadow_compares_each_call(clone, tmp_path):
    import sys
    from datetime import date
    from pathlib import Path
    from dbreaker.live import LiveShadow
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "lab"))
    import workload
    code = {"fn_categoria_riesgo": (root / "runs" / "fn_categoria_riesgo" / "fn_categoria_riesgo.sql").read_text()}
    live = LiveShadow(clone, code, tmp_path)
    workload.run_traffic(live, ["fn_categoria_riesgo"], start=date(2026, 4, 1), end=date(2026, 4, 3),
                         progress=lambda *_: None)
    stats = live.stats["fn_categoria_riesgo"]
    assert sum(r.calls for r in stats.values()) > 0
    assert all(r.matched == r.calls for r in stats.values())
    assert "Live shadow report" in live.report()
