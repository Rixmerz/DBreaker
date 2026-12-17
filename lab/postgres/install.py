"""Install the legacy PostgreSQL lab (source engine) in its own database.

This is the only code that reads lab/postgres/blackbox/*.sql. PostgreSQL has no
equivalent of Oracle's `wrap`, so the framework simply never reads pg_proc.prosrc:
the source engine is driven by behavior only, exactly as with Oracle.

Usage: python lab/postgres/install.py [--reset]
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import psycopg

HERE = Path(__file__).parent
ADMIN_DSN = os.environ.get("DBK_PG_DSN", "host=localhost port=5432 dbname=dbreaker user=dbreaker password=dbreaker")
SRC_DSN = os.environ.get("DBK_PGSRC_DSN", "host=localhost port=5432 dbname=legacy user=dbreaker password=dbreaker")


def main(reset: bool) -> None:
    with psycopg.connect(ADMIN_DSN, autocommit=True) as admin:
        exists = admin.execute("select 1 from pg_database where datname = 'legacy'").fetchone()
        if exists and reset:
            admin.execute("drop database legacy with (force)")
            exists = None
        if not exists:
            admin.execute("create database legacy")
    with psycopg.connect(SRC_DSN, autocommit=True) as c:
        if not c.execute("select 1 from pg_namespace where nspname = 'ventas'").fetchone():
            c.execute((HERE / "01_schema.sql").read_text())
        for src in sorted((HERE / "blackbox").glob("*.sql")):
            c.execute(src.read_text())
            print(f"installed: {src.stem}")


if __name__ == "__main__":
    main(reset="--reset" in sys.argv)
