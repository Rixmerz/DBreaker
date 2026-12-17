"""Install the legacy SQL Server lab (source engine).

The only code that reads lab/sqlserver/blackbox/*.sql. The framework never reads
sys.sql_modules: the source engine is driven by observed behavior only.

Usage: python lab/sqlserver/install.py [--reset]
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pymssql

HERE = Path(__file__).parent
HOST = os.environ.get("DBK_MSSQL_HOST", "localhost")
PORT = int(os.environ.get("DBK_MSSQL_PORT", "1433"))
PASSWORD = os.environ.get("DBK_MSSQL_PASSWORD", "Dbreaker!2026")


def main(reset: bool) -> None:
    with pymssql.connect(server=HOST, port=PORT, user="sa", password=PASSWORD, autocommit=True) as c:
        cur = c.cursor()
        cur.execute("SELECT db_id('legacy')")
        exists = cur.fetchone()[0] is not None
        if exists and reset:
            cur.execute("ALTER DATABASE legacy SET SINGLE_USER WITH ROLLBACK IMMEDIATE; DROP DATABASE legacy")
            exists = False
        if not exists:
            cur.execute("CREATE DATABASE legacy")
    with pymssql.connect(server=HOST, port=PORT, user="sa", password=PASSWORD, database="legacy",
                         autocommit=True) as c:
        cur = c.cursor()
        cur.execute("SELECT object_id('dbo.stock')")
        if cur.fetchone()[0] is None:
            cur.execute((HERE / "01_schema.sql").read_text())
        for src in sorted((HERE / "blackbox").glob("*.sql")):
            cur.execute(src.read_text())
            print(f"installed: {src.stem}")


if __name__ == "__main__":
    main(reset="--reset" in sys.argv)
