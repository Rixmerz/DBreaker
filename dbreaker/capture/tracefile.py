"""Parser for SQL 10046 traces (level 4/12: binds and waits).

Extracts, in order, every recursive SQL execution attributable to user code
(dep >= 1 and uid != 0), with its binds, rows processed and error.
That is the observable internal behavior of an obfuscated (wrapped) procedure:
wrapping hides the PL/SQL, but not the SQL the engine executes.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal, InvalidOperation

from ..model import SqlEvent

RE_PARSING = re.compile(r"^PARSING IN CURSOR #(\d+) len=(\d+) dep=(\d+) uid=(\d+) oct=(\d+)")
RE_CALL = re.compile(r"^(EXEC|FETCH|PARSE|CLOSE) #(\d+):(.*)$")
RE_BINDS = re.compile(r"^BINDS #(\d+):")
RE_BIND = re.compile(r"^ Bind#(\d+)")
RE_ERROR = re.compile(r"^ERROR #(\d+):err=(\d+)")
RE_KV = re.compile(r"(\w+)=([^,]*)")

# SQL the optimizer/dictionary issues under the user's uid: not business logic.
INTERNAL_MARKERS = ("/* OPT_DYN_SAMP */", "/* DS_SVC */", "/* SQL Analyze", "/* QOSD */")

OCT = {2: "INSERT", 3: "SELECT", 6: "UPDATE", 7: "DELETE", 189: "MERGE", 47: "PLSQL", 44: "COMMIT", 45: "ROLLBACK"}


@dataclass
class _Cursor:
    dep: int
    uid: int
    oct: int
    sql: str
    binds: list = field(default_factory=list)
    current: SqlEvent | None = None


def _bind_value(dty: str | None, raw: str | None):
    if raw is None:
        return None
    if raw.startswith('"') and raw.endswith('"'):
        raw = raw[1:-1]
    if dty == "02":  # NUMBER
        try:
            return Decimal(raw)
        except InvalidOperation:
            return raw
    if dty in ("12", "180"):  # DATE / TIMESTAMP: "M/D/YYYY H:M:S"
        for fmt in ("%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M:%S.%f"):
            try:
                return datetime.strptime(raw.strip(), fmt).replace(microsecond=0)
            except ValueError:
                pass
        return raw
    return raw


def parse_trace(text: str, keep_sys: bool = False) -> list[SqlEvent]:
    cursors: dict[str, _Cursor] = {}
    events: list[SqlEvent] = []
    lines = text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        m = RE_PARSING.match(line)
        if m:
            cid, _, dep, uid, oct_ = m.groups()
            sql_lines = []
            i += 1
            while i < n and lines[i] != "END OF STMT":
                sql_lines.append(lines[i])
                i += 1
            cursors[cid] = _Cursor(int(dep), int(uid), int(oct_), " ".join(s.strip() for s in sql_lines).strip())
            i += 1
            continue
        m = RE_BINDS.match(line)
        if m:
            cid = m.group(1)
            binds: list = []
            i += 1
            dty = None
            raw = None
            in_bind = False
            while i < n and (lines[i].startswith(" ") or lines[i] == ""):
                bl = lines[i]
                if RE_BIND.match(bl):
                    if in_bind:
                        binds.append(_bind_value(dty, raw))
                    in_bind, dty, raw = True, None, None
                elif "oacdty=" in bl:
                    dty = bl.split("oacdty=")[1].split()[0]
                elif bl.strip().startswith("value="):
                    raw = bl.strip()[len("value="):]
                i += 1
            if in_bind:
                binds.append(_bind_value(dty, raw))
            if cid in cursors:
                cursors[cid].binds = binds
            continue
        m = RE_CALL.match(line)
        if m:
            kind, cid, rest = m.groups()
            cur = cursors.get(cid)
            if cur is not None:
                kv = dict(RE_KV.findall(rest))
                relevant = cur.dep >= 1 and (keep_sys or (
                    cur.uid != 0 and not any(mk in cur.sql for mk in INTERNAL_MARKERS)))
                if kind == "EXEC" and relevant:
                    ev = SqlEvent(dep=cur.dep, op=OCT.get(cur.oct, f"OCT{cur.oct}"), sql=cur.sql,
                                  binds=list(cur.binds), rows=int(kv.get("r", 0)))
                    events.append(ev)
                    cur.current = ev
                elif kind == "FETCH" and relevant and cur.current is not None:
                    if cur.current.op == "SELECT":
                        cur.current.rows += int(kv.get("r", 0))
                elif kind == "CLOSE":
                    cur.current = None
            i += 1
            continue
        m = RE_ERROR.match(line)
        if m:
            cur = cursors.get(m.group(1))
            if cur is not None and cur.current is not None:
                cur.current.error = -int(m.group(2))
            i += 1
            continue
        i += 1
    return events


def tables_touched(events: list[SqlEvent]) -> dict[str, set[str]]:
    """{table: {ops}} from the observed SQL (to decide which state to capture)."""
    out: dict[str, set[str]] = {}
    for e in events:
        s = e.sql.upper()
        for kw in (r"\bFROM\s+(?:\w+\.)?(\w+)", r"\bUPDATE\s+(?:\w+\.)?(\w+)",
                   r"\bINTO\s+(?:\w+\.)?(\w+)", r"\bJOIN\s+(?:\w+\.)?(\w+)"):
            for t in re.findall(kw, s):
                out.setdefault(t.lower(), set()).add(e.op)
    return out


_PLACEHOLDER = re.compile(r":(\w+)")
_EQ = re.compile(r"(?<![<>!])\b(?:\w+\.)?(\w+)\s*=\s*:(\w+)")


def bounding_predicates(events: list[SqlEvent], table: str) -> list[dict] | None:
    """Rows of ``table`` that the traced SQL can have read, as equality filters.

    Returns a list of {column: value} filters (a row is needed if it matches any of them),
    or None when some statement on the table cannot be bounded safely (no WHERE, OR,
    subqueries, non-equality predicates only), in which case the whole table is needed.
    """
    out: list[dict] = []
    t = table.upper()
    for e in events:
        sql = e.sql.upper()
        if e.op == "INSERT" or not re.search(rf"\b{t}\b", sql):
            continue
        if not re.search(rf"\b(FROM|UPDATE)\s+(\w+\.)?{t}\b", sql):
            return None  # the table is read some other way (JOIN, subquery): take it whole
        if sql.count(" WHERE ") != 1 or " OR " in sql or "(SELECT" in sql.replace(" ", ""):
            return None
        if " JOIN " in sql or re.search(r"\bFROM\s+[\w.]+(\s+\w+)?\s*,", sql):
            return None  # joins: rows read cannot be bounded by this table's own predicates
        binds = dict(zip([m.group(1) for m in _PLACEHOLDER.finditer(e.sql)], e.binds))
        where = re.split(r"\b(ORDER BY|GROUP BY|FOR UPDATE)\b", sql.split(" WHERE ", 1)[1])[0]
        eqs = {col.lower(): binds[ph] for col, ph in _EQ.findall(where) if ph in binds}
        if not eqs:
            return None
        out.append(eqs)
    return out
