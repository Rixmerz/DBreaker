"""Verificador por reproducción: ¿el handler explica cada observación?

Para cada observación se carga su estado previo en la base en memoria, se
fija el reloj y las secuencias, se ejecuta el handler y se comparan:
error (código y mensaje), outputs y diff de estado final.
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


def run(h: Handler, proc: ProcInfo, obs: Observation) -> Outcome:
    db = InMemoryDB(proc.tables, obs.pre_state, obs.clock, obs.seq_start)
    fn = instantiate(h)
    args = {p: obs.inputs.get(p) for p in h.params}
    try:
        res = fn(db, **args)
    except AppError as e:
        db.rollback()
        return Outcome(None, {"code": e.code, "message": e.message}, {})
    except ZeroDivisionError:
        db.rollback()
        return Outcome(None, {"code": -1476, "message": "divisor is equal to zero"}, {})
    except IRError as e:
        return Outcome(None, None, {}, crash=f"uso inválido del IR: {e}")
    except RecursionError:
        return Outcome(None, None, {}, crash="recursión infinita")
    except Exception as e:  # noqa: BLE001 - cualquier fallo del candidato es un contraejemplo
        tb = traceback.extract_tb(e.__traceback__)
        line = next((f.lineno for f in reversed(tb) if f.filename == "<handler>"), "?")
        return Outcome(None, None, {}, crash=f"{type(e).__name__} en línea {line}: {e}")
    if res is not None and not isinstance(res, dict):
        return Outcome(None, None, {}, crash="handler debe devolver un dict o None")
    return Outcome({k.lower(): v for k, v in (res or {}).items()}, None, db.diff())


def compare(obs: Observation, got: Outcome, check_message: bool = True) -> list[str]:
    reasons: list[str] = []
    if got.crash:
        return [f"el handler falló: {got.crash}"]
    exp_err, got_err = obs.error, got.error
    if exp_err or got_err:
        if not exp_err:
            return [f"se esperaba éxito y el handler lanzó {got_err['code']}: {got_err['message']}"]
        if not got_err:
            return [f"se esperaba ERROR {exp_err['code']}: {first_line(exp_err['message'])} "
                    f"y el handler terminó sin error"]
        if exp_err["code"] != got_err["code"]:
            reasons.append(f"código de error esperado {exp_err['code']}, obtenido {got_err['code']}")
        elif check_message and -20999 <= exp_err["code"] <= -20000 and first_line(exp_err["message"]) != first_line(got_err["message"]):
            reasons.append(f"mensaje esperado {first_line(exp_err['message'])!r}, "
                           f"obtenido {first_line(got_err['message'])!r}")
        return reasons
    for k, v in (obs.outputs or {}).items():
        g = (got.outputs or {}).get(k, "<ausente>")
        if g == "<ausente>":
            reasons.append(f"falta el output {k} (esperado {show(v)})")
        elif canon(g) != canon(v):
            reasons.append(f"output {k}: esperado {show(v)}, obtenido {show(g)}")
    if canon_diff(obs.diff) != canon_diff(got.diff):
        reasons.append("diff de estado distinto:\n      esperado: " + fmt_diff(obs.diff)
                       + "\n      obtenido: " + fmt_diff(got.diff))
    return reasons


def fmt_diff(d: dict) -> str:
    if not d:
        return "(sin cambios)"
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


def verify(h: Handler, proc: ProcInfo, observations: list[Observation],
           check_message: bool = True) -> Report:
    mism = []
    for o in observations:
        got = run(h, proc, o)
        reasons = compare(o, got, check_message)
        if reasons:
            mism.append(Mismatch(o, got, reasons))
    return Report(len(observations), len(observations) - len(mism), mism)
