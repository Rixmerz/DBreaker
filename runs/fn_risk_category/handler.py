def handler(db, p_customer_id):
    cl = db.select_one("customers", where={"id": p_customer_id})
    if cl is None:
        return {"return": "X"}
    n = 0
    prob = 0
    tot = 0
    for r in db.select_all("accounts", where={"customer_id": p_customer_id}):
        n += 1
        tot += r.debt_balance
        if r.status == "OVERDUE" or r.status == "BLOCKED":
            prob += 1
    if n == 0:
        return {"return": "N"}
    if prob == 0:
        if cl.segment == "SMB":
            if tot > 10000000:
                return {"return": "B"}
        elif tot > 3000000:
            return {"return": "B"}
        return {"return": "A"}
    if prob >= 2 or tot > 2000000:
        return {"return": "D"}
    return {"return": "C"}
