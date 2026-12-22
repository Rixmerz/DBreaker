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

    def accounts():
        clone.cur.execute("select id, debt_balance from accounts order by id")
        return [(Decimal(i), Decimal(s)) for i, s in clone.cur]

    day = start
    while day <= end:
        if day.weekday() < 6:  # closed on Sundays
            accts = accounts()
            for k in range(per_day):
                t = datetime(day.year, day.month, day.day, 9 + 2 * k, rng.randint(0, 59), rng.randint(0, 59))
                if "pr_apply_payment" in info:
                    cid, debt = rng.choice(accts)
                    r = rng.random()
                    if r < 0.05:
                        cid = Decimal(rng.randint(900, 999))  # nonexistent account
                    if r < 0.10 and r >= 0.05:
                        amount = Decimal(rng.choice([0, -100]))
                    elif r < 0.25:
                        amount = (debt + Decimal(rng.randint(1, 50)) * 1000)  # overpayment
                    elif r < 0.35:
                        amount = debt  # full payment
                    else:
                        amount = (debt * Decimal(rng.uniform(0.02, 0.4))).quantize(Decimal("1"))
                        amount = max(amount, Decimal(1000))
                    call("pr_apply_payment", {"p_account_id": cid, "p_amount": amount}, t)
                if "fn_risk_category" in info:
                    cust = Decimal(rng.randint(1, 22))  # 21 and 22 do not exist
                    call("fn_risk_category", {"p_customer_id": cust}, t + timedelta(minutes=5))
            if "pr_calculate_interest" in info:
                for cid, _ in rng.sample(accts, 2):
                    if rng.random() < 0.04:
                        cid = Decimal(rng.randint(900, 999))
                    call("pr_calculate_interest", {"p_account_id": cid},
                         datetime(day.year, day.month, day.day, 18, rng.randint(0, 59)))
            if "pr_evaluate_delinquency" in info:
                call("pr_evaluate_delinquency", {}, datetime(day.year, day.month, day.day, 23, 30))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out


REASONS = ["keying error on form", "customer disputes charge", "fraud was reported", "duplicate",
           "dup", "x", "", None, "customer request through the branch"]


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

    clone.cur.execute("select id from accounts order by id")
    accts = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        for _ in range(rng.choice([2, 3, 3, 4])):
            t = datetime(day.year, day.month, day.day, rng.randint(7, 22), rng.randint(0, 59), rng.randint(0, 59))
            if "pr_transfer" in info:
                o, d = rng.sample(accts, 2)
                r = rng.random()
                if r < 0.04:
                    d = o
                elif r < 0.07:
                    d = Decimal(rng.randint(900, 950))
                amount = Decimal(rng.choice([15000, 40000, 99990, 250000, 499999, 500000, 820000,
                                            1000000, 1500000, 2100000]))
                if rng.random() < 0.04:
                    amount = Decimal(rng.choice([0, -5000]))
                call("pr_transfer", {"p_origin": o, "p_destination": d, "p_amount": amount}, t)
        if "pr_reverse_transfer" in info and rng.random() < 0.8:
            clone.cur.execute("select id from transfers order by id")
            ids = [Decimal(r[0]) for r in clone.cur]
            pid = rng.choice(ids[-6:]) if rng.random() < 0.7 else rng.choice(ids + [Decimal(99999)])
            t = datetime(day.year, day.month, day.day, rng.randint(8, 20), rng.randint(0, 59))
            call("pr_reverse_transfer", {"p_id": pid, "p_reason": rng.choice(REASONS)}, t)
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
    clone.cur.execute("select id from accounts order by id")
    accts = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        if day.weekday() < 5 and "pkg_teller.withdraw" in info:
            for _ in range(rng.choice([1, 2, 2, 3])):
                t0 = datetime(day.year, day.month, day.day, rng.randint(9, 16), rng.randint(0, 59))
                steps = []
                acct = rng.choice(accts)
                for k in range(rng.choice([1, 2, 3, 3, 4, 5, 6])):
                    if rng.random() < 0.3:
                        acct = rng.choice(accts + [Decimal(rng.randint(900, 950))])
                    amount = Decimal(rng.choice([10000, 20000, 50000, 80000, 100000, 150000, 200000]))
                    if rng.random() < 0.04:
                        amount = Decimal(rng.choice([0, -1000]))
                    steps.append(({"p_account_id": acct, "p_amount": amount}, t0 + timedelta(minutes=4 * k)))
                seqs = {s: seq_base + 50_000 * i for i, s in enumerate(info["pkg_teller.withdraw"].sequences)}
                seq_base += 1_000
                out += clone.call_session(info["pkg_teller.withdraw"], steps, seqs, "traffic")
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
            cust = Decimal(rng.randint(1, 32))              # 31-32 do not exist
            prod = Decimal(rng.randint(1, 42))             # 41-42 do not exist
            qty = Decimal(rng.choice([1, 1, 2, 3, 5, 8, 10, 12, 20, 50, 60, 200, 0]))
            seqs = {s: seq_base for s in info["fn_register_sale"].sequences} if "fn_register_sale" in info else {}
            seq_base += 1_000
            if "fn_register_sale" in info:
                out.append(clone.call(info["fn_register_sale"],
                                      {"p_customer": cust, "p_product": prod, "p_quantity": qty}, t, seqs,
                                      "traffic"))
        if "fn_current_price" in info:  # price lookups all day long (the clone's clock is set per call)
            for _ in range(rng.choice([2, 3, 4])):
                t = datetime(day.year, day.month, day.day, rng.randint(6, 23), rng.randint(0, 59))
                out.append(clone.call(info["fn_current_price"], {"p_product": Decimal(rng.randint(1, 42))},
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
                seqs = {s: seq_base for s in info["usp_transfer_stock"].sequences}
                seq_base += 1_000
                out.append(clone.call(info["usp_transfer_stock"],
                                      {"origin": Decimal(o), "destination": Decimal(d),
                                       "product": Decimal(rng.randint(1, 9)), "quantity": qty},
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
    payment = clone.proc("pr_apply_payment")
    clone.restore_baseline()
    seq_base = 60_000
    out: list[Observation] = []
    clone.cur.execute("select id from accounts order by id")
    accts = [Decimal(r[0]) for r in clone.cur]
    day = start
    while day <= end:
        if day.weekday() < 5:
            for _ in range(rng.choice([1, 2, 3])):  # payments feed movements (not recorded here)
                t = datetime(day.year, day.month, day.day, rng.randint(9, 17), rng.randint(0, 59))
                clone.call(payment, {"p_account_id": rng.choice(accts), "p_amount": Decimal(rng.choice([5000, 20000, 75000]))},
                           t, {s: seq_base for s in payment.sequences}, "setup")
                seq_base += 1_000
            if "pr_customer_statement" in info:
                for _ in range(rng.choice([1, 2, 3])):
                    t = datetime(day.year, day.month, day.day, rng.randint(9, 18), rng.randint(0, 59))
                    from_date = datetime(day.year, day.month, 1) if rng.random() < 0.7 else datetime(2025, 12, 1)
                    cust = Decimal(rng.choice(list(range(1, 23)) + [7, 15]))  # 21-22 do not exist; 7, 15 have no accounts
                    seqs = {s: seq_base for s in info["pr_customer_statement"].sequences}
                    seq_base += 1_000
                    out.append(clone.call(info["pr_customer_statement"], {"p_customer_id": cust, "p_from": from_date},
                                          t, seqs, "traffic"))
        day += timedelta(days=1)
        if day.day == 1:
            progress(f"  v4 traffic up to {day - timedelta(days=1)}: {len(out)} calls")
    return out
