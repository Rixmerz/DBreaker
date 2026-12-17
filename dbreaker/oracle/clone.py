"""Controlador del clon Oracle: aquí ocurre todo el trabajo privilegiado.

- Reloj congelado con FIXED_DATE (SYSDATE determinista).
- Secuencias reiniciadas a valores conocidos antes de cada llamada.
- Restauración a una línea base copiando tablas (modo degradado: no requiere
  Flashback Database ni snapshots de PDB, que son de Enterprise/pago).
- Cada llamada se ejecuta con traza 10046 nivel 12 y snapshot antes/después.
"""
from __future__ import annotations

import os
import uuid
from datetime import datetime
from decimal import Decimal

import oracledb

from ..capture.tracefile import parse_trace, tables_touched
from ..model import Observation, ProcInfo, Table, diff_tables
from ..values import norm
from . import catalog
from .conn import connect, error_of

oracledb.defaults.fetch_decimals = True

PY_TYPES = {"NUMBER": Decimal, "VARCHAR2": str, "CHAR": str, "DATE": datetime}


class OracleClone:
    def __init__(self, conn=None):
        self.conn = conn or connect()
        self.cur = self.conn.cursor()
        # Sin caché de cursores: PL/SQL re-parsea cada sentencia y cada archivo
        # de traza (uno por llamada) queda autocontenido con su PARSING IN CURSOR.
        self.cur.execute("alter session set session_cached_cursors = 0")
        # Capacidades según versión: se degradan solas si la vía preferida no existe.
        self.version = self.conn.version
        self.trace_mode = os.environ.get("DBK_TRACE_READER", "view")   # view | bfile
        self.seq_mode = os.environ.get("DBK_SEQ_RESET", "restart")     # restart | increment
        self._trace_dir: str | None = None
        self.tables = catalog.all_tables(self.conn)
        self._tinfo: dict[str, Table] = {}
        self._seq_cursor: dict[str, int] = {}

    def close(self):
        try:
            self.cur.execute("alter system set fixed_date=NONE")
        finally:
            self.conn.close()

    # ------------------------------------------------------------- catálogo
    def proc(self, name: str) -> ProcInfo:
        return catalog.proc_info(self.conn, name)

    def table(self, name: str) -> Table:
        if name not in self._tinfo:
            self._tinfo[name] = catalog.table_info(self.conn, name)
        return self._tinfo[name]

    # ------------------------------------------------------------ línea base
    def save_baseline(self) -> None:
        for t in self.tables:
            self.cur.execute(f"select count(*) from user_tables where table_name = upper('dbk$bl_{t}')")
            if self.cur.fetchone()[0]:
                self.cur.execute(f"drop table dbk$bl_{t} purge")
            self.cur.execute(f"create table dbk$bl_{t} as select * from {t}")
        self.conn.commit()

    def has_baseline(self) -> bool:
        self.cur.execute("select count(*) from user_tables where table_name like 'DBK$BL\\_%' escape '\\'")
        return self.cur.fetchone()[0] > 0

    def restore_baseline(self) -> None:
        for t in reversed(self.tables):
            self.cur.execute(f"delete from {t}")
        for t in self.tables:
            self.cur.execute(f"insert into {t} select * from dbk$bl_{t}")
        self.conn.commit()

    def snapshot(self, tables) -> dict[str, list[dict]]:
        out = {}
        for t in tables:
            info = self.table(t)
            self.cur.execute(f"select {', '.join(info.colnames)} from {t}")
            out[t] = [{c: norm(v) for c, v in zip(info.colnames, row)} for row in self.cur]
        return out

    def apply_patch(self, patch: list[dict]) -> None:
        """Mutaciones de estado para sondas: set / insert / delete por clave."""
        for p in patch:
            t = self.table(p["table"])
            if "insert" in p:
                cols = list(p["insert"])
                self.cur.execute(f"insert into {t.name} ({', '.join(cols)}) values "
                                 f"({', '.join(':' + str(i + 1) for i in range(len(cols)))})",
                                 [p["insert"][c] for c in cols])
            elif "delete" in p:
                where = " and ".join(f"{k} = :{k}" for k in p["delete"])
                self.cur.execute(f"delete from {t.name} where {where}", p["delete"])
            else:
                sets = ", ".join(f"{c} = :s_{c}" for c in p["set"])
                where = " and ".join(f"{k} = :k_{k}" for k in p["key"])
                binds = {f"s_{c}": v for c, v in p["set"].items()}
                binds.update({f"k_{k}": v for k, v in p["key"].items()})
                self.cur.execute(f"update {t.name} set {sets} where {where}", binds)
        self.conn.commit()

    # ---------------------------------------------------------- determinismo
    def set_clock(self, clock: datetime) -> None:
        self.cur.execute(f"alter system set fixed_date='{clock.strftime('%Y-%m-%d-%H:%M:%S')}'")

    def set_sequences(self, seq_start: dict[str, int]) -> None:
        for s, v in seq_start.items():
            if self.seq_mode == "restart":
                try:
                    self.cur.execute(f"alter sequence {s} restart start with {int(v)}")
                    continue
                except oracledb.DatabaseError:
                    self.seq_mode = "increment"  # versiones < 18c
            self._seq_increment_reset(s, int(v))

    def _seq_increment_reset(self, seq: str, target: int) -> None:
        """Reinicio portable (cualquier versión): mover la secuencia con INCREMENT BY.

        Deja la secuencia de modo que el próximo NEXTVAL devuelva `target`."""
        self.cur.execute(f"select {seq}.nextval from dual")
        cur_val = int(self.cur.fetchone()[0])
        delta = (target - 1) - cur_val
        if delta != 0:
            self.cur.execute(f"select min_value from user_sequences where sequence_name = upper(:s)", s=seq)
            min_value = int(self.cur.fetchone()[0])
            if target - 1 < min_value:
                self.cur.execute(f"alter sequence {seq} minvalue {target - 1}")
            self.cur.execute(f"alter sequence {seq} increment by {delta}")
            self.cur.execute(f"select {seq}.nextval from dual")
            self.cur.execute(f"alter sequence {seq} increment by 1")

    # ----------------------------------------------------------------- traza
    def _trace_on(self, tag: str) -> None:
        self.cur.execute(f"alter session set tracefile_identifier='{tag}'")
        self.cur.execute("alter session set events '10046 trace name context forever, level 12'")

    def _trace_off_and_read(self) -> str:
        self.cur.execute("alter session set events '10046 trace name context off'")
        self.cur.execute("select value from v$diag_info where name = 'Default Trace File'")
        path = self.cur.fetchone()[0]
        if self.trace_mode == "view":
            try:
                self.cur.execute("select payload from v$diag_trace_file_contents "
                                 "where trace_filename = :f order by line_number", f=os.path.basename(path))
                return "".join(r[0] or "" for r in self.cur)
            except oracledb.DatabaseError:
                self.trace_mode = "bfile"  # versiones < 12.2
        return self._read_trace_bfile(path)

    def _read_trace_bfile(self, path: str) -> str:
        """Lectura portable del archivo de traza con BFILE (requiere CREATE ANY DIRECTORY)."""
        directory = os.path.dirname(path)
        if self._trace_dir != directory:
            self.cur.execute(f"create or replace directory dbk_trace as '{directory}'")
            self._trace_dir = directory
        out = self.cur.var(oracledb.DB_TYPE_CLOB)
        self.cur.execute("""
            declare
              b bfile := bfilename('DBK_TRACE', :f);
              c clob; d integer := 1; s integer := 1; l integer := 0; w integer;
            begin
              dbms_lob.createtemporary(c, true);
              dbms_lob.fileopen(b);
              dbms_lob.loadclobfromfile(c, b, dbms_lob.lobmaxsize, d, s, 0, l, w);
              dbms_lob.fileclose(b);
              :out := c;
            end;""", f=os.path.basename(path), out=out)
        lob = out.getvalue()
        return lob.read() if lob is not None else ""

    # ----------------------------------------------------------------- llamada
    def _invoke(self, proc: ProcInfo, inputs: dict):
        sig = proc.signature
        args, outvars = [], {}
        for a in sig.args:
            if a.mode == "IN":
                args.append(inputs.get(a.name))
            else:
                v = self.cur.var(PY_TYPES.get(a.data_type, str))
                if a.mode == "IN/OUT":
                    v.setvalue(0, inputs.get(a.name))
                outvars[a.name] = v
                args.append(v)
        if sig.kind == "FUNCTION":
            ret = self.cur.callfunc(sig.name, PY_TYPES.get(sig.return_type, str), args)
            outs = {"return": norm(ret)}
        else:
            self.cur.callproc(sig.name, args)
            outs = {}
        outs.update({k: norm(v.getvalue()) for k, v in outvars.items()})
        return outs

    def call(self, proc: ProcInfo, inputs: dict, clock: datetime, seq_start: dict[str, int],
             origin: str, *, restore: bool = False, patch: list[dict] | None = None,
             note: str = "") -> Observation:
        if restore:
            self.restore_baseline()
        if patch:
            self.apply_patch(patch)
        self.set_clock(clock)
        self.set_sequences(seq_start)
        deps = list(proc.tables)
        before = self.snapshot(deps)
        tag = "dbk_" + uuid.uuid4().hex[:10]
        self._trace_on(tag)
        outputs, error = None, None
        try:
            outputs = self._invoke(proc, inputs)
        except oracledb.DatabaseError as e:
            error = error_of(e)
        trace_text = self._trace_off_and_read()
        after = self.snapshot(deps)
        self.conn.commit()
        events = parse_trace(trace_text)
        touched = tables_touched(events)
        # El estado previo que importa: tablas leídas o modificadas in situ
        # (las que solo reciben INSERT no hace falta copiarlas).
        needed = [t for t in deps if t in touched and touched[t] - {"INSERT"}]
        return Observation(
            id=uuid.uuid4().hex[:8], proc=proc.name, origin=origin, clock=clock,
            seq_start=dict(seq_start), inputs={k: norm(v) for k, v in inputs.items()},
            outputs=outputs, error=error, pre_state={t: before[t] for t in needed},
            diff=diff_tables(proc.tables, before, after), trace=events, note=note,
        )
