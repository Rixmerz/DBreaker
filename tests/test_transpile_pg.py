"""The generated PL/pgSQL behaves the same as the IR (requires PostgreSQL)."""
from datetime import datetime
from decimal import Decimal as D

import pytest

from conftest import make_obs, pg_available
from dbreaker.generate.plpgsql import TranspileError, transpile
from dbreaker.infer.verifier import compare, run
from dbreaker.ir import parse
from test_ir import TOY

pytestmark = pytest.mark.skipif(not pg_available(), reason="PostgreSQL not available")

BRANCHY = '''
def handler(db, p_grupo, p_factor):
    caro = db.select_one("items", where={"grupo": p_grupo, "precio__gt": 50})
    msg = "sin caro"
    if caro is not None:
        msg = f"caro {caro.id} vence {to_char(days_between(caro.vence, db.sysdate()))}"
    elif p_grupo in ("A", "C"):
        msg = "grupo " + p_grupo
    s = nvl(db.sum("items", "precio", where={"grupo": p_grupo}), 0)
    if last_day(db.sysdate()) == trunc_date(db.sysdate()) and s > 1:
        db.delete("items", where={"grupo": p_grupo, "precio__lt": 1})
    return {"p_total": rnd(s / 3, 4), "p_msg": msg}
'''


@pytest.fixture(scope="module")
def pg():
    from dbreaker.postgres.target import PostgresTarget
    t = PostgresTarget(schema="test_mig")
    yield t
    t.close()


@pytest.mark.parametrize("src", [TOY, BRANCHY])
def test_pg_matches_ir(pg, toy_proc, toy_state, src):
    h = parse(src)
    pg.install(toy_proc, transpile(h, toy_proc, schema="test_mig"))
    cases = []
    for grupo in ("A", "B", "C", "Z", None):
        for factor in (D("1.005"), D(2), None):
            for clock in (datetime(2026, 1, 31, 10), datetime(2026, 2, 10, 23, 59, 59)):
                cases.append(make_obs(toy_proc, toy_state, {"p_grupo": grupo, "p_factor": factor}, clock))
    for o in cases:
        exp = run(h, toy_proc, o)
        if exp.crash:
            continue
        o.outputs, o.error, o.diff = exp.outputs, exp.error, exp.diff
        assert compare(o, pg.run(toy_proc, o)) == [], o.inputs


def test_rejects_untranslatable(toy_proc):
    with pytest.raises(TranspileError):
        transpile(parse("def handler(db, p_grupo, p_factor):\n    x = None\n"), toy_proc)
    with pytest.raises(TranspileError):
        transpile(parse("def handler(db, p_grupo, p_factor):\n    return {'nope': 1}\n"), toy_proc)


def test_pg_session_state_matches_ir(pg, toy_proc, toy_state):
    """Package state in PostgreSQL survives errors and carries across calls (dblink store)."""
    from dbreaker.infer.verifier import replay
    import dataclasses
    from dbreaker.model import ProcInfo, Signature
    pkg = ProcInfo(dataclasses.replace(toy_proc.signature, name="pkg_toy.p"), toy_proc.tables,
                   toy_proc.sequences, True)
    src = ("def handler(db, p_grupo, p_factor):\n"
           "    n = db.session_get('n', 0) + 1\n"
           "    db.session_set('n', n)\n"
           "    if p_factor is None:\n"
           "        fail(-20001, 'factor nulo')\n"
           "    return {'p_total': n * 10, 'p_msg': 'ok'}\n")
    h = parse(src)
    pg.install(pkg, transpile(h, pkg, schema="test_mig"))
    obs = [make_obs(pkg, toy_state, {"p_factor": f}) for f in (D(1), None, D(2), D(3))]
    for i, o in enumerate(obs):
        o.session, o.step = "s1", i
    for o, exp in replay(h, pkg, obs):
        o.outputs, o.error, o.diff = exp.outputs, exp.error, exp.diff
        assert compare(o, pg.run(pkg, o)) == [], (o.step, o.inputs)
