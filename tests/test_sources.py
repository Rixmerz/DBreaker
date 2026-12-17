"""PostgreSQL and SQL Server as source (legacy) engines: capture through the same interface."""
from datetime import datetime
from decimal import Decimal as D

import pytest


def _pg_legacy():
    try:
        from dbreaker.sources.postgres_source import PostgresSourceClone
        return PostgresSourceClone()
    except Exception:  # noqa: BLE001
        return None


def _mssql_legacy():
    try:
        from dbreaker.sources.sqlserver_source import SqlServerSourceClone
        return SqlServerSourceClone()
    except Exception:  # noqa: BLE001
        return None


def test_parse_auto_explain_notices():
    from dbreaker.sources.postgres_source import parse_notices
    notes = ["duration: 0.01 ms  plan:\nQuery Text: SELECT * FROM ventas.productos WHERE id = p_producto\n"
             "Index Scan using productos_pkey on productos (actual rows=1 loops=1)\n  Index Cond: (id = 5)",
             "duration: 1 ms  plan:\nQuery Text: SELECT * FROM ventas.f(1)\nResult (actual rows=1 loops=1)"]
    ev = parse_notices(notes, "SELECT * FROM ventas.f(1)")
    assert len(ev) == 1 and ev[0].op == "SELECT" and ev[0].binds == [D(5)] and ev[0].rows == 1


def test_error_code_mappings():
    from dbreaker.sources.postgres_source import pg_error_code
    from dbreaker.sources.sqlserver_source import mssql_error_code
    assert pg_error_code("VT003") == -20003 and pg_error_code("23502") == -1400
    assert mssql_error_code(50005) == -20005 and mssql_error_code(2627) == -1


def test_postgres_source_capture():
    c = _pg_legacy()
    if c is None:
        pytest.skip("legacy PostgreSQL lab not installed")
    try:
        if not c.has_baseline():
            c.save_baseline()
        p = c.proc("fn_registrar_venta")
        assert [a.data_type for a in p.signature.inputs] == ["INTEGER"] * 3
        o = c.call(p, {"p_cliente": D(3), "p_producto": D(5), "p_cantidad": D(2)}, datetime(2026, 5, 1),
                   {"seq_ventas": 77}, "test", restore=True)
        assert o.error is None and o.diff["ventas"]["ins"][0]["id"] == 77
        assert any(e.op == "UPDATE" for e in o.trace)
        bad = c.call(p, {"p_cliente": D(3), "p_producto": D(5), "p_cantidad": D(0)}, datetime(2026, 5, 1),
                     {"seq_ventas": 77}, "test", restore=True)
        assert bad.error["code"] == -20001 and bad.diff == {}
    finally:
        c.restore_baseline()
        c.close()


def test_sqlserver_source_capture():
    c = _mssql_legacy()
    if c is None:
        pytest.skip("SQL Server lab not available")
    try:
        if not c.has_baseline():
            c.save_baseline()
        p = c.proc("usp_trasladar_stock")
        o = c.call(p, {"origen": D(1), "destino": D(3), "producto": D(2), "cantidad": D("5.9")},
                   datetime(2026, 5, 1), {"seq_traslados": 9}, "test", restore=True)
        assert o.inputs["cantidad"] == 5  # SQL Server truncates at the integer boundary
        assert o.error is None and o.diff["traslados"]["ins"][0]["id"] == 9
        assert [e.op for e in o.trace][:1] == ["SELECT"]
    finally:
        c.restore_baseline()
        c.close()


def test_postgres_source_clock_is_controlled_with_libfaketime():
    """The legacy cluster runs with libfaketime: now() follows the clock set per call."""
    c = _pg_legacy()
    if c is None or not c.clock_controlled:
        pytest.skip("legacy PostgreSQL cluster with libfaketime not available")
    try:
        p = c.proc("fn_precio_vigente")
        weekday = c.call(p, {"p_producto": D(5)}, datetime(2027, 3, 15, 9, 30), {}, "test", restore=True)
        saturday = c.call(p, {"p_producto": D(5)}, datetime(2027, 3, 13, 12, 0), {}, "test", restore=True)
        night = c.call(p, {"p_producto": D(5)}, datetime(2027, 3, 15, 22, 5), {}, "test", restore=True)
        assert saturday.outputs["p_precio"] > weekday.outputs["p_precio"]
        assert night.error["code"] == -20010
        c.cur.execute("SELECT now() > '2026-01-01'")  # released to real time after the call
        assert c.cur.fetchone()[0]
    finally:
        c.close()
