"""PostgreSQL as the target: installs the generated code and runs it in shadow mode."""
from __future__ import annotations

import re

import psycopg

from ..config import settings
from ..generate.compat import COMPAT_SQL
from ..generate.plpgsql import PG_TYPE, pg_routine_name, schema_ddl
from ..infer.verifier import Outcome
from ..model import Observation, ProcInfo, diff_tables
from ..values import norm

# PostgreSQL SQLSTATE -> equivalent Oracle code
SQLSTATE_TO_ORA = {
    "23505": -1,       # unique_violation -> ORA-00001
    "23502": -1400,    # not_null_violation -> ORA-01400
    "22001": -12899,   # string_data_right_truncation -> ORA-12899
    "22003": -1438,    # numeric_value_out_of_range -> ORA-01438
    "22012": -1476,    # division_by_zero -> ORA-01476
    "P0002": -1403,    # no_data_found
    "P0003": -1422,    # too_many_rows
}


class PostgresTarget:
    def __init__(self, dsn: str | None = None, schema: str = "mig"):
        self.dsn = dsn or settings.pg_dsn
        self.conn = psycopg.connect(self.dsn, autocommit=False)
        self.schema = schema

    def close(self):
        self.conn.close()

    def install(self, proc: ProcInfo, code: str) -> None:
        with self.conn.cursor() as cur:
            cur.execute(COMPAT_SQL)
            cur.execute(f"CREATE SCHEMA IF NOT EXISTS {self.schema}")
            for t in proc.tables:
                cur.execute(f"DROP TABLE IF EXISTS {self.schema}.{t} CASCADE")
            cur.execute(schema_ddl(proc, self.schema))
            cur.execute(code)
        self.conn.commit()

    def _error(self, e: psycopg.Error) -> dict:
        d = e.diag
        hint = d.message_hint or ""
        if d.sqlstate == "P0001" and hint.startswith("ora:"):
            return {"code": int(hint[4:]), "message": d.message_primary or ""}
        m = re.match(r"ORA-(\d{5}): ?(.*)", d.message_primary or "", re.S)
        if d.sqlstate == "P0001" and m:  # common convention: RAISE EXCEPTION 'ORA-20001: ...'
            return {"code": -int(m.group(1)), "message": m.group(2)}
        code = SQLSTATE_TO_ORA.get(d.sqlstate or "", -99999)
        return {"code": code, "message": f"[{d.sqlstate}] {d.message_primary}"}

    def run(self, proc: ProcInfo, obs: Observation) -> Outcome:
        sig = proc.signature
        s = self.schema
        cur = self.conn.cursor()
        try:
            cur.execute("SELECT set_config('dbreaker.fixed_date', %s, true)", [obs.clock.isoformat(sep=" ")])
            cur.execute("SELECT set_config('dbreaker.autonomous_dsn', %s, true)", [self.dsn])
            if obs.session is None or obs.step == 0:
                cur.execute("SELECT compat.pkg_reset()")  # a fresh database session
            # DELETE rather than TRUNCATE: an autonomous write (another session) must not block.
            for t in proc.tables:
                cur.execute(f"DELETE FROM {s}.{t}")
            for t, rows in obs.pre_state.items():
                info = proc.tables[t]
                if rows:
                    cols = info.colnames
                    cur.executemany(
                        f"INSERT INTO {s}.{t} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))})",
                        [[r.get(c) for c in cols] for r in rows])
            for q, v in obs.seq_start.items():
                cur.execute("SELECT setval(%s, %s, false)", [f"{s}.{q}", int(v)])
            before = self._snapshot(cur, proc)
            cur.execute("SAVEPOINT call")
            args = [obs.inputs.get(a.name) for a in sig.args if a.mode in ("IN", "IN/OUT")]
            outputs, error = None, None
            try:
                if sig.kind == "FUNCTION":
                    ins = [a for a in sig.args if a.mode in ("IN", "IN/OUT")]
                    ph = ", ".join(f"%s::{PG_TYPE.get(a.data_type, 'text')}" for a in ins)
                    cur.execute(f"SELECT {s}.{pg_routine_name(sig.name)}({ph})", args)
                    outputs = {"return": norm(cur.fetchone()[0])}
                else:
                    ph, vals = [], []
                    for a in sig.args:
                        if a.mode == "OUT":
                            ph.append("NULL")
                        else:
                            ph.append(f"%s::{PG_TYPE.get(a.data_type, 'text')}")
                            vals.append(obs.inputs.get(a.name))
                    cur.execute(f"CALL {s}.{pg_routine_name(sig.name)}({', '.join(ph)})", vals)
                    outs = [a.name for a in sig.args if a.mode in ("OUT", "IN/OUT")]
                    row = cur.fetchone() if outs else None
                    outputs = {n: norm(v) for n, v in zip(outs, row or [])}
            except psycopg.Error as e:
                cur.execute("ROLLBACK TO SAVEPOINT call")
                error = self._error(e)
            after = self._snapshot(cur, proc)
            return Outcome(outputs if error is None else None, error, diff_tables(proc.tables, before, after))
        finally:
            self.conn.rollback()
            # Whatever autonomous transactions committed survives the rollback: clean up.
            for t in proc.tables:
                cur.execute(f"DELETE FROM {s}.{t}")
            self.conn.commit()
            cur.close()

    def _snapshot(self, cur, proc: ProcInfo) -> dict:
        out = {}
        for t, info in proc.tables.items():
            cur.execute(f"SELECT {', '.join(info.colnames)} FROM {self.schema}.{t}")
            out[t] = [{c: norm(v) for c, v in zip(info.colnames, row)} for row in cur.fetchall()]
        return out
