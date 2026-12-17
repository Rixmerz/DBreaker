"""Simulator of the lab's production traffic (the "app").

Walks through simulated business days and calls the procedures the way the
application would: payments during the day, interest calculation, nightly
delinquency close and risk queries. State evolves between calls.
The resulting observations are the passive trace corpus.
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
        if day.weekday() < 6:  # closed on Sundays
            ctas = cuentas()
            for k in range(per_day):
                t = datetime(day.year, day.month, day.day, 9 + 2 * k, rng.randint(0, 59), rng.randint(0, 59))
                if "pr_aplicar_pago" in info:
                    cid, deuda = rng.choice(ctas)
                    r = rng.random()
                    if r < 0.05:
                        cid = Decimal(rng.randint(900, 999))  # nonexistent account
                    if r < 0.10 and r >= 0.05:
                        monto = Decimal(rng.choice([0, -100]))
                    elif r < 0.25:
                        monto = (deuda + Decimal(rng.randint(1, 50)) * 1000)  # overpayment
                    elif r < 0.35:
                        monto = deuda  # full payment
                    else:
                        monto = (deuda * Decimal(rng.uniform(0.02, 0.4))).quantize(Decimal("1"))
                        monto = max(monto, Decimal(1000))
                    call("pr_aplicar_pago", {"p_cuenta_id": cid, "p_monto": monto}, t)
                if "fn_categoria_riesgo" in info:
                    cli = Decimal(rng.randint(1, 22))  # 21 and 22 do not exist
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
            progress(f"  traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


MOTIVOS = ["error de digitacion", "cliente desconoce cargo", "fraude reportado", "duplicada",
           "dup", "x", "", None, "solicitud del cliente via sucursal"]


def run_traffic_v2(clone: OracleClone, procs: list[str], start: date = date(2026, 1, 5),
                   end: date = date(2026, 3, 31), seed: int = 11, progress=print) -> list[Observation]:
    """Online banking: transfers every day (Sundays included) and reversals."""
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    clone.restore_baseline()
    seq_base = 20_000
    out: list[Observation] = []

    def call(p, inputs, clock):
        nonlocal seq_base
        seqs = {s: seq_base for s in info[p].sequences}
        seq_base += 1_000
        o = clone.call(info[p], inputs, clock, seqs, "traffic")
        out.append(o)
        return o

    clone.cur.execute("select id from cuentas order by id")
    ctas = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        for _ in range(rng.choice([2, 3, 3, 4])):
            t = datetime(day.year, day.month, day.day, rng.randint(7, 22), rng.randint(0, 59), rng.randint(0, 59))
            if "pr_transferir" in info:
                o, d = rng.sample(ctas, 2)
                r = rng.random()
                if r < 0.04:
                    d = o
                elif r < 0.07:
                    d = Decimal(rng.randint(900, 950))
                monto = Decimal(rng.choice([15000, 40000, 99990, 250000, 499999, 500000, 820000,
                                            1000000, 1500000, 2100000]))
                if rng.random() < 0.04:
                    monto = Decimal(rng.choice([0, -5000]))
                call("pr_transferir", {"p_origen": o, "p_destino": d, "p_monto": monto}, t)
        if "pr_reversar_transferencia" in info and rng.random() < 0.8:
            clone.cur.execute("select id from transferencias order by id")
            ids = [Decimal(r[0]) for r in clone.cur]
            pid = rng.choice(ids[-6:]) if rng.random() < 0.7 else rng.choice(ids + [Decimal(99999)])
            t = datetime(day.year, day.month, day.day, rng.randint(8, 20), rng.randint(0, 59))
            call("pr_reversar_transferencia", {"p_id": pid, "p_motivo": rng.choice(MOTIVOS)}, t)
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  traffic v2 up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


def run_traffic_v3(clone: OracleClone, procs: list[str], start: date = date(2026, 1, 5),
                   end: date = date(2026, 3, 31), seed: int = 23, progress=print) -> list[Observation]:
    """Teller windows: each window is one database session with several withdrawals."""
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    clone.restore_baseline()
    seq_base = 30_000
    out: list[Observation] = []
    clone.cur.execute("select id from cuentas order by id")
    ctas = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        if day.weekday() < 5 and "pkg_caja.retirar" in info:
            for _ in range(rng.choice([1, 2, 2, 3])):
                t0 = datetime(day.year, day.month, day.day, rng.randint(9, 16), rng.randint(0, 59))
                steps = []
                cta = rng.choice(ctas)
                for k in range(rng.choice([1, 2, 3, 3, 4, 5, 6])):
                    if rng.random() < 0.3:
                        cta = rng.choice(ctas + [Decimal(rng.randint(900, 950))])
                    monto = Decimal(rng.choice([10000, 20000, 50000, 80000, 100000, 150000, 200000]))
                    if rng.random() < 0.04:
                        monto = Decimal(rng.choice([0, -1000]))
                    steps.append(({"p_cuenta_id": cta, "p_monto": monto}, t0 + timedelta(minutes=4 * k)))
                seqs = {s: seq_base + 50_000 * i for i, s in enumerate(info["pkg_caja.retirar"].sequences)}
                seq_base += 1_000
                out += clone.call_session(info["pkg_caja.retirar"], steps, seqs, "traffic")
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  v3 traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


def run_traffic_pg(clone, procs: list[str], start: date = date(2026, 1, 5),
                   end: date = date(2026, 3, 31), seed: int = 31, progress=print) -> list[Observation]:
    """Point of sale on the legacy PostgreSQL system (source engine)."""
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    clone.restore_baseline()
    seq_base = 40_000
    out: list[Observation] = []
    day = start
    while day <= end:
        for _ in range(rng.choice([3, 4, 5, 6])):
            t = datetime(day.year, day.month, day.day, rng.randint(9, 20), rng.randint(0, 59))
            cli = Decimal(rng.randint(1, 32))              # 31-32 do not exist
            prod = Decimal(rng.randint(1, 42))             # 41-42 do not exist
            qty = Decimal(rng.choice([1, 1, 2, 3, 5, 8, 10, 12, 20, 50, 60, 200, 0]))
            seqs = {s: seq_base for s in info["fn_registrar_venta"].sequences} if "fn_registrar_venta" in info else {}
            seq_base += 1_000
            if "fn_registrar_venta" in info:
                out.append(clone.call(info["fn_registrar_venta"],
                                      {"p_cliente": cli, "p_producto": prod, "p_cantidad": qty}, t, seqs,
                                      "traffic"))
        if "fn_precio_vigente" in info:  # price lookups all day long (the clone's clock is set per call)
            for _ in range(rng.choice([2, 3, 4])):
                t = datetime(day.year, day.month, day.day, rng.randint(6, 23), rng.randint(0, 59))
                out.append(clone.call(info["fn_precio_vigente"], {"p_producto": Decimal(rng.randint(1, 42))},
                                      t, {}, "traffic"))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  pg traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


def run_traffic_mssql(clone, procs: list[str], start: date = date(2026, 1, 5),
                      end: date = date(2026, 3, 31), seed: int = 37, progress=print) -> list[Observation]:
    """Warehouse transfers on the legacy SQL Server system (source engine)."""
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    clone.restore_baseline()
    seq_base = 50_000
    out: list[Observation] = []
    day = start
    while day <= end:
        if day.weekday() < 6:
            for _ in range(rng.choice([2, 3, 4])):
                t = datetime(day.year, day.month, day.day, rng.randint(8, 18), rng.randint(0, 59))
                o, d = rng.choice([1, 2, 3, 4, 5]), rng.choice([1, 2, 3, 4, 5])  # 5 does not exist
                qty = Decimal(rng.choice([1, 2, 5, 10, 20, 40, 100, 150, 0]))
                seqs = {s: seq_base for s in info["usp_trasladar_stock"].sequences}
                seq_base += 1_000
                out.append(clone.call(info["usp_trasladar_stock"],
                                      {"origen": Decimal(o), "destino": Decimal(d),
                                       "producto": Decimal(rng.randint(1, 9)), "cantidad": qty},
                                      t, seqs, "traffic"))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  mssql traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


def run_traffic_v4(clone, procs: list[str], start: date = date(2026, 1, 5),
                   end: date = date(2026, 3, 31), seed: int = 41, progress=print) -> list[Observation]:
    """Statements desk: payments (that create movements) interleaved with customer statements."""
    rng = random.Random(seed)
    info = {p: clone.proc(p) for p in procs}
    pago = clone.proc("pr_aplicar_pago")
    clone.restore_baseline()
    seq_base = 60_000
    out: list[Observation] = []
    clone.cur.execute("select id from cuentas order by id")
    ctas = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        if day.weekday() < 5:
            for _ in range(rng.choice([1, 2, 3])):  # payments feed movimientos (not recorded here)
                t = datetime(day.year, day.month, day.day, rng.randint(9, 17), rng.randint(0, 59))
                clone.call(pago, {"p_cuenta_id": rng.choice(ctas), "p_monto": Decimal(rng.choice([5000, 20000, 75000]))},
                           t, {s: seq_base for s in pago.sequences}, "setup")
                seq_base += 1_000
            if "pr_resumen_cliente" in info:
                for _ in range(rng.choice([1, 2, 3])):
                    t = datetime(day.year, day.month, day.day, rng.randint(9, 18), rng.randint(0, 59))
                    desde = datetime(day.year, day.month, 1) if rng.random() < 0.7 else datetime(2025, 12, 1)
                    cli = Decimal(rng.choice(list(range(1, 23)) + [7, 15]))  # 21-22 do not exist; 7, 15 have no accounts
                    seqs = {s: seq_base for s in info["pr_resumen_cliente"].sequences}
                    seq_base += 1_000
                    out.append(clone.call(info["pr_resumen_cliente"], {"p_cliente_id": cli, "p_desde": desde},
                                          t, seqs, "traffic"))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  v4 traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out
