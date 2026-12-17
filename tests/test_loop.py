from decimal import Decimal as D

from conftest import make_obs
from dbreaker.infer.loop import ScriptedProposer, infer
from dbreaker.infer.verifier import run
from dbreaker.ir import parse
from test_ir import TOY

WRONG = TOY.replace("rnd(total, 2)", "rnd(total, 1)")
LONGER = TOY.replace('"ok" if total > 5 else "bajo"', '"ok" if total > 5 and total > 4 else "bajo"')


def corpus(proc, state):
    h = parse(TOY)
    out = []
    for g, f in [("A", D("1.005")), ("B", D(3)), ("Z", D(1)), ("A", None)]:
        o = make_obs(proc, state, {"p_grupo": g, "p_factor": f})
        r = run(h, proc, o)
        o.outputs, o.error, o.diff = r.outputs, r.error, r.diff
        out.append(o)
    return out


def test_cegis_feeds_counterexamples_and_keeps_shortest(toy_proc, toy_state):
    obs = corpus(toy_proc, toy_state)
    wrap = lambda s: f"```python\n{s}\n```"  # noqa: E731
    prop = ScriptedProposer(["sin código", wrap(WRONG), wrap(LONGER), wrap(TOY)])
    res = infer(toy_proc, obs, prop, max_iters=6, simplify_rounds=1, log=lambda *_: None)
    assert res.ok and res.best.source.strip() == TOY.strip()
    # el feedback al proponente incluye contraejemplos concretos
    fb = prop.seen[2][-1]["content"]
    assert "Contraejemplos" in fb and "p_total" in fb
    # el expediente inicial nunca contiene código fuente PL/SQL
    assert "ofuscado" in prop.seen[0][0]["content"]
    assert [a.passed for a in res.attempts] == [0, 3, 4, 4]
