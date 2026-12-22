"""The verdict must not promise more than the holdout tested."""
import json
from pathlib import Path

import pytest

from dbreaker.certify import Certificate, outcome
from dbreaker.workspace import Workspace

ROOT = Path(__file__).resolve().parents[1]
CERTS = sorted(ROOT.glob("runs*/*/certificate.json"))


def cert(**kw):
    base = dict(proc="p", handler_size=1, training_total=5, training_passed=5, holdout_total=9,
                holdout_ir_passed=9, holdout_pg_passed=9, holdout_paths=2, new_paths=0, seed=1)
    return Certificate(**{**base, **kw})


def test_verdict():
    assert cert().verdict == "EQUIVALENT"
    assert cert(untested_outcomes=["OK"]).verdict == "INCOMPLETE"
    assert cert(holdout_total=0, holdout_ir_passed=0, holdout_pg_passed=0).verdict == "INCOMPLETE"
    assert cert(holdout_pg_passed=8, untested_outcomes=["OK"]).verdict == "NOT EQUIVALENT"


@pytest.mark.parametrize("path", CERTS, ids=lambda p: f"{p.parts[-3]}/{p.parts[-2]}")
def test_committed_certificates_cover_every_known_outcome(path):
    c = json.loads(path.read_text())
    ws = Workspace(path.parents[1])
    known = {outcome(o) for o in ws.training(c["proc"])}
    tested = {outcome(o) for o in ws.store(c["proc"], "holdout").load()}
    assert c["verdict"] == "EQUIVALENT"
    assert known <= tested, f"never tested on the target: {known - tested}"
