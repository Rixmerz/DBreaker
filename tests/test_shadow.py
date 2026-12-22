"""Phase 1: the verifier locates errors in a third-party migration."""
from pathlib import Path

import pytest

from conftest import pg_available
from dbreaker.shadow import verify_external
from dbreaker.workspace import Workspace

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not pg_available(), reason="PostgreSQL not available")


def test_shadow_flags_regions_of_ora2pg_style_translation(tmp_path):
    import shutil
    shutil.copytree(ROOT / "runs" / "pr_apply_payment", tmp_path / "pr_apply_payment")
    rep = verify_external(Workspace(tmp_path), "pr_apply_payment",
                          ROOT / "examples" / "pr_apply_payment.ora2pg_style.sql", schema="mig")  # the example file creates the procedure in mig
    by = {r.outcome: r for r in rep.regions}
    assert by["ERROR -20003"].ready and by["ERROR -20002"].ready
    assert not by["OK"].ready            # missing the implicit %TYPE rounding
    assert not by["ERROR -20001"].ready  # '||' with NULL nulls out the message
    assert "Account  does not exist" in "\n".join(by["ERROR -20001"].examples)
    assert (tmp_path / "pr_apply_payment" / "SHADOW_REPORT.md").exists()
