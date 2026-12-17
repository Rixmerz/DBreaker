"""Installs the lab into Oracle: user, schema, data and obfuscated (wrapped) procedures.

This is the ONLY place that reads lab/oracle/blackbox/*.sql. It compiles them with
DBMS_DDL.CREATE_WRAPPED (same obfuscation as the `wrap` utility), so that only
unreadable code remains in the database. The framework (dbreaker package) never
opens these files: it works from the data dictionary, traces and behavior.

Usage: python lab/install.py [--reset]
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import oracledb  # noqa: E402

from dbreaker.config import settings  # noqa: E402
from dbreaker.oracle.conn import connect, connect_sys  # noqa: E402

HERE = Path(__file__).parent / "oracle"
GRANTS = [
    "grant create session, create table, create procedure, create sequence, create view, create trigger to {u}",
    "grant unlimited tablespace to {u}",
    "grant alter session to {u}",
    "grant alter system to {u}",  # FIXED_DATE in the clone
    "grant execute on dbms_ddl to {u}",
    "grant select on v_$diag_trace_file_contents to {u}",
    "grant select on v_$diag_info to {u}",
    "grant create any directory to {u}",
    "grant execute on dbms_flashback to {u}",  # row-level capture for large tables (AS OF SCN)  # reading traces via BFILE (versions < 12.2)
]


def statements(path: Path):
    buf = []
    for line in path.read_text().splitlines():
        if line.strip().startswith("--") or not line.strip():
            continue
        buf.append(line)
        if line.rstrip().endswith(";"):
            yield "\n".join(buf).rstrip().rstrip(";")
            buf = []


def main(reset: bool) -> None:
    u = settings.ora_user
    with connect_sys() as s:
        cur = s.cursor()
        cur.execute("select count(*) from dba_users where username = upper(:u)", u=u)
        exists = cur.fetchone()[0] > 0
        if exists and reset:
            cur.execute(f"drop user {u} cascade")
            exists = False
        if not exists:
            cur.execute(f'create user {u} identified by "{settings.ora_password}"')
        for g in GRANTS:
            cur.execute(g.format(u=u))
    with connect() as c:
        cur = c.cursor()
        for marker, files in (("CLIENTES", ("01_schema.sql", "02_seed.sql")),
                              ("TRANSFERENCIAS", ("03_schema_v2.sql", "04_seed_v2.sql")),
                              ("RETIROS", ("05_schema_v3.sql",)),
                              ("REPORTES", ("06_schema_v4.sql",))):
            cur.execute("select count(*) from user_tables where table_name = :t", t=marker)
            if cur.fetchone()[0] == 0:
                for f in files:
                    for st in statements(HERE / f):
                        cur.execute(st)
                c.commit()
        # Order: obfuscated procedures first, triggers (cannot be wrapped) last.
        sources = [f for d in ("blackbox", "blackbox_v2", "blackbox_v3", "blackbox_v4")
                   for f in sorted((HERE / d).glob("*.sql"))]  # package specs sort before bodies
        sources.sort(key=lambda p: p.stem.startswith("trg_"))
        for src in sources:
            ddl = src.read_text().strip().rstrip("/").strip()
            if src.stem.startswith("trg_"):
                # Oracle does not wrap triggers: the trigger only delegates to a wrapped procedure.
                cur.execute(ddl)
                print(f"installed (trigger, delegates to obfuscated code): {src.stem}")
            else:
                cur.callproc("dbms_ddl.create_wrapped", [ddl])
                print(f"installed (obfuscated): {src.stem}")
        cur.execute("select object_name, status from user_objects "
                    "where object_type in ('PROCEDURE','FUNCTION','TRIGGER','PACKAGE','PACKAGE BODY') "
                    "order by 1")
        for name, status in cur:
            print(f"  {name:24s} {status}")
            if status != "VALID":
                raise SystemExit(f"{name} ended up {status}")


if __name__ == "__main__":
    try:
        main(reset="--reset" in sys.argv)
    except oracledb.DatabaseError as e:
        raise SystemExit(f"Oracle error: {e}") from None
