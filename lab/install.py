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
    "grant create session, create table, create procedure, create sequence, create view, create trigger to {u}",
    "grant unlimited tablespace to {u}",
    "grant alter session to {u}",
    "grant alter system to {u}",  # FIXED_DATE en el clon
    "grant execute on dbms_ddl to {u}",
    "grant select on v_$diag_trace_file_contents to {u}",
    "grant select on v_$diag_info to {u}",
    "grant create any directory to {u}",  # lectura de trazas por BFILE (versiones < 12.2)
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
                              ("TRANSFERENCIAS", ("03_schema_v2.sql", "04_seed_v2.sql"))):
            cur.execute("select count(*) from user_tables where table_name = :t", t=marker)
            if cur.fetchone()[0] == 0:
                for f in files:
                    for st in statements(HERE / f):
                        cur.execute(st)
                c.commit()
        # Orden: procedimientos ofuscados primero, triggers (no ofuscables) al final.
        sources = sorted((HERE / "blackbox").glob("*.sql")) + sorted((HERE / "blackbox_v2").glob("*.sql"))
        sources.sort(key=lambda p: p.stem.startswith("trg_"))
        for src in sources:
            ddl = src.read_text().strip().rstrip("/").strip()
            if src.stem.startswith("trg_"):
                # Oracle no ofusca triggers: el trigger solo delega en un procedimiento wrapped.
                cur.execute(ddl)
                print(f"instalado (trigger, delega en código ofuscado): {src.stem}")
            else:
                cur.callproc("dbms_ddl.create_wrapped", [ddl])
                print(f"instalado (ofuscado): {src.stem}")
        cur.execute("select object_name, status from user_objects "
                    "where object_type in ('PROCEDURE','FUNCTION','TRIGGER') order by 1")
        for name, status in cur:
            print(f"  {name:24s} {status}")
            if status != "VALID":
                raise SystemExit(f"{name} quedó {status}")


if __name__ == "__main__":
    try:
        main(reset="--reset" in sys.argv)
    except oracledb.DatabaseError as e:
        raise SystemExit(f"error Oracle: {e}") from None
