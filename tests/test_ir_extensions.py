"""IR extensions for real systems: joins, GROUP BY, scalar aggregates and Oracle-style
text/date/number functions. The IR result must match the generated PL/pgSQL exactly."""
from datetime import datetime
from decimal import Decimal as D

import pytest

from conftest import pg_available
from dbreaker.generate.plpgsql import transpile
from dbreaker.infer.verifier import compare, run
from dbreaker.ir import parse
from dbreaker.ir.helpers import decode, instr, lpad, months_between, mod, to_char_date, to_date
from dbreaker.model import Argument, Column, Observation, ProcInfo, Signature, Table

CU = Table("cuentas", [Column("id", "NUMBER", 10, 0, nullable=False), Column("cliente_id", "NUMBER", 10, 0),
                       Column("saldo", "NUMBER", 14, 2), Column("tipo", "VARCHAR2", length=10)], ["id"])
CL = Table("clientes", [Column("id", "NUMBER", 10, 0, nullable=False), Column("nombre", "VARCHAR2", length=40),
                        Column("segmento", "VARCHAR2", length=10)], ["id"])
RS = Table("resumen", [Column("id", "NUMBER", 10, 0, nullable=False), Column("texto", "VARCHAR2", length=400)], ["id"])
PROC = ProcInfo(Signature("p_demo", "PROCEDURE", [Argument("p_seg", "IN", "VARCHAR2"),
                                                   Argument("p_out", "OUT", "VARCHAR2")]),
                {"cuentas": CU, "clientes": CL, "resumen": RS}, [], True)
STATE = {
    "clientes": [{"id": D(1), "nombre": "ana rojas", "segmento": "PYME"},
                 {"id": D(2), "nombre": "bo", "segmento": "PERSONA"},
                 {"id": D(3), "nombre": "cy", "segmento": "PYME"}],
    "cuentas": [{"id": D(10), "cliente_id": D(1), "saldo": D(100), "tipo": "A"},
                {"id": D(11), "cliente_id": D(1), "saldo": D("50.5"), "tipo": "B"},
                {"id": D(12), "cliente_id": D(2), "saldo": D(7), "tipo": "A"}],
    "resumen": [],
}
SRC = '''
def handler(db, p_seg):
    msg = ""
    for r in db.select_all("clientes k", left_join=[("cuentas c", {"c.cliente_id": "k.id"})],
                           where={"k.segmento": p_seg}, order_by=["k.id", "-c.saldo"]):
        msg = msg + upper(r.k.nombre) + ":" + to_char(nvl(r.c.saldo, 0)) + ";"
    for g in db.aggregate("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})], group_by=["k.segmento"],
                          aggs={"total": ("sum", "c.saldo"), "n": ("count", "*"), "top": ("max", "c.saldo"),
                                "prom": ("avg", "c.saldo")},
                          having={"n__ge": 1}, order_by=["-segmento"]):
        msg = msg + g.segmento + "=" + to_char(g.total) + "/" + to_char(g.n) + "/" + to_char(g.top)
        msg = msg + "/" + to_char(rnd(g.prom, 3)) + ";"
    best = db.select_one("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})], where={"c.id": 10})
    if best is not None:
        msg = msg + lower(best.k.segmento) + trim("  x ") + rpad("ab", 4, ".") + replace("banana", "an", "AN")
    msg = msg + lpad(to_char(db.max("cuentas", "saldo")), 6, "*") + to_char_date(db.sysdate(), "DD-MON-YYYY HH24:MI DY")
    msg = msg + "|" + decode(p_seg, "PYME", "p", None, "nul", "x") + to_char(instr("banana", "an", 1, 2))
    msg = msg + "|" + to_char(months_between(db.sysdate(), to_date("2025-12-15 10:00", "YYYY-MM-DD HH24:MI")))
    msg = msg + "|" + to_char(mod(-7, 3)) + to_char(ceil(2.1)) + to_char(floor(-2.1)) + to_char(nvl2(p_seg, 1, 2))
    msg = msg + to_char(db.avg("cuentas", "saldo"))
    db.insert("resumen", {"id": db.count("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})],
                                         where={"k.segmento": "PYME"}), "texto": msg})
    return {"p_out": msg}
'''
CASES = [("PYME", datetime(2026, 3, 31, 14, 5)), ("PERSONA", datetime(2026, 2, 28, 9, 0)),
         (None, datetime(2026, 1, 15, 23, 59, 59))]


def _obs(seg, clock):
    return Observation("t", "p_demo", "traffic", clock, {}, {"p_seg": seg}, None, None, STATE, {}, [])


def test_oracle_semantics_of_helpers():
    assert decode(None, "a", 1, None, 2, 3) == 2 and decode("z", "a", 1, 9) == 9
    assert instr("banana", "an", 1, 2) == 4 and instr("banana", "x") == 0
    assert lpad("7", 3, "0") == "007" and lpad("abc", 2) == "ab" and lpad("a", 0) is None
    assert mod(-7, 3) == -1 and mod(5, 0) == 5
    assert months_between(datetime(2026, 3, 31), datetime(2025, 12, 31)) == 3
    assert to_char_date(datetime(2026, 3, 1, 7, 5), "YYYY-MM-DD HH24:MI MON DY") == "2026-03-01 07:05 MAR SUN"
    assert to_date("01-MAR-2026", "DD-MON-YYYY") == datetime(2026, 3, 1)


def test_joins_and_aggregates_in_ir():
    got = run(parse(SRC), PROC, _obs("PYME", datetime(2026, 3, 31, 14, 5)))
    out = got.outputs["p_out"]
    assert out.startswith("ANA ROJAS:100;ANA ROJAS:50.5;CY:0;")       # left join keeps clients w/o accounts
    assert "PYME=150.5/2/100/75.25;PERSONA=7/1/7/7;" in out              # GROUP BY + ORDER BY desc
    assert got.diff["resumen"]["ins"][0]["id"] == 2                       # count over a join


@pytest.mark.skipif(not pg_available(), reason="PostgreSQL not available")
def test_generated_plpgsql_matches_ir():
    from dbreaker.postgres.target import PostgresTarget
    h = parse(SRC)
    pg = PostgresTarget(schema="test_mig")
    try:
        pg.install(PROC, transpile(h, PROC, schema="test_mig"))
        for seg, clock in CASES:
            o = _obs(seg, clock)
            exp = run(h, PROC, o)
            o.outputs, o.error, o.diff = exp.outputs, exp.error, exp.diff
            assert compare(o, pg.run(PROC, o)) == [], (seg, exp.outputs)
    finally:
        pg.close()


def test_aggregate_order_by_accepts_qualified_group_columns_and_rejects_unknown():
    src = ('def handler(db, p_seg):\n'
           '    out = ""\n'
           '    for g in db.aggregate("cuentas c", group_by=["c.tipo"], aggs={"n": ("count", "*")},\n'
           '                          order_by=["-c.tipo"]):\n'
           '        out = out + g.tipo\n'
           '    return {"p_out": out}\n')
    assert run(parse(src), PROC, _obs("PYME", datetime(2026, 1, 5))).outputs["p_out"] == "BA"
    bad = src.replace('order_by=["-c.tipo"]', 'order_by=["c.saldo"]')
    assert "not a group_by column" in run(parse(bad), PROC, _obs("PYME", datetime(2026, 1, 5))).crash


@pytest.mark.skipif(not pg_available(), reason="PostgreSQL not available")
def test_aggregate_one_ir_and_plpgsql():
    from dbreaker.postgres.target import PostgresTarget
    src = ('def handler(db, p_seg):\n'
           '    t = db.aggregate_one("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})],\n'
           '                         aggs={"n": ("count", "*"), "s": ("sum", "c.saldo"), "m": ("max", "c.tipo")},\n'
           '                         where={"k.segmento": p_seg})\n'
           '    return {"p_out": to_char(t.n) + "/" + to_char(nvl(t.s, 0)) + "/" + nvl(t.m, "-")}\n')
    h = parse(src)
    pg = PostgresTarget(schema="test_mig")
    try:
        pg.install(PROC, transpile(h, PROC, schema="test_mig"))
        for seg in ("PYME", "NADA"):
            o = _obs(seg, datetime(2026, 1, 5))
            exp = run(h, PROC, o)
            o.outputs, o.error, o.diff = exp.outputs, exp.error, exp.diff
            assert compare(o, pg.run(PROC, o)) == [], exp.outputs
        assert run(h, PROC, _obs("NADA", datetime(2026, 1, 5))).outputs["p_out"] == "0/0/-"
    finally:
        pg.close()
