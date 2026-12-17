from datetime import datetime
from decimal import Decimal as D

import pytest

from dbreaker.infer.verifier import compare, run, verify
from dbreaker.ir import DSLError, parse
from dbreaker.ir.helpers import add_months, last_day, rnd, to_char
from conftest import make_obs

TOY = '''
def handler(db, p_grupo, p_factor):
    if p_factor is None:
        fail(-20001, "factor nulo")
    total = 0
    n = 0
    for it in db.select_all("items", where={"grupo": p_grupo}, order_by=["-precio"]):
        total += it.precio * p_factor
        n += 1
        db.update("items", where={"id": it.id}, values={"precio": db.col("precio") * p_factor})
    if n == 0:
        fail(-20002, f"grupo {p_grupo} vacio")
    db.insert("log", {"id": db.nextval("seq_log"), "item_id": n, "texto": "n=" + to_char(n),
                      "fecha": trunc_date(db.sysdate())})
    return {"p_total": rnd(total, 2), "p_msg": "ok" if total > 5 else "bajo"}
'''


def test_helpers_follow_oracle_semantics():
    assert rnd(D("2.5")) == 3 and rnd(D("-2.5")) == -3 and rnd(D("0.28125"), 4) == D("0.2813")
    assert to_char(D("0.50")) == ".5" and to_char(D("100.00")) == "100" and to_char(D("-0.25")) == "-.25"
    assert last_day(datetime(2028, 2, 3, 7)) == datetime(2028, 2, 29, 7)
    assert add_months(datetime(2026, 1, 31), 1) == datetime(2026, 2, 28)
    assert add_months(datetime(2026, 2, 28), 1) == datetime(2026, 3, 31)  # month end -> month end


def test_dsl_rejects_outside_subset():
    for bad in ["import os\ndef handler(db): pass",
                "def handler(db):\n    while True: pass",
                "def handler(db):\n    open('x')",
                "def handler(db):\n    db.execute('drop table x')",
                "def handler(x): pass",
                "def handler(db):\n    x = [1, 2]"]:
        with pytest.raises(DSLError):
            parse(bad)


def test_literals_are_exact_decimals():
    h = parse("def handler(db):\n    return {'p_total': 0.1 + 0.2}")
    assert run(h, _proc_min(), make_obs(_proc_min(), {}, {})).outputs["p_total"] == D("0.3")


def _proc_min():
    from dbreaker.model import ProcInfo, Signature
    return ProcInfo(Signature("x", "PROCEDURE", []), {}, [], True)


def test_runtime_effects_storage_rounding_and_diff(toy_proc, toy_state):
    h = parse(TOY)
    o = make_obs(toy_proc, toy_state, {"p_grupo": "A", "p_factor": D("1.005")})
    got = run(h, toy_proc, o)
    assert got.error is None
    assert got.outputs == {"p_total": D("10.80"), "p_msg": "ok"}
    upd = dict((k[0], v) for k, v in got.diff["items"]["upd"])
    assert upd[D(1)]["precio"] == D("10.55")  # NUMBER(10,2) rounds on store
    assert got.diff["log"]["ins"][0]["id"] == 100
    assert got.diff["log"]["ins"][0]["fecha"] == datetime(2026, 1, 31)


def test_error_rolls_back_and_compare(toy_proc, toy_state):
    h = parse(TOY)
    o = make_obs(toy_proc, toy_state, {"p_grupo": "Z", "p_factor": D(1)},
                 error={"code": -20002, "message": "grupo Z vacio"})
    got = run(h, toy_proc, o)
    assert got.diff == {} and got.error["code"] == -20002
    assert compare(o, got) == []
    o2 = make_obs(toy_proc, toy_state, {"p_grupo": "Z", "p_factor": D(1)},
                  error={"code": -20002, "message": "other text"})
    assert compare(o2, got)  # the message matters for application errors


def test_constraints(toy_proc, toy_state):
    h = parse("def handler(db, p_grupo, p_factor):\n"
              "    db.insert('items', {'id': 1, 'grupo': 'A', 'precio': 1})\n")
    assert run(h, toy_proc, make_obs(toy_proc, toy_state, {})).error["code"] == -1
    h = parse("def handler(db, p_grupo, p_factor):\n"
              "    db.insert('items', {'id': 9, 'grupo': 'DEMASIADO', 'precio': 1})\n")
    assert run(h, toy_proc, make_obs(toy_proc, toy_state, {})).error["code"] == -12899
    h = parse("def handler(db, p_grupo, p_factor):\n    db.insert('items', {'id': 9, 'grupo': 'A'})\n")
    assert run(h, toy_proc, make_obs(toy_proc, toy_state, {})).error["code"] == -1400


def test_null_semantics_in_where(toy_proc, toy_state):
    h = parse("def handler(db, p_grupo, p_factor):\n"
              "    return {'p_total': db.count('items', where={'vence__lt': db.sysdate()}),\n"
              "            'p_msg': to_char(db.count('items', where={'vence__isnull': True}))}\n")
    got = run(h, toy_proc, make_obs(toy_proc, toy_state, {}, clock=datetime(2026, 2, 15)))
    assert got.outputs == {"p_total": D(1), "p_msg": "1"}


def test_crash_is_a_counterexample(toy_proc, toy_state):
    h = parse("def handler(db, p_grupo, p_factor):\n"
              "    it = db.select_one('items', where={'id': 999})\n"
              "    return {'p_total': it.precio}\n")
    o = make_obs(toy_proc, toy_state, {}, outputs={"p_total": None})
    rep = verify(h, toy_proc, [o])
    assert not rep.ok and "AttributeError" in rep.mismatches[0].reasons[0]


def test_sql_three_valued_logic(toy_proc, toy_state):
    src = ("def handler(db, p_grupo, p_factor):\n"
           "    a = 'eq' if p_grupo == p_factor else 'no'\n"
           "    b = 'ne' if p_grupo != p_factor else 'no'\n"
           "    c = 'not' if not (p_factor > 1) else 'no'\n"
           "    d = 'or' if p_factor > 1 or p_grupo == 'A' else 'no'\n"
           "    e = 'in' if p_grupo not in ('A', 'B') else 'no'\n"
           "    return {'p_total': p_factor * 2 + 1, 'p_msg': a + b + c + d + e + 'x' + p_grupo}\n")
    got = run(parse(src), toy_proc, make_obs(toy_proc, toy_state, {"p_grupo": None, "p_factor": None}))
    # NULL = NULL, NULL <> NULL, NOT NULL, NULL OR NULL, NULL NOT IN (...) are not true
    assert got.outputs == {"p_total": None, "p_msg": "nononononox"}
    got = run(parse(src), toy_proc, make_obs(toy_proc, toy_state, {"p_grupo": "A", "p_factor": None}))
    assert got.outputs["p_msg"] == "nononoornoxA"


def test_session_state_carries_over_and_survives_errors(toy_proc, toy_state):
    from dbreaker.infer.verifier import replay
    src = ("def handler(db, p_grupo, p_factor):\n"
           "    n = db.session_get('n', 0) + 1\n"
           "    db.session_set('n', n)\n"
           "    if p_factor is None:\n"
           "        fail(-20001, 'factor nulo')\n"
           "    return {'p_total': n, 'p_msg': 'ok'}\n")
    h = parse(src)
    obs = [make_obs(toy_proc, toy_state, {"p_factor": f}) for f in (D(1), None, D(1))]
    for i, o in enumerate(obs):
        o.session, o.step = "s1", i
    outs = [got for _, got in replay(h, toy_proc, obs)]
    assert outs[0].outputs["p_total"] == 1
    assert outs[1].error["code"] == -20001      # the failed call still bumped the counter
    assert outs[2].outputs["p_total"] == 3
    fresh = make_obs(toy_proc, toy_state, {"p_factor": D(1)})  # no session: fresh state
    assert run(h, toy_proc, fresh).outputs["p_total"] == 1
