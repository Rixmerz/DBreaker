"""Shared types: catalog (what the data dictionary exposes) and observations."""
from __future__ import annotations

import gzip
import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

from .values import canon, decode, encode, show


# --------------------------------------------------------------------------
# Catalog: observable surface even when the code is obfuscated (wrapped).
# --------------------------------------------------------------------------
@dataclass
class Column:
    name: str
    data_type: str  # NUMBER | VARCHAR2 | CHAR | DATE
    precision: int | None = None
    scale: int | None = None
    length: int | None = None
    nullable: bool = True

    def describe(self) -> str:
        t = self.data_type
        if t == "NUMBER" and self.precision is not None:
            t += f"({self.precision},{self.scale or 0})"
        elif t in ("VARCHAR2", "CHAR") and self.length:
            t += f"({self.length})"
        return f"{self.name} {t}{'' if self.nullable else ' NOT NULL'}"


@dataclass
class Table:
    name: str
    columns: list[Column]
    pk: list[str]

    def col(self, name: str) -> Column:
        for c in self.columns:
            if c.name == name:
                return c
        raise KeyError(f"{self.name}.{name}")

    @property
    def colnames(self) -> list[str]:
        return [c.name for c in self.columns]

    def key(self, row: dict) -> tuple:
        return tuple(canon(row[k]) for k in self.pk)

    def describe(self) -> str:
        cols = ",\n  ".join(c.describe() for c in self.columns)
        return f"TABLE {self.name} (\n  {cols},\n  PRIMARY KEY ({', '.join(self.pk)})\n)"


@dataclass
class Argument:
    name: str
    mode: str  # IN | OUT | IN/OUT
    data_type: str


@dataclass
class Signature:
    name: str
    kind: str  # PROCEDURE | FUNCTION
    args: list[Argument]
    return_type: str | None = None

    @property
    def inputs(self) -> list[Argument]:
        return [a for a in self.args if a.mode in ("IN", "IN/OUT")]

    @property
    def outputs(self) -> list[str]:
        outs = [a.name for a in self.args if a.mode in ("OUT", "IN/OUT")]
        if self.kind == "FUNCTION":
            outs.append("return")
        return outs

    def describe(self) -> str:
        args = ", ".join(f"{a.name} {a.mode} {a.data_type}" for a in self.args)
        s = f"{self.kind} {self.name}({args})"
        if self.kind == "FUNCTION":
            s += f" RETURN {self.return_type}"
        return s


@dataclass
class ProcInfo:
    signature: Signature
    tables: dict[str, Table]
    sequences: list[str]
    wrapped: bool

    @property
    def name(self) -> str:
        return self.signature.name

    def to_json(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_json(d: dict) -> "ProcInfo":
        sig = d["signature"]
        return ProcInfo(
            signature=Signature(
                name=sig["name"], kind=sig["kind"],
                args=[Argument(**a) for a in sig["args"]],
                return_type=sig.get("return_type"),
            ),
            tables={
                k: Table(name=t["name"], columns=[Column(**c) for c in t["columns"]], pk=t["pk"])
                for k, t in d["tables"].items()
            },
            sequences=list(d["sequences"]),
            wrapped=d["wrapped"],
        )


# --------------------------------------------------------------------------
# Observations
# --------------------------------------------------------------------------
@dataclass
class SqlEvent:
    """One recursive SQL execution (dep>=1) attributed to the call."""
    dep: int
    op: str
    sql: str
    binds: list[Any]
    rows: int
    error: int | None = None

    def shape(self) -> str:
        return f"{self.dep}:{self.op}:{self.sql}" + (f":E{self.error}" if self.error else "")


# diff: {table: {"ins": [row], "upd": [[key, {col: new}]], "del": [key]}}
Diff = dict[str, dict[str, list]]


@dataclass
class Observation:
    id: str
    proc: str
    origin: str  # traffic | probe | holdout
    clock: datetime
    seq_start: dict[str, int]
    inputs: dict[str, Any]
    outputs: dict[str, Any] | None
    error: dict | None  # {"code": int, "message": str}
    pre_state: dict[str, list[dict]]
    diff: Diff
    trace: list[SqlEvent] = field(default_factory=list)
    note: str = ""
    # Calls made in the same database session (package state carries over between steps).
    session: str | None = None
    step: int = 0

    @property
    def path(self) -> str:
        """Signature of the execution path according to the trace (source-free coverage).

        It is the set of distinct statements executed (ignoring repetitions,
        so that a cursor-driven batch does not yield a different path for
        each row count) plus the final error code.
        """
        parts = sorted({e.shape() for e in self.trace})
        if self.error:
            parts.append(f"ERR{self.error['code']}")
        return hashlib.sha1("|".join(parts).encode()).hexdigest()[:12]

    def to_json(self) -> dict:
        return {
            "id": self.id, "proc": self.proc, "origin": self.origin,
            "clock": encode(self.clock), "seq_start": self.seq_start,
            "inputs": encode(self.inputs), "outputs": encode(self.outputs),
            "error": self.error, "pre_state": encode(self.pre_state),
            "diff": encode(self.diff),
            "trace": [{**asdict(e), "binds": encode(e.binds)} for e in self.trace],
            "note": self.note, "session": self.session, "step": self.step,
        }

    @staticmethod
    def from_json(d: dict) -> "Observation":
        return Observation(
            id=d["id"], proc=d["proc"], origin=d["origin"], clock=decode(d["clock"]),
            seq_start=d["seq_start"], inputs=decode(d["inputs"]), outputs=decode(d["outputs"]),
            error=d["error"], pre_state=decode(d["pre_state"]), diff=decode(d["diff"]),
            trace=[SqlEvent(**{**e, "binds": decode(e["binds"])}) for e in d["trace"]],
            note=d.get("note", ""), session=d.get("session"), step=d.get("step", 0),
        )

    def summary(self) -> str:
        ins = ", ".join(f"{k}={show(v)}" for k, v in self.inputs.items())
        if self.error:
            res = f"ERROR {self.error['code']}: {self.error['message']}"
        else:
            res = ", ".join(f"{k}={show(v)}" for k, v in (self.outputs or {}).items())
        return f"[{self.id}] {self.proc}({ins}) -> {res}"


class ObservationStore:
    """Compressed JSONL file, one observation per line."""

    def __init__(self, path: Path):
        self.path = Path(path)

    def append(self, obs: Iterable[Observation]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(self.path, "at", encoding="utf-8") as f:
            for o in obs:
                f.write(json.dumps(o.to_json(), ensure_ascii=False) + "\n")

    def load(self) -> list[Observation]:
        if not self.path.exists():
            return []
        with gzip.open(self.path, "rt", encoding="utf-8") as f:
            return [Observation.from_json(json.loads(line)) for line in f if line.strip()]

    def write(self, obs: Iterable[Observation]) -> None:
        if self.path.exists():
            self.path.unlink()
        self.append(obs)


# --------------------------------------------------------------------------
# State diff
# --------------------------------------------------------------------------
def diff_tables(tables: dict[str, Table], before: dict[str, list[dict]],
                after: dict[str, list[dict]]) -> Diff:
    out: Diff = {}
    for name, t in tables.items():
        b = {t.key(r): r for r in before.get(name, [])}
        a = {t.key(r): r for r in after.get(name, [])}
        ins = [a[k] for k in a if k not in b]
        dels = [[b[k][c] for c in t.pk] for k in b if k not in a]
        upd = []
        for k in a:
            if k in b:
                changed = {c: a[k][c] for c in t.colnames if canon(a[k][c]) != canon(b[k][c])}
                if changed:
                    upd.append([[a[k][c] for c in t.pk], changed])
        if ins or upd or dels:
            out[name] = {"ins": ins, "upd": upd, "del": dels}
    return out


def canon_diff(d: Diff) -> dict:
    """Order-independent canonical form for comparing diffs."""
    out = {}
    for t, parts in d.items():
        ins = sorted(tuple(sorted((k, canon(v)) for k, v in r.items())) for r in parts.get("ins", []))
        upd = sorted(
            (tuple(canon(x) for x in key), tuple(sorted((k, canon(v)) for k, v in ch.items())))
            for key, ch in parts.get("upd", [])
        )
        dels = sorted(tuple(canon(x) for x in key) for key in parts.get("del", []))
        if ins or upd or dels:
            out[t] = (tuple(ins), tuple(upd), tuple(dels))
    return out
