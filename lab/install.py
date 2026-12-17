"""Instala el laboratorio en Oracle: usuario, esquema, datos y procedimientos ofuscados.

Este es el ÚNICO lugar que lee lab/oracle/blackbox/*.sql. Los compila con
DBMS_DDL.CREATE_WRAPPED (misma ofuscación que la utilidad `wrap`), de modo que
en la base solo queda código ilegible. El framework (paquete dbreaker) nunca
abre estos archivos: trabaja con diccionario, trazas y comportamiento.

Uso: python lab/install.py [--reset]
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
    "grant create session, create table, create procedure, create sequence, create view to {u}",
    "grant unlimited tablespace to {u}",
    "grant alter session to {u}",
    "grant alter system to {u}",  # FIXED_DATE en el clon
    "grant execute on dbms_ddl to {u}",
    "grant select on v_$diag_trace_file_contents to {u}",
    "grant select on v_$diag_info to {u}",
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
        cur.execute("select count(*) from user_tables")
        if cur.fetchone()[0] == 0:
            for f in ("01_schema.sql", "02_seed.sql"):
                for st in statements(HERE / f):
                    cur.execute(st)
            c.commit()
        for src in sorted((HERE / "blackbox").glob("*.sql")):
            ddl = src.read_text().strip().rstrip("/").strip()
            cur.callproc("dbms_ddl.create_wrapped", [ddl])
            print(f"instalado (ofuscado): {src.stem}")
        cur.execute("select object_name, status from user_objects "
                    "where object_type in ('PROCEDURE','FUNCTION') order by 1")
        for name, status in cur:
            print(f"  {name:24s} {status}")
            if status != "VALID":
                raise SystemExit(f"{name} quedó {status}")


if __name__ == "__main__":
    try:
        main(reset="--reset" in sys.argv)
    except oracledb.DatabaseError as e:
        raise SystemExit(f"error Oracle: {e}") from None
