"""Business logic document: faithful wording, honest evidence. No database needed."""
from pathlib import Path

import pytest

from dbreaker.document import Narrator, build, constants, open_points, routine, to_html, to_markdown
from dbreaker.infer.verifier import replay
from dbreaker.ir import parse
from dbreaker.strength import mutants, survivors
from dbreaker.workspace import Workspace

ROOT = Path(__file__).resolve().parents[1]


def narrate(src: str, wd="runs", proc="pr_apply_payment") -> tuple[Narrator, str]:
    n = Narrator(parse(src), Workspace(ROOT / wd).proc(proc), {}, {})
    flat = []

    def walk(steps):
        for t, _, sub in steps:
            flat.append(t)
            walk(sub)
    walk(n.run())
    return n, "\n".join(flat)


def test_a_variable_that_changes_is_never_described_by_its_first_value():
    _, t = narrate('''
def handler(db, p_account_id, p_amount):
    d = trunc_date(db.sysdate())
    if hour(db.sysdate()) >= 14:
        d = add_days(d, 1)
    db.update("accounts", where={"id": p_account_id}, values={"last_payment_date": d})
    return {"p_final_balance": 0}
''')
    assert "Set **d** to today." in t
    assert "If the time is 14:00 or later: set **d** to d plus 1 day(s)." in t
    assert "last payment date = d" in t


def test_wording_keeps_boundaries_and_nesting():
    n, t = narrate('''
def handler(db, p_account_id, p_amount):
    c = db.select_one("accounts", where={"id": p_account_id})
    if c is None:
        fail(-20001, "Account " + to_char(p_account_id) + " does not exist")
    if c.status == "BLOCKED":
        if p_amount > 100:
            fail(-20002, "Blocked")
    elif p_amount >= 50:
        fail(-20003, "Too much")
    db.update("accounts", where={"id": p_account_id}, values={"debt_balance": db.col("debt_balance") + 700})
    return {"p_final_balance": 0}
''')
    assert "“Account {account id} does not exist”" in t
    assert "is greater than 100" in t and "is at least 50" in t
    assert "If the account's status is “BLOCKED”:\n" in t  # a nested condition stays nested: no dangling 'otherwise'
    assert [r["code"] for r in n.rejections] == [-20001, -20002, -20003]
    assert ["700", "debt balance = its current debt balance + 700", "confirmed"] in constants(n, {})


@pytest.mark.parametrize("wd,proc", [("runs", "pr_apply_payment"), ("runs", "pr_calculate_interest"),
                                     ("runs3_eff_low", "pkg_teller.withdraw")])
def test_document_of_certified_routines(wd, proc):
    r = routine(Workspace(ROOT / wd), proc, None, {})
    assert r["report"].ok
    blocks = build("Spec", [r])
    md, page = to_markdown(blocks), to_html(blocks)
    for code in {x["code"] for x in r["n"].rejections}:
        assert str(code) in md and str(code) in page
    assert "db." not in md and "None" not in md  # no code leaks into the prose
    assert "not final" not in md


def test_a_rule_the_evidence_contradicts_is_announced(tmp_path):
    h = tmp_path / "h.py"
    h.write_text((ROOT / "runs/pr_calculate_interest/handler.py").read_text().replace("0.19", "0.18"))
    r = routine(Workspace(ROOT / "runs"), "pr_calculate_interest", h, {})
    assert "this section is not final" in to_markdown(build("Spec", [r]))


def test_unprobed_boundary_is_reported_as_open():
    ws = Workspace(ROOT / "runs")
    proc, h = ws.proc("pr_apply_payment"), parse((ROOT / "runs/pr_apply_payment/handler.py").read_text())
    # keep only comfortable payments: nobody pays zero nor exactly the debt
    obs = [o for o in ws.training("pr_apply_payment") if not o.error and o.outputs["p_final_balance"] > 0]
    assert obs and all(True for _ in replay(h, proc, obs))
    alive, tried = survivors(h, proc, obs)
    assert any(m.kind == "boundary" for m in alive) and tried > len(alive) > 0
    n = Narrator(h, proc, {}, {})
    n.run()
    assert any("exactly on the limit" in p for p in open_points({"n": n, "weak": alive}))


def test_equivalent_mutants_are_not_generated():
    h = parse('def handler(db, a):\n    if a < 5:\n        a = 5\n    return {"x": rnd(a, 2)}\n')
    assert [m.text for m in mutants(h)] == ["5", "5"]  # the clamp comparison and the rounding digits are skipped
