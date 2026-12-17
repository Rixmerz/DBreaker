"""Integración con el laboratorio Oracle (se salta si no está levantado)."""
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


pytestmark = pytest.mark.skipif(not oracle_available(), reason="laboratorio Oracle no disponible")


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
