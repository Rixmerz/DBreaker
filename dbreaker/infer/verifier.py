"""Replay verifier: does the handler explain every observation?

For each observation, its prior state is loaded into the in-memory database,
the clock and sequences are fixed, the handler is executed, and the following
are compared: error (code and message), outputs, and final state diff.
"""
from __future__ import annotations

import traceback
from dataclasses import dataclass, field

from ..ir import AppError, Handler, InMemoryDB, IRError, instantiate
from ..model import Observation, ProcInfo, canon_diff
from ..values import canon, show


@dataclass
class Outcome:
    outputs: dict | None
    error: dict | None
    diff: dict
    crash: str | None = None


@dataclass
class Mismatch:
    obs: Observation
    got: Outcome
    reasons: list[str] = field(default_factory=list)

    def explain(self) -> str:
        return f"{self.obs.summary()}\n    " + "\n    ".join(self.reasons)


@dataclass
class Report:
    total: int
    passed: int
    mismatches: list[Mismatch]

    @property
    def ok(self) -> bool:
        return self.passed == self.total


def first_line(msg: str) -> str:
    return (msg or "").strip().splitlines()[0] if msg else ""


def coerce_arg(data_type: str | None, v):
    """Conversion applied at the routine's boundary (e.g. an INTEGER parameter rounds 4.91 to 5)."""
    if data_type == "INTEGER" and v is not None and not isinstance(v, bool):
        from decimal import ROUND_HALF_UP, Decimal
        return Decimal(v).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    return v


def run(h: Handler, proc: ProcInfo, obs: Observation, session: dict | None = None) -> Outcome:
    """Replay one observation. ``session`` carries package state between the steps of
    one database session (it is not rolled back on error, as in Oracle)."""
    db = InMemoryDB(proc.tables, obs.pre_state, obs.clock, obs.seq_start,
                    session=session if session is not None else {})
    fn = instantiate(h)
    types = {a.name: a.data_type for a in proc.signature.args}
    args = {p: coerce_arg(types.get(p), obs.inputs.get(p)) for p in h.params}
    try:
        res = fn(db, **args)
    except AppError as e:
        db.rollback()  # autonomous writes survive the rollback and stay in the diff
        return Outcome(None, {"code": e.code, "message": e.message}, db.diff())
    except ZeroDivisionError:
        db.rollback()
        return Outcome(None, {"code": -1476, "message": "divisor is equal to zero"}, db.diff())
    except IRError as e:
        return Outcome(None, None, {}, crash=f"invalid IR usage: {e}")
    except RecursionError:
        return Outcome(None, None, {}, crash="infinite recursion")
    except Exception as e:  # noqa: BLE001 - any candidate failure is a counterexample
        tb = traceback.extract_tb(e.__traceback__)
        line = next((f.lineno for f in reversed(tb) if f.filename == "<handler>"), "?")
        return Outcome(None, None, {}, crash=f"{type(e).__name__} at line {line}: {e}")
    if res is not None and not isinstance(res, dict):
        return Outcome(None, None, {}, crash="handler must return a dict or None")
    return Outcome({k.lower(): v for k, v in (res or {}).items()}, None, db.diff())


def compare(obs: Observation, got: Outcome, check_message: bool = True) -> list[str]:
    reasons: list[str] = []
    if got.crash:
        return [f"handler crashed: {got.crash}"]
    exp_err, got_err = obs.error, got.error
    if exp_err or got_err:
        if not exp_err:
            return [f"expected success but handler raised {got_err['code']}: {got_err['message']}"]
        if not got_err:
            return [f"expected ERROR {exp_err['code']}: {first_line(exp_err['message'])} "
                    f"but handler finished without error"]
        if exp_err["code"] != got_err["code"]:
            reasons.append(f"expected error code {exp_err['code']}, got {got_err['code']}")
        elif check_message and -20999 <= exp_err["code"] <= -20000 and first_line(exp_err["message"]) != first_line(got_err["message"]):
            reasons.append(f"expected message {first_line(exp_err['message'])!r}, "
                           f"got {first_line(got_err['message'])!r}")
    else:
        for k, v in (obs.outputs or {}).items():
            g = (got.outputs or {}).get(k, "<missing>")
            if g == "<missing>":
                reasons.append(f"missing output {k} (expected {show(v)})")
            elif canon(g) != canon(v):
                reasons.append(f"output {k}: expected {show(v)}, got {show(g)}")
    # The final state is compared on errors too: a failed call must leave no trace,
    # except for what autonomous transactions committed.
    if canon_diff(obs.diff) != canon_diff(got.diff):
        reasons.append("state diff differs:\n      expected: " + fmt_diff(obs.diff)
                       + "\n      got: " + fmt_diff(got.diff))
    return reasons


def fmt_diff(d: dict) -> str:
    if not d:
        return "(no changes)"
    parts = []
    for t, p in sorted(d.items()):
        for r in p.get("ins", []):
            parts.append(f"INSERT {t} " + ", ".join(f"{k}={show(v)}" for k, v in r.items()))
        for key, ch in p.get("upd", []):
            parts.append(f"UPDATE {t} [{', '.join(show(x) for x in key)}] "
                         + ", ".join(f"{k}={show(v)}" for k, v in ch.items()))
        for key in p.get("del", []):
            parts.append(f"DELETE {t} [{', '.join(show(x) for x in key)}]")
    return "; ".join(parts)


def replay(h: Handler, proc: ProcInfo, observations: list[Observation]):
    """Yield (observation, outcome), carrying package state across the steps of a session."""
    sessions: dict[str, dict] = {}
    for o in observations:
        state = None
        if o.session:
            if o.step == 0 or o.session not in sessions:
                sessions[o.session] = {}
            state = sessions[o.session]
        yield o, run(h, proc, o, state)


def verify(h: Handler, proc: ProcInfo, observations: list[Observation],
           check_message: bool = True) -> Report:
    mism = []
    for o, got in replay(h, proc, observations):
        reasons = compare(o, got, check_message)
        if reasons:
            mism.append(Mismatch(o, got, reasons))
    return Report(len(observations), len(observations) - len(mism), mism)
