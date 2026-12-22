"""Cutover router: never route to the new system a call from a region that is not ready."""
from pathlib import Path

import pytest

from conftest import pg_available
from dbreaker import router as rt
from dbreaker.ir import parse
from dbreaker.workspace import Workspace

ROOT = Path(__file__).resolve().parents[1]
WS = Workspace(ROOT / "runs")
PROC = "pr_apply_payment"


def _data():
    return WS.proc(PROC), WS.training(PROC), WS.store(PROC, "holdout").load()


def test_certified_implementation_routes_everything_to_new():
    proc, train, test = _data()
    regions, _ = rt.region_readiness(proc, train + test, handler=parse(WS.handler_path(PROC).read_text()))
    router, ev = rt.build(proc, train, test, regions)
    assert all(regions.values())
    assert ev["routed to new but in a region that is NOT ready"] == 0
    assert ev["routed to new"].startswith(str(len(test)))


@pytest.mark.skipif(not pg_available(), reason="PostgreSQL not available")
def test_partial_migration_is_routed_conservatively():
    proc, train, test = _data()
    sql = (ROOT / "examples" / "pr_apply_payment.ora2pg_style.sql").read_text()
    regions, _ = rt.region_readiness(proc, train + test, sql=sql)
    router, ev = rt.build(proc, train, test, regions)
    assert 0 < sum(regions.values()) < len(regions)
    assert ev["routed to new but in a region that is NOT ready"] == 0
    assert "p_amount <= 0" in router.rules()
    assert "CREATE OR REPLACE FUNCTION mig.route__pr_apply_payment" in router.to_plpgsql()
