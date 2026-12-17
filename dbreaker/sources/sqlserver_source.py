"""SQL Server as a *source* (legacy) engine.

Same surface as the Oracle and PostgreSQL clones. Engine-specific parts:

- catalog from ``sys.parameters`` / ``INFORMATION_SCHEMA`` (every table of the schema is a
  dependency: SQL Server's dependency views do not reliably cover dynamic references);
- trace from an **Extended Events** session (``sqlserver.sp_statement_completed``) filtered
  by the caller's session id, with an ``event_file`` target that is flushed when the session
  stops, so every call is traced without waiting for dispatch latency. T-SQL statements
  arrive with their text (variables, not values) and row counts;
- errors: ``THROW 50nnn`` becomes ``-(20000 + nnn)`` (so it compares with
  ``fail(-20nnn, ...)``), common engine errors map to the Oracle codes used elsewhere;
- baseline restore by table copy, sequences via ``ALTER SEQUENCE ... RESTART``, a fresh
  connection per session start.

Clock: ``GETDATE()`` cannot be frozen per session, and process-level time faking does not
work for SQL Server on Linux. Its SQLPAL layer deadlocks or crashes as soon as
``clock_gettime`` is interposed, with libfaketime 0.9.8/0.9.10 and even with a pass-through
shim. So the clock has to be set at machine level: run the SQL Server clone in its own VM
and set ``DBK_MSSQL_CLOCK_CMD`` (e.g. ``ssh clone sudo date -s '{ts}'``, ``{ts}`` =
``YYYY-MM-DD HH:MM:SS``) and optionally ``DBK_MSSQL_CLOCK_RELEASE_CMD`` (e.g. restart time
sync). Without them the clock is recorded but not controlled.
"""
from __future__ import annotations

import os
import re
import uuid
import xml.etree.ElementTree as ET
from datetime import datetime

import pymssql

from ..capture.tracefile import tables_touched
from ..model import Argument, Column, Observation, ProcInfo, Signature, SqlEvent, Table, diff_tables
from ..values import norm

HOST = os.environ.get("DBK_MSSQL_HOST", "localhost")
PORT = int(os.environ.get("DBK_MSSQL_PORT", "1433"))
USER = os.environ.get("DBK_MSSQL_USER", "sa")
PASSWORD = os.environ.get("DBK_MSSQL_PASSWORD", "Dbreaker!2026")
DATABASE = os.environ.get("DBK_MSSQL_DATABASE", "legacy")
SCHEMA = os.environ.get("DBK_MSSQL_SCHEMA", "dbo")
XE_DIR = os.environ.get("DBK_MSSQL_XE_DIR", "/var/opt/mssql/data")
CLOCK_CMD = os.environ.get("DBK_MSSQL_CLOCK_CMD", "")
CLOCK_RELEASE_CMD = os.environ.get("DBK_MSSQL_CLOCK_RELEASE_CMD", "")

TYPE_MAP = {"int": "NUMBER", "bigint": "NUMBER", "smallint": "NUMBER", "tinyint": "NUMBER",
            "decimal": "NUMBER", "numeric": "NUMBER", "money": "NUMBER", "float": "NUMBER",
            "varchar": "VARCHAR2", "nvarchar": "VARCHAR2", "char": "CHAR", "nchar": "CHAR",
            "datetime": "DATE", "datetime2": "DATE", "date": "DATE", "smalldatetime": "DATE"}
INT_TYPES = {"int": 10, "bigint": 19, "smallint": 5, "tinyint": 3}
ENGINE_ERRORS = {2627: -1, 2601: -1, 515: -1400, 8152: -12899, 2628: -12899, 8115: -1438, 8134: -1476}
DML = ("SELECT", "INSERT", "UPDATE", "DELETE", "MERGE")


def mssql_error_code(number: int) -> int:
    if 50000 <= number <= 50999:
        return -(20000 + number - 50000)
    return ENGINE_ERRORS.get(number, -99999)


def parse_xe(xml_events: list[str]) -> list[SqlEvent]:
    out = []
    for x in xml_events:
        ev = ET.fromstring(x)
        data = {d.get("name"): d for d in ev.findall("data")}

        def val(name):
            d = data.get(name)
            if d is None:
                return None
            t = d.find("text")
            v = d.find("value")
            return (t.text if t is not None and t.text else None) or (v.text if v is not None else None)
        if val("object_type") not in ("PROC", "TRIGGER"):
            continue
        stmt = " ".join((val("statement") or "").split())
        head = stmt.split(" ", 1)[0].upper() if stmt else ""
        if head not in DML:
            continue
        out.append(SqlEvent(dep=max(1, int(val("nest_level") or 1) - 1), op=head, sql=stmt, binds=[],
                            rows=int(val("row_count") or 0)))
    return out


class SqlServerSourceClone:
    engine = "sqlserver"

    def __init__(self):
        self._connect()
        self.cur.execute("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA = %s "
                         "AND TABLE_TYPE = 'BASE TABLE' AND TABLE_NAME NOT LIKE 'dbk_bl_%%' ORDER BY 1", (SCHEMA,))
        self.tables = [r[0] for r in self.cur.fetchall()]
        self._tinfo: dict[str, Table] = {}
        self._dirty: set[str] | None = None
        self._ptypes: dict[str, dict[str, str]] = {}

    def _connect(self) -> None:
        self.conn = pymssql.connect(server=HOST, port=PORT, user=USER, password=PASSWORD,
                                    database=DATABASE, autocommit=True)
        self.cur = self.conn.cursor()
        self.cur.execute("SELECT @@SPID")
        self.spid = self.cur.fetchone()[0]

    def close(self) -> None:
        self.conn.close()

    # ------------------------------------------------------------- catalog
    def table(self, name: str) -> Table:
        if name not in self._tinfo:
            self.cur.execute("""SELECT COLUMN_NAME, DATA_TYPE, NUMERIC_PRECISION, NUMERIC_SCALE,
                                       CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
                                  FROM INFORMATION_SCHEMA.COLUMNS
                                 WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s ORDER BY ORDINAL_POSITION""",
                             (SCHEMA, name))
            cols = []
            for c, dt, p, s, ln, nl in self.cur.fetchall():
                t = TYPE_MAP.get(dt, "VARCHAR2")
                if dt in INT_TYPES:
                    p, s = INT_TYPES[dt], 0
                cols.append(Column(name=c.lower(), data_type=t, precision=p if t == "NUMBER" and dt != "float" else None,
                                   scale=s if t == "NUMBER" and dt != "float" else None,
                                   length=ln if t in ("VARCHAR2", "CHAR") and ln and ln > 0 else None,
                                   nullable=(nl == "YES")))
            self.cur.execute("""SELECT kcu.COLUMN_NAME FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS tc
                                  JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE kcu
                                    ON kcu.CONSTRAINT_NAME = tc.CONSTRAINT_NAME AND kcu.TABLE_SCHEMA = tc.TABLE_SCHEMA
                                 WHERE tc.TABLE_SCHEMA = %s AND tc.TABLE_NAME = %s AND tc.CONSTRAINT_TYPE = 'PRIMARY KEY'
                                 ORDER BY kcu.ORDINAL_POSITION""", (SCHEMA, name))
            pk = [r[0].lower() for r in self.cur.fetchall()]
            self._tinfo[name] = Table(name=name.lower(), columns=cols, pk=pk or [c.name for c in cols])
        return self._tinfo[name]

    def proc(self, name: str) -> ProcInfo:
        self.cur.execute("""SELECT p.name, TYPE_NAME(p.user_type_id), p.is_output
                              FROM sys.parameters p WHERE p.object_id = OBJECT_ID(%s) ORDER BY p.parameter_id""",
                         (f"{SCHEMA}.{name}",))
        rows = self.cur.fetchall()
        self.cur.execute("SELECT type FROM sys.objects WHERE object_id = OBJECT_ID(%s)", (f"{SCHEMA}.{name}",))
        kind = self.cur.fetchone()
        if not kind:
            raise LookupError(f"routine {SCHEMA}.{name} not found")
        args, self._ptypes[name] = [], {}
        for pname, ptype, is_out in rows:
            n = pname.lstrip("@").lower()
            self._ptypes[name][n] = ptype
            args.append(Argument(name=n, mode="IN/OUT" if is_out else "IN",
                                 data_type="INTEGER" if ptype in INT_TYPES else TYPE_MAP.get(ptype, "VARCHAR2")))
        # T-SQL OUTPUT parameters are really IN/OUT; DBreaker treats them as OUT (callers pass NULL).
        args = [Argument(a.name, "OUT" if a.mode == "IN/OUT" else a.mode, a.data_type) for a in args]
        self.cur.execute("SELECT name FROM sys.sequences WHERE schema_id = SCHEMA_ID(%s)", (SCHEMA,))
        seqs = sorted(r[0].lower() for r in self.cur.fetchall())
        return ProcInfo(signature=Signature(name=name, kind="PROCEDURE", args=args),
                        tables={t.lower(): self.table(t) for t in self.tables}, sequences=seqs, wrapped=False)

    # ------------------------------------------------------------ baseline
    def has_baseline(self) -> bool:
        self.cur.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME LIKE 'dbk_bl_%%'")
        return self.cur.fetchone()[0] > 0

    def save_baseline(self, mode: str | None = None) -> None:
        for t in self.tables:
            self.cur.execute(f"IF OBJECT_ID('{SCHEMA}.dbk_bl_{t}') IS NOT NULL DROP TABLE {SCHEMA}.dbk_bl_{t}; "
                             f"SELECT * INTO {SCHEMA}.dbk_bl_{t} FROM {SCHEMA}.{t}")
        self._dirty = set()

    def mark_dirty(self, tables) -> None:
        if self._dirty is not None:
            self._dirty |= {t.lower() for t in tables}

    def restore_baseline(self) -> None:
        """Restore only the tables changed since the last restore; on a foreign-key conflict fall
        back to restoring every table."""
        dirty = self._dirty
        try:
            self._restore_subset()
        except Exception:  # noqa: BLE001 - FK between a dirty parent and a clean child
            try:
                self.conn.rollback()
            except Exception:  # noqa: BLE001
                pass
            self._dirty = None
            self._restore_subset()
        del dirty

    def _restore_subset(self) -> None:
        """Restore only the tables changed since the last restore (all of them the first time)."""
        tables = self.tables if self._dirty is None else [t for t in self.tables if t.lower() in self._dirty]
        for t in tables:
            self.cur.execute(f"DELETE FROM {SCHEMA}.{t}; INSERT INTO {SCHEMA}.{t} SELECT * FROM {SCHEMA}.dbk_bl_{t}")
        self._dirty = set()

    def snapshot(self, tables) -> dict[str, list[dict]]:
        out = {}
        for t in tables:
            info = self.table(t)
            self.cur.execute(f"SELECT {', '.join(info.colnames)} FROM {SCHEMA}.{t}")
            out[t.lower()] = [{c: norm(v) for c, v in zip(info.colnames, r)} for r in self.cur.fetchall()]
        return out

    def apply_patch(self, patch: list[dict]) -> None:
        for p in patch:
            self.mark_dirty([p["table"]])
            t = f"{SCHEMA}.{p['table']}"
            if "insert" in p:
                cols = list(p["insert"])
                self.cur.execute(f"INSERT INTO {t} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))})",
                                 tuple(p["insert"][c] for c in cols))
            elif "delete" in p:
                self.cur.execute(f"DELETE FROM {t} WHERE " + " AND ".join(f"{k} = %s" for k in p["delete"]),
                                 tuple(p["delete"].values()))
            else:
                self.cur.execute(f"UPDATE {t} SET " + ", ".join(f"{c} = %s" for c in p["set"])
                                 + " WHERE " + " AND ".join(f"{k} = %s" for k in p["key"]),
                                 tuple(p["set"].values()) + tuple(p["key"].values()))

    @property
    def clock_controlled(self) -> bool:
        return bool(CLOCK_CMD)

    def _diff_and_mark(self, proc: ProcInfo, before, after):
        diff = diff_tables(proc.tables, before, after)
        self.mark_dirty(diff)
        return diff

    def set_clock(self, clock: datetime) -> None:
        """Set the clone machine's clock through the configured command (see module docstring)."""
        if CLOCK_CMD:
            import subprocess
            subprocess.run(CLOCK_CMD.format(ts=clock.strftime("%Y-%m-%d %H:%M:%S")), shell=True, check=True)

    def release_clock(self) -> None:
        if CLOCK_RELEASE_CMD:
            import subprocess
            subprocess.run(CLOCK_RELEASE_CMD, shell=True, check=True)

    def set_sequences(self, seq_start: dict[str, int]) -> None:
        for s, v in seq_start.items():
            self.cur.execute(f"ALTER SEQUENCE {SCHEMA}.{s} RESTART WITH {int(v)}")

    def reset_session_state(self) -> None:
        self.conn.close()
        self._connect()

    # --------------------------------------------------------------- trace
    def _xe_start(self) -> tuple[str, str]:
        name = "dbk_" + uuid.uuid4().hex[:10]
        path = f"{XE_DIR}/{name}.xel"
        self.cur.execute(f"""CREATE EVENT SESSION {name} ON SERVER
            ADD EVENT sqlserver.sp_statement_completed(WHERE sqlserver.session_id = {int(self.spid)})
            ADD TARGET package0.event_file(SET filename = N'{path}')
            WITH (MAX_DISPATCH_LATENCY = 1 SECONDS, EVENT_RETENTION_MODE = NO_EVENT_LOSS);
            ALTER EVENT SESSION {name} ON SERVER STATE = START;""")
        return name, path

    def _xe_stop(self, name: str, path: str) -> list[str]:
        self.cur.execute(f"ALTER EVENT SESSION {name} ON SERVER STATE = STOP; DROP EVENT SESSION {name} ON SERVER;")
        pattern = path.replace(".xel", "*.xel")
        self.cur.execute("SELECT CAST(event_data AS nvarchar(max)) FROM sys.fn_xe_file_target_read_file(%s, NULL, NULL, NULL)",
                         (pattern,))
        return [r[0] for r in self.cur.fetchall()]

    # ---------------------------------------------------------------- call
    def _invoke(self, proc: ProcInfo, inputs: dict):
        sig = proc.signature
        if sig.name not in self._ptypes:
            self.proc(sig.name)
        types = self._ptypes[sig.name]
        decl, params, outs = [], [], []
        for a in sig.args:
            if a.mode == "OUT":
                decl.append(f"DECLARE @o_{a.name} {types[a.name]};")
                params.append(f"@{a.name} = @o_{a.name} OUTPUT")
                outs.append(a.name)
            else:
                v = inputs.get(a.name)
                if v is None:
                    lit = "NULL"
                elif isinstance(v, str):
                    lit = "N'" + v.replace("'", "''") + "'"
                elif isinstance(v, datetime):
                    lit = f"'{v.isoformat(sep=' ')}'"
                else:
                    lit = str(v)
                # EXEC accepts only constants or variables, so every input goes through a variable.
                decl.append(f"DECLARE @i_{a.name} {types[a.name]} = {lit};")
                params.append(f"@{a.name} = @i_{a.name}")
        sel = ", ".join(f"@o_{n}" for n in outs) or "NULL"
        self.cur.execute(f"SET NOCOUNT ON; {' '.join(decl)} EXEC {SCHEMA}.{sig.name} {', '.join(params)}; SELECT {sel};")
        row = self.cur.fetchone()
        return {n: norm(v) for n, v in zip(outs, row or [])}

    @staticmethod
    def _at_boundary(proc: ProcInfo, inputs: dict) -> dict:
        """Record inputs as the routine receives them: SQL Server truncates decimals passed to
        integer parameters (PostgreSQL rounds them), so the converted value is what is observed."""
        from decimal import ROUND_DOWN, Decimal
        out = dict(inputs)
        for a in proc.signature.inputs:
            v = out.get(a.name)
            if a.data_type == "INTEGER" and v is not None and not isinstance(v, (str, bool, datetime)):
                out[a.name] = Decimal(v).quantize(Decimal(1), rounding=ROUND_DOWN)
        return out

    def call(self, proc: ProcInfo, inputs: dict, clock: datetime, seq_start: dict[str, int], origin: str,
             *, restore: bool = False, patch: list[dict] | None = None, note: str = "",
             session: str | None = None, step: int = 0) -> Observation:
        if restore:
            self.restore_baseline()
        if patch:
            self.apply_patch(patch)
        if session is None or step == 0:
            self.reset_session_state()
        inputs = self._at_boundary(proc, inputs)
        self.set_sequences(seq_start)
        self.set_clock(clock)
        deps = list(proc.tables)
        before = self.snapshot(deps)
        name, path = self._xe_start()
        outputs, error = None, None
        try:
            outputs = self._invoke(proc, inputs)
        except pymssql.Error as e:
            num = e.args[0] if e.args and isinstance(e.args[0], int) else 0
            raw = e.args[1].decode(errors="replace") if len(e.args) > 1 and isinstance(e.args[1], bytes) else str(e)
            error = {"code": mssql_error_code(num), "message": raw.split("DB-Lib error message")[0].strip()}
            self.cur.execute("IF @@TRANCOUNT > 0 ROLLBACK")
        events = parse_xe(self._xe_stop(name, path))
        after = self.snapshot(deps)
        self.release_clock()
        touched = tables_touched(events)
        needed = [t for t in deps if t in touched and touched[t] - {"INSERT"}]
        return Observation(
            id=uuid.uuid4().hex[:8], proc=proc.name, origin=origin, clock=clock, seq_start=dict(seq_start),
            inputs={k: norm(v) for k, v in inputs.items()}, outputs=outputs, error=error,
            pre_state={t: before[t] for t in needed}, diff=self._diff_and_mark(proc, before, after),
            trace=events, note=note, session=session, step=step)

    def call_session(self, proc: ProcInfo, steps, seq_start, origin, *, restore=False, patch=None,
                     note="", seq_step: int = 100) -> list[Observation]:
        sid = uuid.uuid4().hex[:8]
        return [self.call(proc, inputs, clock, {k: v + i * seq_step for k, v in seq_start.items()}, origin,
                          restore=restore and i == 0, patch=patch if i == 0 else None, note=note,
                          session=sid, step=i)
                for i, (inputs, clock) in enumerate(steps)]
