"""Real calls: replay a log of production calls on the clone, and harvest such a log from
the application's own 10046 traces.

Call log format (JSON Lines), one call per line::

    {"proc": "pr_apply_payment", "inputs": {"p_account_id": 101, "p_amount": 1500.5},
     "clock": "2026-03-01T10:15:00", "session": "app-42"}

- ``proc`` routine name (``pkg.proc`` for packaged routines);
- ``inputs`` IN parameters by name (missing ones are NULL); dates as ISO strings;
- ``clock`` the SYSDATE / now() the call saw (optional: defaults to the previous call's);
- ``session`` optional: consecutive calls with the same session id run in one database
  session (package state carries over), otherwise each call starts a fresh session.

By default the calls replay in order from the baseline and the state evolves as in
production; ``independent=True`` restores the baseline before every call instead.
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Iterable

from .model import Observation, ProcInfo


def _value(v, data_type: str | None):
    if v is None:
        return None
    if data_type in ("NUMBER", "INTEGER") and not isinstance(v, bool):
        return Decimal(str(v))
    if data_type in ("DATE", "TIMESTAMP") and isinstance(v, str):
        return datetime.fromisoformat(v)
    return v


def load_calls(path: str | Path) -> list[dict]:
    calls = []
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            c = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"{path}:{n}: invalid JSON ({e})") from None
        if "proc" not in c:
            raise ValueError(f"{path}:{n}: missing 'proc'")
        calls.append(c)
    return calls


def replay_calls(clone, calls: list[dict], procs: dict[str, ProcInfo], independent: bool = False,
                 seq_base: int = 100_000, log=print) -> list[Observation]:
    """Run the call log on the clone and return one observation per call."""
    out: list[Observation] = []
    clone.restore_baseline()
    clock = datetime(2026, 1, 1, 12, 0, 0)
    steps: dict[str, int] = {}
    last_session = None
    for i, c in enumerate(calls):
        info = procs.get(c["proc"])
        if info is None:
            continue
        types = {a.name: a.data_type for a in info.signature.args}
        unknown = set(c.get("inputs", {})) - set(types)
        if unknown:
            raise ValueError(f"call #{i + 1}: {c['proc']} has no parameter(s) {sorted(unknown)}")
        inputs = {a.name: _value(c.get("inputs", {}).get(a.name), a.data_type) for a in info.signature.inputs}
        if c.get("clock"):
            clock = datetime.fromisoformat(c["clock"]).replace(microsecond=0, tzinfo=None)
        sid = c.get("session")
        step = 0
        if sid is not None and sid == last_session:
            step = steps.get(sid, 0) + 1
        steps[sid] = step
        last_session = sid
        seqs = {s: seq_base + 1000 * i + 50_000_000 * k for k, s in enumerate(info.sequences)}
        o = clone.call(info, inputs, clock, seqs, "traffic", restore=independent and step == 0,
                       session=f"log:{sid}" if sid is not None else None, step=step,
                       note=c.get("note", ""))
        out.append(o)
        if (i + 1) % 200 == 0:
            log(f"  replayed {i + 1}/{len(calls)} calls")
    return out


# ------------------------------------------------------------------ harvest
_TS = re.compile(r"^\*\*\* (\d{4}-\d{2}-\d{2})[T ](\d{2}:\d{2}:\d{2})")
_CALL = re.compile(r"^\s*begin\s+([\w$#.\"]+)\s*\((.*)\)\s*;\s*end\s*;?\s*$", re.I | re.S)


def _split_args(s: str) -> list[str]:
    out, depth, cur, q = [], 0, "", False
    for ch in s:
        if ch == "'" :
            q = not q
        if not q and ch == "(":
            depth += 1
        if not q and ch == ")":
            depth -= 1
        if not q and depth == 0 and ch == ",":
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def harvest_calls(trace_texts: Iterable[str], procs: dict[str, ProcInfo],
                  lost: list[str] | None = None) -> list[dict]:
    """Top-level PL/SQL calls (dep=0 ``begin proc(...); end;``) with their bind values.

    Positional (``proc(:1, :2)``) and named (``proc(p_x => :1)``) notations are supported;
    literal arguments are kept as literals. OUT arguments are ignored. Only routines in
    ``procs`` are harvested; the clock comes from the trace's ``***`` timestamps.

    When tracing starts in a session that already had the cursor open, Oracle never writes
    its SQL text, so those executions cannot be identified. They are not guessed: each one
    is appended to ``lost`` (if given) so that the caller can report them.
    """
    from .capture.tracefile import RE_BINDS, RE_BIND, RE_CALL as RE_DBCALL, RE_PARSING, _bind_value

    by_name = {n.lower(): p for n, p in procs.items()}
    calls = []
    for text in trace_texts:
        lines = text.splitlines()
        clock = None
        cursors: dict[str, str] = {}
        seen: set[str] = set()  # every cursor whose text is in the trace
        binds: dict[str, list] = {}
        i = 0
        while i < len(lines):
            line = lines[i]
            m = _TS.match(line)
            if m:
                clock = f"{m.group(1)}T{m.group(2)}"
            m = RE_PARSING.match(line)
            if m:
                cid, _, dep = m.group(1), m.group(2), int(m.group(3))
                seen.add(cid)
                sql = []
                i += 1
                while i < len(lines) and lines[i] != "END OF STMT":
                    sql.append(lines[i])
                    i += 1
                if dep == 0:
                    cursors[cid] = " ".join(sql)
                i += 1
                continue
            m = RE_BINDS.match(line)
            if m and m.group(1) in cursors:
                cid = m.group(1)
                vals, dty, raw, inb = [], None, None, False
                i += 1
                while i < len(lines) and (lines[i].startswith(" ") or lines[i] == ""):
                    bl = lines[i]
                    if RE_BIND.match(bl):
                        if inb:
                            vals.append(_bind_value(dty, raw))
                        inb, dty, raw = True, None, None
                    elif "oacdty=" in bl:
                        dty = bl.split("oacdty=")[1].split()[0]
                    elif bl.strip().startswith("value="):
                        raw = bl.strip()[len("value="):]
                    i += 1
                if inb:
                    vals.append(_bind_value(dty, raw))
                binds[cid] = vals
                continue
            m = RE_DBCALL.match(line)
            if m and m.group(1) == "EXEC" and m.group(2) not in seen and "dep=0," in m.group(3) and lost is not None:
                lost.append(line)
            if m and m.group(1) == "EXEC" and m.group(2) in cursors:
                cid = m.group(2)
                call = _CALL.match(cursors[cid])
                if call:
                    name = call.group(1).replace('"', "").lower()
                    name = name.split(".", 1)[1] if name.count(".") == 2 else name  # drop schema
                    if name not in by_name and "." in name and name.split(".", 1)[1] in by_name:
                        name = name.split(".", 1)[1]
                    info = by_name.get(name)
                    if info:
                        rec = _map_args(info, _split_args(call.group(2)), binds.get(cid, []))
                        if rec is not None:
                            calls.append({"proc": info.name, "inputs": rec, "clock": clock})
            i += 1
    return calls


def _map_args(info: ProcInfo, args: list[str], bind_vals: list) -> dict | None:
    names = [a.name for a in info.signature.args]
    ins = {a.name for a in info.signature.inputs}
    bi = iter(bind_vals)
    out: dict = {}
    for pos, a in enumerate(args):
        if "=>" in a:
            pname, expr = (x.strip() for x in a.split("=>", 1))
            pname = pname.lower()
        else:
            if pos >= len(names):
                return None
            pname, expr = names[pos], a
        if expr.startswith(":"):
            v = next(bi, None)
        elif expr.upper() == "NULL":
            v = None
        elif expr.startswith("'"):
            v = expr[1:-1].replace("''", "'")
        else:
            try:
                v = Decimal(expr)
            except Exception:  # noqa: BLE001 - expressions are not replayable literals
                return None
        if pname in ins:
            out[pname] = str(v) if isinstance(v, Decimal) else (v.isoformat() if isinstance(v, datetime) else v)
    return out
