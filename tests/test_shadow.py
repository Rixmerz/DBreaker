"""Fase 1: el verificador localiza errores de una migración hecha por terceros."""
from pathlib import Path

import pytest

from conftest import pg_available
from dbreaker.shadow import verify_external
from dbreaker.workspace import Workspace

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not pg_available(), reason="PostgreSQL no disponible")


def test_shadow_flags_regions_of_ora2pg_style_translation(tmp_path):
    import shutil
    shutil.copytree(ROOT / "runs" / "pr_aplicar_pago", tmp_path / "pr_aplicar_pago")
    rep = verify_external(Workspace(tmp_path), "pr_aplicar_pago",
                          ROOT / "examples" / "pr_aplicar_pago.ora2pg_style.sql", schema="mig")  # el archivo de ejemplo crea el procedimiento en mig
    by = {r.outcome: r for r in rep.regions}
    assert by["ERROR -20003"].ready and by["ERROR -20002"].ready
    assert not by["OK"].ready            # falta el redondeo implícito de %TYPE
    assert not by["ERROR -20001"].ready  # '||' con NULL anula el mensaje
    assert "Cuenta  no existe" in "\n".join(by["ERROR -20001"].examples)
    assert (tmp_path / "pr_aplicar_pago" / "SHADOW_REPORT.md").exists()
