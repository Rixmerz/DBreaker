"""What the data dictionary reveals about an obfuscated (wrapped) procedure.

Signature (USER_ARGUMENTS), dependencies (USER_DEPENDENCIES) and table
metadata: all of this is available even when the source code is wrapped.
"""
from __future__ import annotations

from ..model import Argument, Column, ProcInfo, Signature, Table


SUPPORTED_ARG_TYPES = {"NUMBER", "INTEGER", "VARCHAR2", "CHAR", "DATE"}


def norm_column_type(dt: str) -> str:
    """Oracle column type -> DBreaker value domain (unknown types are kept as-is and flagged)."""
    dt = (dt or "").upper()
    if dt in ("NUMBER", "FLOAT", "BINARY_FLOAT", "BINARY_DOUBLE", "INTEGER"):
        return "NUMBER"
    if dt in ("VARCHAR2", "NVARCHAR2", "VARCHAR", "CLOB", "NCLOB", "LONG"):
        return "VARCHAR2"
    if dt in ("CHAR", "NCHAR"):
        return "CHAR"
    if dt == "DATE" or (dt.startswith("TIMESTAMP") and "TIME ZONE" not in dt):
        return "DATE"  # TIMESTAMP is compared at second precision (see README)
    return dt


def norm_arg_type(dt: str) -> str:
    """Oracle argument type -> DBreaker type; INTEGER-like PL/SQL types round at the boundary."""
    dt = (dt or "").upper()
    if dt in ("PL/SQL PLS_INTEGER", "PLS_INTEGER", "BINARY_INTEGER", "PL/SQL BINARY_INTEGER", "INTEGER",
              "SMALLINT", "PERSONAL", "POSITIVE", "SIMPLE_INTEGER"):
        return "INTEGER"
    return norm_column_type(dt)


def list_procs(conn) -> list[str]:
    cur = conn.cursor()
    cur.execute("select object_name from user_objects where object_type in ('PROCEDURE','FUNCTION') "
                "order by object_name")
    return [r[0].lower() for r in cur]


def table_info(conn, name: str) -> Table:
    cur = conn.cursor()
    cur.execute("""select column_name, data_type, data_precision, data_scale, char_length, nullable
                     from user_tab_columns where table_name = upper(:t) order by column_id""", t=name)
    def i(x):
        return None if x is None else int(x)
    cols = []
    for c, raw, p, s, ln, nl in cur:
        dt = norm_column_type(raw)
        cols.append(Column(name=c.lower(), data_type=dt,
                           precision=i(p) if dt == "NUMBER" and raw.upper() == "NUMBER" else None,
                           scale=i(s) if dt == "NUMBER" and raw.upper() == "NUMBER" else None,
                           length=i(ln) if raw.upper() in ("VARCHAR2", "NVARCHAR2", "CHAR", "NCHAR", "VARCHAR") else None,
                           nullable=(nl == "Y")))
    if not cols:
        raise LookupError(f"table {name} not found")
    cur.execute("""select cc.column_name from user_constraints c
                     join user_cons_columns cc on cc.constraint_name = c.constraint_name
                    where c.table_name = upper(:t) and c.constraint_type = 'P'
                    order by cc.position""", t=name)
    pk = [r[0].lower() for r in cur]
    return Table(name=name.lower(), columns=cols, pk=pk or [c.name for c in cols])


def proc_info(conn, name: str) -> ProcInfo:
    """Catalog information for a standalone routine or a packaged one ("pkg.proc")."""
    cur = conn.cursor()
    pkg, _, sub = name.rpartition(".")
    if pkg:
        cur.execute("""select min(subprogram_id), max(case when position = 0 and argument_name is null
                                                           then 1 else 0 end)
                         from user_arguments where package_name = upper(:k) and object_name = upper(:p)""",
                    k=pkg, p=sub)
        sp_id, is_fn = cur.fetchone()
        if sp_id is None:
            raise LookupError(f"procedure {name} not found")
        kind = "FUNCTION" if is_fn else "PROCEDURE"
        cur.execute("""select argument_name, in_out, data_type, position from user_arguments
                        where package_name = upper(:k) and object_name = upper(:p)
                          and subprogram_id = :i and data_level = 0 and data_type is not null
                        order by position""", k=pkg, p=sub, i=sp_id)
        owner_obj = pkg
    else:
        cur.execute("select object_type from user_objects where object_name = upper(:p) "
                    "and object_type in ('PROCEDURE','FUNCTION')", p=name)
        row = cur.fetchone()
        if not row:
            raise LookupError(f"procedure {name} not found")
        kind = row[0]
        cur.execute("""select argument_name, in_out, data_type, position from user_arguments
                        where object_name = upper(:p) and package_name is null and data_level = 0
                        order by position""", p=name)
        owner_obj = name
    args, ret = [], None
    for an, mode, dt, pos in cur:
        if pos == 0 and an is None:
            ret = norm_arg_type(dt)
        else:
            args.append(Argument(name=an.lower(), mode=mode, data_type=norm_arg_type(dt)))
    table_names, seq_names = dependency_closure(conn, owner_obj)
    tables = {t.lower(): table_info(conn, t) for t in table_names}
    seqs = [s.lower() for s in seq_names]
    cur.execute("select text from user_source where name = upper(:p) and line = 1 "
                "order by decode(type, 'PACKAGE BODY', 0, 1)", p=owner_obj)
    first = (cur.fetchone() or [""])[0]
    return ProcInfo(signature=Signature(name=name.lower(), kind=kind, args=args, return_type=ret),
                    tables=tables, sequences=seqs, wrapped=" wrapped" in first.lower())


CODE_TYPES = ("PROCEDURE", "FUNCTION", "PACKAGE", "PACKAGE BODY", "TRIGGER", "TYPE", "TYPE BODY")


def dependency_closure(conn, name: str) -> tuple[list[str], list[str]]:
    """Reachable tables and sequences: direct dependencies, called code and
    enabled triggers of every reached table (cascading effects)."""
    cur = conn.cursor()
    tables: set[str] = set()
    seqs: set[str] = set()
    seen: set[str] = set()
    queue = [name.upper()]
    while queue:
        obj = queue.pop()
        if obj in seen:
            continue
        seen.add(obj)
        cur.execute("""select referenced_name, referenced_type from user_dependencies
                        where name = :o and referenced_owner = user""", o=obj)
        for rn, rt in cur.fetchall():
            if rt == "TABLE" and rn not in tables and not rn.startswith("DBK$"):
                tables.add(rn)
                cur.execute("select trigger_name from user_triggers "
                            "where table_name = :t and status = 'ENABLED'", t=rn)
                queue += [r[0] for r in cur.fetchall()]
            elif rt == "SEQUENCE":
                seqs.add(rn)
            elif rt in CODE_TYPES:
                queue.append(rn)
    return sorted(tables), sorted(seqs)


def all_tables(conn) -> list[str]:
    """Schema tables in dependency order (parents first)."""
    cur = conn.cursor()
    # exclude DBreaker's own tables, temporary tables and Oracle-internal ones (e.g. SYS_TEMP_FBT,
    # created by FLASHBACK TABLE)
    cur.execute("select table_name from user_tables where table_name not like 'DBK$%' "
                "and temporary = 'N' and table_name not like 'SYS\\_%' escape '\\' order by 1")
    names = [r[0].lower() for r in cur]
    cur.execute("""select lower(c.table_name), lower(p.table_name) from user_constraints c
                     join user_constraints p on p.constraint_name = c.r_constraint_name
                    where c.constraint_type = 'R'""")
    parents: dict[str, set[str]] = {n: set() for n in names}
    for child, parent in cur:
        if child in parents and parent != child:
            parents[child].add(parent)
    order: list[str] = []
    while parents:
        ready = sorted(n for n, ps in parents.items() if not ps - set(order))
        if not ready:
            ready = sorted(parents)
        for n in ready:
            order.append(n)
            parents.pop(n)
    return order
