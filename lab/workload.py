"""Simulador del tráfico de producción del laboratorio (la "app").

Recorre días hábiles simulados y llama a los procedimientos como lo haría
la aplicación: pagos durante el día, cálculo de intereses, cierre de mora
nocturno y consultas de riesgo. El estado evoluciona entre llamadas.
Las observaciones resultantes son el corpus de traza pasiva.
"""
from __future__ import annotations

import random
from datetime import date, datetime, timedelta
from decimal import Decimal

from dbreaker.model import Observation
from dbreaker.oracle.clone import OracleClone


def run_traffic(clone: OracleClone, procs: list[str], start: date = date(2026, 1, 5),
                end: date = date(2026, 3, 31), seed: int = 7, per_day: int = 3,
                progress=print) -> list[Observation]:
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    clone.restore_baseline()
    seq_base = 10_000
    out: list[Observation] = []

    def call(p, inputs, clock):
        nonlocal seq_base
        seqs = {s: seq_base for s in info[p].sequences}
        seq_base += 1_000
        o = clone.call(info[p], inputs, clock, seqs, "traffic")
        out.append(o)
        return o

    def cuentas():
        clone.cur.execute("select id, saldo_deuda from cuentas order by id")
        return [(Decimal(i), Decimal(s)) for i, s in clone.cur]

    day = start
    while day <= end:
        if day.weekday() < 6:  # domingo sin atención
            ctas = cuentas()
            for k in range(per_day):
                t = datetime(day.year, day.month, day.day, 9 + 2 * k, rng.randint(0, 59), rng.randint(0, 59))
                if "pr_aplicar_pago" in info:
                    cid, deuda = rng.choice(ctas)
                    r = rng.random()
                    if r < 0.05:
                        cid = Decimal(rng.randint(900, 999))  # cuenta inexistente
                    if r < 0.10 and r >= 0.05:
                        monto = Decimal(rng.choice([0, -100]))
                    elif r < 0.25:
                        monto = (deuda + Decimal(rng.randint(1, 50)) * 1000)  # sobrepago
                    elif r < 0.35:
                        monto = deuda  # pago total
                    else:
                        monto = (deuda * Decimal(rng.uniform(0.02, 0.4))).quantize(Decimal("1"))
                        monto = max(monto, Decimal(1000))
                    call("pr_aplicar_pago", {"p_cuenta_id": cid, "p_monto": monto}, t)
                if "fn_categoria_riesgo" in info:
                    cli = Decimal(rng.randint(1, 22))  # 21 y 22 no existen
                    call("fn_categoria_riesgo", {"p_cliente_id": cli}, t + timedelta(minutes=5))
            if "pr_calcular_interes" in info:
                for cid, _ in rng.sample(ctas, 2):
                    if rng.random() < 0.04:
                        cid = Decimal(rng.randint(900, 999))
                    call("pr_calcular_interes", {"p_cuenta_id": cid},
                         datetime(day.year, day.month, day.day, 18, rng.randint(0, 59)))
            if "pr_evaluar_mora" in info:
                call("pr_evaluar_mora", {}, datetime(day.year, day.month, day.day, 23, 30))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  tráfico hasta {day - timedelta(days=1)}: {len(out)} llamadas")
    return out
