"""PostgreSQL as a *source* (legacy) engine.

Same surface as :class:`dbreaker.oracle.clone.OracleClone`, so capture, probing,
certification, live shadowing and routing work unchanged. Engine-specific parts:

- catalog from ``pg_proc`` / ``information_schema`` (PostgreSQL does not record which
  tables a PL/pgSQL function uses, so every table of the legacy schema is a dependency);
- trace from ``auto_explain`` with ``log_nested_statements`` and ``log_level = notice``:
  every SQL statement a function runs arrives as a client notice with its plan, actual
  row counts and the concrete values the plan used (they stand in for Oracle's binds);
- errors: SQLSTATE mapped to an Oracle-style integer code (custom ``XX999`` codes become
  ``-(20000 + 999)``, so they compare with ``fail(-20999, ...)`` in the IR);
- baseline restore by table copy, sequences via ``setval``, sessions via ``DISCARD ALL``
  semantics (a reconnect resets session state).

Clock: PostgreSQL cannot freeze ``now()`` by itself, so the legacy clone runs in its own
cluster with **libfaketime** preloaded (``lab/postgres/legacy-cluster.sh``). Before each
call the clone writes the frozen instant to the libfaketime timestamp file
(``DBK_PGSRC_FAKETIME_FILE``) and writes ``+0`` (real time) when the call ends — the
equivalent of Oracle's ``ALTER SYSTEM SET FIXED_DATE``. Without that file the clock is
recorded but not controlled.
"""
from __future__ import annotations

import os
import re
import uuid
from datetime import datetime
from decimal import Decimal, InvalidOperation

import psycopg
from psycopg import sql as pgsql

from ..model import Argument, Column, Observation, ProcInfo, Signature, SqlEvent, Table, diff_tables
from ..values import norm

SRC_DSN = os.environ.get("DBK_PGSRC_DSN", "host=localhost port=5433 dbname=legacy user=dbreaker password=dbreaker")
FAKETIME_FILE = os.environ.get("DBK_PGSRC_FAKETIME_FILE", "/var/lib/dbreaker/faketime/pg.rc")
SRC_SCHEMA = os.environ.get("DBK_PGSRC_SCHEMA", "ventas")

TYPE_MAP = {
    "numeric": "NUMBER", "integer": "NUMBER", "bigint": "NUMBER", "smallint": "NUMBER",
    "double precision": "NUMBER", "real": "NUMBER", "character varying": "VARCHAR2", "text": "VARCHAR2",
    "character": "CHAR", "timestamp without time zone": "DATE", "date": "DATE",
}
STD_SQLSTATE = {"23505": -1, "23502": -1400, "22001": -12899, "22003": -1438, "22012": -1476,
                "P0002": -1403, "P0003": -1422, "P0001": -20000}
OPS = {"SELECT": "SELECT", "INSERT": "INSERT", "UPDATE": "UPDATE", "DELETE": "DELETE", "WITH": "SELECT"}
CONST = re.compile(r"(?<![\w.])(-?\d+(?:\.\d+)?)(?![\w.])|'((?:[^']|'')*)'")


def pg_error_code(sqlstate: str) -> int:
    if sqlstate in STD_SQLSTATE:
        return STD_SQLSTATE[sqlstate]
    m = re.fullmatch(r"[A-Z]{2}(\d{3})", sqlstate or "")
    return -(20000 + int(m.group(1))) if m else -99999


def parse_notices(notices: list[str], call_text: str) -> list[SqlEvent]:
    """auto_explain notices -> SqlEvents (nested statements only, in execution order)."""
    events = []
    for n in notices:
        m = re.search(r"Query Text: (.*?)\n", n + "\n", re.S)
        if not m:
            continue
        sql = " ".join(m.group(1).split())
        if sql == " ".join(call_text.split()):
            continue
        plan = n[m.end():]
        rows = re.search(r"actual rows=(\d+)", plan)
        binds = []
        for line in plan.splitlines():
            if any(k in line for k in ("Cond:", "Filter:")):
                for num, s in CONST.findall(line.split(":", 1)[1]):
                    if num:
                        try:
                            binds.append(Decimal(num))
                        except InvalidOperation:
                            pass
                    else:
                        binds.append(s.replace("''", "'"))
        events.append(SqlEvent(dep=1, op=OPS.get(sql.split()[0].upper(), "OTHER"), sql=sql,
                               binds=binds, rows=int(rows.group(1)) if rows else 0))
    return events


class PostgresSourceClone:
    engine = "postgres"

    def __init__(self, dsn: str | None = None, schema: str | None = None):
        self.dsn = dsn or SRC_DSN
        self.schema = schema or SRC_SCHEMA
        self._connect()
        self.cur.execute("select table_name from information_schema.tables where table_schema = %s "
                         "and table_type = 'BASE TABLE' and table_name not like 'dbk_bl_%%' order by 1",
                         [self.schema])
        self.tables = [r[0] for r in self.cur.fetchall()]
        self._tinfo: dict[str, Table] = {}
        self._dirty: set[str] | None = None

    def _connect(self) -> None:
        self.conn = psycopg.connect(self.dsn, autocommit=False, client_encoding="utf8")
        self.notices: list[str] = []
        self.conn.add_notice_handler(lambda d: self.notices.append(d.message_primary or ""))
        self.cur = self.conn.cursor()
        self.cur.execute(f"SET search_path = {self.schema}")
        self.conn.commit()

    def close(self) -> None:
        self.conn.close()

    # ------------------------------------------------------------- catalog
    def table(self, name: str) -> Table:
        if name not in self._tinfo:
            self.cur.execute("""select column_name, data_type, numeric_precision, numeric_scale,
                                       character_maximum_length, is_nullable
                                  from information_schema.columns
                                 where table_schema = %s and table_name = %s order by ordinal_position""",
                             [self.schema, name])
            cols = []
            for c, dt, p, s, ln, nl in self.cur.fetchall():
                t = TYPE_MAP.get(dt, "VARCHAR2")
                if dt in ("integer", "bigint", "smallint"):
                    p, s = {"integer": 10, "bigint": 19, "smallint": 5}[dt], 0
                cols.append(Column(name=c, data_type=t, precision=p if dt != "double precision" else None,
                                   scale=s if t == "NUMBER" and p is not None else None,
                                   length=ln if t in ("VARCHAR2", "CHAR") else None, nullable=(nl == "YES")))
            self.cur.execute("""select a.attname from pg_index i
                                  join pg_attribute a on a.attrelid = i.indrelid and a.attnum = any(i.indkey)
                                 where i.indrelid = %s::regclass and i.indisprimary""",
                             [f"{self.schema}.{name}"])
            pk = [r[0] for r in self.cur.fetchall()]
            self._tinfo[name] = Table(name=name, columns=cols, pk=pk or [c.name for c in cols])
        return self._tinfo[name]

    def proc(self, name: str) -> ProcInfo:
        self.cur.execute("""select p.prokind, p.proargnames, p.proargmodes,
                                   array(select format_type(t, null) from unnest(coalesce(p.proallargtypes,
                                         p.proargtypes::oid[])) t),
                                   format_type(p.prorettype, null)
                              from pg_proc p join pg_namespace n on n.oid = p.pronamespace
                             where n.nspname = %s and p.proname = %s""", [self.schema, name])
        row = self.cur.fetchone()
        if not row:
            raise LookupError(f"routine {self.schema}.{name} not found")
        kind, names, modes, types, ret = row
        modes = modes or ["i"] * len(types)
        self._pg_types = getattr(self, "_pg_types", {})
        self._pg_types[name] = {n: t for n, t in zip(names, types)}
        args = [Argument(name=n, mode={"i": "IN", "o": "OUT", "b": "IN/OUT"}[m],
                         data_type="INTEGER" if t in ("integer", "bigint", "smallint")
                         else TYPE_MAP.get(t, "VARCHAR2"))
                for n, m, t in zip(names, modes, types)]
        has_out = any(a.mode != "IN" for a in args)
        sig = Signature(name=name, kind="FUNCTION" if kind == "f" and not has_out else "PROCEDURE",
                        args=args, return_type=TYPE_MAP.get(ret, "VARCHAR2") if not has_out else None)
        self.cur.execute("select sequence_name from information_schema.sequences where sequence_schema = %s",
                         [self.schema])
        seqs = sorted(r[0] for r in self.cur.fetchall())
        return ProcInfo(signature=sig, tables={t: self.table(t) for t in self.tables}, sequences=seqs,
                        wrapped=False)

    # ------------------------------------------------------------ baseline
    def has_baseline(self) -> bool:
        self.cur.execute("select count(*) from information_schema.tables where table_schema = %s "
                         "and table_name like 'dbk_bl_%%'", [self.schema])
        return self.cur.fetchone()[0] > 0

    def save_baseline(self, mode: str | None = None) -> None:
        for t in self.tables:
            self.cur.execute(f"DROP TABLE IF EXISTS dbk_bl_{t}; CREATE TABLE dbk_bl_{t} AS SELECT * FROM {t}")
        self.conn.commit()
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
        tables = self.tables if self._dirty is None else [t for t in self.tables if t in self._dirty]
        if tables:
            self.cur.execute(f"TRUNCATE {', '.join(tables)}")
            for t in tables:
                self.cur.execute(f"INSERT INTO {t} SELECT * FROM dbk_bl_{t}")
            self.conn.commit()
        self._dirty = set()

    def snapshot(self, tables) -> dict[str, list[dict]]:
        out = {}
        for t in tables:
            info = self.table(t)
            self.cur.execute(f"SELECT {', '.join(info.colnames)} FROM {t}")
            out[t] = [{c: norm(v) for c, v in zip(info.colnames, r)} for r in self.cur.fetchall()]
        return out

    def apply_patch(self, patch: list[dict]) -> None:
        for p in patch:
            self.mark_dirty([p["table"]])
            t = p["table"]
            if "insert" in p:
                cols = list(p["insert"])
                self.cur.execute(f"INSERT INTO {t} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))})",
                                 [p["insert"][c] for c in cols])
            elif "delete" in p:
                self.cur.execute(f"DELETE FROM {t} WHERE " + " AND ".join(f"{k} = %s" for k in p["delete"]),
                                 list(p["delete"].values()))
            else:
                self.cur.execute(f"UPDATE {t} SET " + ", ".join(f"{c} = %s" for c in p["set"])
                                 + " WHERE " + " AND ".join(f"{k} = %s" for k in p["key"]),
                                 list(p["set"].values()) + list(p["key"].values()))
        self.conn.commit()

    @property
    def clock_controlled(self) -> bool:
        return bool(FAKETIME_FILE) and os.path.isdir(os.path.dirname(FAKETIME_FILE))

    def _diff_and_mark(self, proc: ProcInfo, before, after):
        diff = diff_tables(proc.tables, before, after)
        self.mark_dirty(diff)
        return diff

    def set_clock(self, clock: datetime) -> None:
        """Freeze the legacy server's wall clock at ``clock`` (libfaketime timestamp file)."""
        if self.clock_controlled:
            with open(FAKETIME_FILE, "w") as f:
                f.write(clock.strftime("%Y-%m-%d %H:%M:%S") + "\n")

    def release_clock(self) -> None:
        """Back to real time between calls, so the server's own timers keep working."""
        if self.clock_controlled:
            with open(FAKETIME_FILE, "w") as f:
                f.write("+0\n")

    def set_sequences(self, seq_start: dict[str, int]) -> None:
        for s, v in seq_start.items():
            self.cur.execute("SELECT setval(%s, %s, false)", [f"{self.schema}.{s}", int(v)])

    def reset_session_state(self) -> None:
        self.cur.execute("RESET ALL")
        self.cur.execute(f"SET search_path = {self.schema}")

    # ---------------------------------------------------------------- call
    def _invoke(self, proc: ProcInfo, inputs: dict, call_text_out: list):
        sig = proc.signature
        ins = [a for a in sig.args if a.mode in ("IN", "IN/OUT")]
        vals = [inputs.get(a.name) for a in ins]
        if sig.name not in getattr(self, "_pg_types", {}):
            self.proc(sig.name)  # ProcInfo may come from disk: load the declared argument types
        types = self._pg_types.get(sig.name, {})
        lit = ", ".join(f"CAST({pgsql.Literal(v).as_string(self.conn)} AS {types.get(a.name, 'text')})"
                        for a, v in zip(ins, vals))
        outs = [a.name for a in sig.args if a.mode in ("OUT", "IN/OUT")]
        call = f"SELECT * FROM {self.schema}.{sig.name}({lit})"
        call_text_out.append(call)
        self.cur.execute(call)
        row = self.cur.fetchone()
        if outs:
            return {n: norm(v) for n, v in zip(outs, row)}
        return {"return": norm(row[0])}

    def call(self, proc: ProcInfo, inputs: dict, clock: datetime, seq_start: dict[str, int], origin: str,
             *, restore: bool = False, patch: list[dict] | None = None, note: str = "",
             session: str | None = None, step: int = 0) -> Observation:
        if restore:
            self.restore_baseline()
        if patch:
            self.apply_patch(patch)
        if session is None or step == 0:
            self.reset_session_state()
        self.set_sequences(seq_start)
        deps = list(proc.tables)
        self.conn.commit()
        self.set_clock(clock)  # the next transaction (snapshot + call) starts at `clock`
        before = self.snapshot(deps)
        self.cur.execute("LOAD 'auto_explain'")
        for k, v in (("log_min_duration", "0"), ("log_nested_statements", "on"), ("log_level", "notice"),
                     ("log_analyze", "on"), ("log_timing", "off"), ("log_buffers", "off")):
            self.cur.execute(f"SET auto_explain.{k} = '{v}'")
        self.notices.clear()
        self.cur.execute("SAVEPOINT dbk_call")
        outputs, error, call_text = None, None, []
        try:
            outputs = self._invoke(proc, inputs, call_text)
            self.cur.execute("RELEASE SAVEPOINT dbk_call")
        except psycopg.Error as e:
            self.cur.execute("ROLLBACK TO SAVEPOINT dbk_call")
            error = {"code": pg_error_code(e.diag.sqlstate or ""), "message": e.diag.message_primary or ""}
        self.cur.execute("SET auto_explain.log_min_duration = '-1'")
        notices = list(self.notices)
        after = self.snapshot(deps)
        self.conn.commit()
        self.release_clock()
        events = parse_notices(notices, call_text[0] if call_text else "")
        from ..capture.tracefile import tables_touched
        touched = tables_touched(events)
        needed = [t for t in deps if t in touched and touched[t] - {"INSERT"}]
        return Observation(
            id=uuid.uuid4().hex[:8], proc=proc.name, origin=origin, clock=clock,
            seq_start=dict(seq_start), inputs={k: norm(v) for k, v in inputs.items()},
            outputs=outputs, error=error, pre_state={t: before[t] for t in needed},
            diff=self._diff_and_mark(proc, before, after), trace=events, note=note,
            session=session, step=step)

    def call_session(self, proc: ProcInfo, steps, seq_start, origin, *, restore=False, patch=None,
                     note="", seq_step: int = 100) -> list[Observation]:
        sid = uuid.uuid4().hex[:8]
        return [self.call(proc, inputs, clock, {k: v + i * seq_step for k, v in seq_start.items()}, origin,
                          restore=restore and i == 0, patch=patch if i == 0 else None, note=note,
                          session=sid, step=i)
                for i, (inputs, clock) in enumerate(steps)]
