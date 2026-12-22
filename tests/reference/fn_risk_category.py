def handler(db, p_customer_id):
    cust = db.select_one("customers", where={"id": p_customer_id})
    if cust is None:
        return {"return": "X"}
    total = 0
    overdue_n = 0
    n = 0
    for r in db.select_all("accounts", where={"customer_id": p_customer_id}):
        n += 1
        total += r.debt_balance
        if r.status in ("OVERDUE", "BLOCKED"):
            overdue_n += 1
    if n == 0:
        return {"return": "N"}
    if overdue_n >= 2 or (overdue_n == 1 and total > 2000000):
        return {"return": "D"}
    if overdue_n == 1:
        return {"return": "C"}
    limit_amt = 10000000 if cust.segment == "SMB" else 3000000
    if total > limit_amt:
        return {"return": "B"}
    return {"return": "A"}
