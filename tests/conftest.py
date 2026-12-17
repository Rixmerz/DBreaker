import os
from datetime import datetime

import pytest

from dbreaker.model import Column, Observation, ProcInfo, Argument, Signature, Table


def pg_available() -> bool:
    try:
        import psycopg
        from dbreaker.config import settings
        psycopg.connect(settings.pg_dsn, connect_timeout=2).close()
        return True
    except Exception:  # noqa: BLE001
        return False


@pytest.fixture
def toy_proc() -> ProcInfo:
    """Procedimiento sintético (no es del laboratorio) para probar la maquinaria."""
    items = Table("items", [
        Column("id", "NUMBER", 10, 0, nullable=False),
        Column("grupo", "VARCHAR2", length=5, nullable=False),
        Column("precio", "NUMBER", 10, 2, nullable=False),
        Column("vence", "DATE"),
    ], ["id"])
    log = Table("log", [
        Column("id", "NUMBER", 10, 0, nullable=False),
        Column("item_id", "NUMBER", 10, 0, nullable=False),
        Column("texto", "VARCHAR2", length=40, nullable=False),
        Column("fecha", "DATE", nullable=False),
    ], ["id"])
    sig = Signature("pr_toy", "PROCEDURE", [
        Argument("p_grupo", "IN", "VARCHAR2"), Argument("p_factor", "IN", "NUMBER"),
        Argument("p_total", "OUT", "NUMBER"), Argument("p_msg", "OUT", "VARCHAR2"),
    ])
    return ProcInfo(sig, {"items": items, "log": log}, ["seq_log"], wrapped=True)


@pytest.fixture
def toy_state():
    from decimal import Decimal as D
    return {"items": [
        {"id": D(1), "grupo": "A", "precio": D("10.50"), "vence": datetime(2026, 1, 31)},
        {"id": D(2), "grupo": "A", "precio": D("0.25"), "vence": None},
        {"id": D(3), "grupo": "B", "precio": D("99.99"), "vence": datetime(2026, 3, 1)},
    ]}


def make_obs(proc, state, inputs, clock=datetime(2026, 1, 31, 10, 0), seq=None, **kw) -> Observation:
    return Observation(id="t", proc=proc.name, origin="traffic", clock=clock,
                       seq_start=seq or {s: 100 for s in proc.sequences}, inputs=inputs,
                       outputs=kw.get("outputs"), error=kw.get("error"), pre_state=state,
                       diff=kw.get("diff", {}), trace=[])
