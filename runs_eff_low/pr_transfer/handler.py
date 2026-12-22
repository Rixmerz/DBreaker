def handler(db, p_origin, p_destination, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20034, "Invalid amount")
    if p_origin is not None and p_origin == p_destination:
        fail(-20030, "Origin and destination are the same")
    o = db.select_one("accounts", where={"id": p_origin})
    if o is None:
        fail(-1403, "no data found")
    d = db.select_one("accounts", where={"id": p_destination})
    if d is None:
        fail(-1403, "no data found")
    if o.status == "BLOCKED" or d.status == "BLOCKED":
        fail(-20031, "Account blocked")
    cl = db.select_one("customers", where={"id": o.customer_id})
    if cl is None:
        fail(-1403, "no data found")
    cap = None
    for r in db.select_all("tbl_fees", where={"segment": cl.segment, "amount_from__le": p_amount}, order_by=["-amount_from"]):
        cap = r
        break
    if cap is None:
        fail(-1403, "no data found")
    fee_amt = rnd(p_amount * cap.pct, 0)
    if fee_amt < cap.min_fee:
        fee_amt = cap.min_fee
    if fee_amt > cap.max_fee:
        fee_amt = cap.max_fee
    if o.customer_id == d.customer_id:
        fee_amt = 0
    now = db.sysdate()
    today = trunc_date(now)
    accumulated = nvl(db.sum("transfers", "amount", where={"origin": p_origin, "status": "OK", "created__ge": today}), 0)
    if accumulated + p_amount > 2000000:
        fail(-20032, "Daily limit exceeded")
    if o.credit_balance < p_amount + fee_amt:
        fail(-20033, "Insufficient balance")
    vd = today
    if hour(now) >= 14:
        vd = add_days(today, 1)
    for i in range(60):
        if iso_dow(vd) >= 6 or db.count("holidays", where={"event_date": vd}) > 0:
            vd = add_days(vd, 1)
        else:
            break
    db.update("accounts", where={"id": p_origin}, values={"credit_balance": db.col("credit_balance") - p_amount - fee_amt})
    db.update("accounts", where={"id": p_destination}, values={"credit_balance": db.col("credit_balance") + p_amount})
    tid = db.nextval("seq_transfer")
    aid = db.nextval("seq_audit")
    db.insert("audit_log", {"id": aid, "entity": "TRANSFER", "entity_id": tid, "detail": "amount=" + to_char(p_amount) + " fee=" + to_char(fee_amt), "event_date": now})
    if p_amount >= 1000000:
        db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "AMOUNT_ALERT", "entity_id": tid, "detail": "origin=" + to_char(p_origin), "event_date": now})
    db.insert("transfers", {"id": tid, "origin": p_origin, "destination": p_destination, "amount": p_amount, "fee": fee_amt, "value_date": vd, "created": now, "status": "OK"})
    return {"p_id": tid, "p_value_date": vd}
