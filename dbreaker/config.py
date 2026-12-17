"""Configuración por variables de entorno (valores por defecto = laboratorio)."""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    ora_dsn: str = os.environ.get("DBK_ORACLE_DSN", "localhost:1521/FREEPDB1")
    ora_user: str = os.environ.get("DBK_ORACLE_USER", "dbk")
    ora_password: str = os.environ.get("DBK_ORACLE_PASSWORD", "dbk")
    ora_sys_password: str = os.environ.get("DBK_ORACLE_SYS_PASSWORD", "dbreaker")
    pg_dsn: str = os.environ.get(
        "DBK_PG_DSN", "host=localhost port=5432 dbname=dbreaker user=dbreaker password=dbreaker")
    workdir: str = os.environ.get("DBK_WORKDIR", "runs")
    model: str = os.environ.get("DBK_MODEL", "claude-opus-5-5")


settings = Settings()
