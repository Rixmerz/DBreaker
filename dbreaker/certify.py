"""Certification: fresh probes (holdout) against the original, the IR and PL/pgSQL.

Probes are generated at certification time, with a new seed, so the inference
engine cannot have seen them. Each probe is executed on the original Oracle
(restored clone + mutation), and its observation is replayed on the IR and on
the generated PL/pgSQL code. The verdict requires a full match of error,
outputs and final state diff.

A match on probes that never reach a behavior proves nothing about it. Every outcome known
from the training observations (success and each error code) must therefore appear in the
holdout: probing continues in extra rounds until it does, and if some outcome is still
missing the verdict is INCOMPLETE, never EQUIVALENT.
"""
from __future__ import annotations

import json
import time
from collections import Counter
from dataclasses import asdict, dataclass, field

import oracledb

from .explore.probes import ProbeGenerator
from .generate.plpgsql import transpile
from .infer.verifier import compare, replay, verify
from .ir import Handler
from .model import Observation
from .sources import open_clone
from .postgres.target import PostgresTarget
from .workspace import Workspace


@dataclass
class Certificate:
    proc: str
    handler_size: int
    training_total: int
    training_passed: int
    holdout_total: int
    holdout_ir_passed: int
    holdout_pg_passed: int
    holdout_paths: int
    new_paths: int
    seed: int
    failures: list[str] = field(default_factory=list)
    seconds: float = 0.0
    outcomes: dict[str, int] = field(default_factory=dict)       # holdout cases per outcome
    untested_outcomes: list[str] = field(default_factory=list)   # known from training, absent from the holdout

    @property
    def verdict(self) -> str:
        ok = (self.training_passed == self.training_total
              and self.holdout_ir_passed == self.holdout_total
              and self.holdout_pg_passed == self.holdout_total)
        if not ok:
            return "NOT EQUIVALENT"
        return "INCOMPLETE" if self.untested_outcomes or not self.holdout_total else "EQUIVALENT"


EXTRA_ROUNDS = 6
MIN_CASES = 3  # per known outcome; extra rounds aim for it, zero cases make the verdict INCOMPLETE


def outcome(o: Observation) -> str:
    return str(o.error["code"]) if o.error else "OK"


def run_holdout(clone, ws: Workspace, proc_name: str, n: int, seed: int,
                log=print, training: list[Observation] = ()) -> list[Observation]:
    proc = ws.proc(proc_name)
    clone.restore_baseline()
    baseline = clone.snapshot(list(proc.tables))
    gen = ProbeGenerator(proc, ws.store(proc_name, "traffic").load(), baseline, seed)
    out = []
    seq_base = 900_000

    known: dict[str, list[Observation]] = {}
    for o in training:
        known.setdefault(outcome(o), []).append(o)

    def probes():
        yield from gen.generate(n)
        for _ in range(EXTRA_ROUNDS):
            got = Counter(outcome(o) for o in out)
            scarce = sorted(k for k in known if got[k] < MIN_CASES)
            if not scarce:
                return
            log(f"  too few cases of: {', '.join(scarce)}; probing further")
            for k in scarce:
                yield from gen.around(known[k], 12)
            yield from gen.generate(max(n // 5, 20))
    for p in probes():
        # Distinct starting values per sequence: this distinguishes which sequence feeds each column.
        seqs = {s: seq_base + 50_000 * i for i, s in enumerate(proc.sequences)}
        seq_base += 1000
        try:
            if p.more:
                out += clone.call_session(proc, p.steps(), seqs, "holdout", restore=True, patch=p.patch,
                                          note=p.note)
            else:
                out.append(clone.call(proc, p.inputs, p.clock, seqs, "holdout", restore=True,
                                      patch=p.patch, note=p.note))
        except Exception as e:  # noqa: BLE001 - the mutation violated a constraint: invalid probe
            clone.conn.rollback()
            log(f"  probe discarded ({p.note}): {str(e).splitlines()[0]}")
    clone.restore_baseline()
    return out


def certify(ws: Workspace, proc_name: str, handler: Handler, n: int = 150, seed: int | None = None,
            log=print) -> Certificate:
    t0 = time.time()
    seed = seed if seed is not None else int(time.time())
    proc = ws.proc(proc_name)
    training = ws.training(proc_name)
    rep = verify(handler, proc, training)
    clone = open_clone()
    try:
        holdout = run_holdout(clone, ws, proc_name, n, seed, log, training)
    finally:
        clone.close()
    ws.store(proc_name, "holdout").write(holdout)
    code = transpile(handler, proc)
    (ws.dir(proc_name) / f"{proc_name}.sql").write_text(code + "\n")
    pg = PostgresTarget()
    try:
        pg.install(proc, code)
        ir_ok = pg_ok = 0
        failures = []
        for o, ir_out in replay(handler, proc, holdout):
            r_ir = compare(o, ir_out)
            r_pg = compare(o, pg.run(proc, o))
            ir_ok += not r_ir
            pg_ok += not r_pg
            if r_ir or r_pg:
                failures.append(o.summary() + "\n    IR: " + ("; ".join(r_ir) or "ok")
                                + "\n    PG: " + ("; ".join(r_pg) or "ok"))
    finally:
        pg.close()
    train_paths = {o.path for o in training}
    cert = Certificate(
        proc=proc_name, handler_size=handler.size, training_total=rep.total, training_passed=rep.passed,
        holdout_total=len(holdout), holdout_ir_passed=ir_ok, holdout_pg_passed=pg_ok,
        holdout_paths=len({o.path for o in holdout}),
        new_paths=len({o.path for o in holdout} - train_paths), seed=seed, failures=failures[:20],
        seconds=round(time.time() - t0, 1), outcomes=dict(Counter(outcome(o) for o in holdout)),
        untested_outcomes=sorted({outcome(o) for o in training} - {outcome(o) for o in holdout}))
    (ws.dir(proc_name) / "certificate.json").write_text(
        json.dumps({**asdict(cert), "verdict": cert.verdict}, indent=2, ensure_ascii=False))
    return cert
