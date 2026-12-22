def handler(db, p_origin, p_destination, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20034, "Invalid amount")
    if p_origin == p_destination:
        fail(-20030, "Origin and destination are the same")
    co = db.select_one("accounts", where={"id": p_origin})
    if co is None:
        fail(-1403, "no data found")
    cd = db.select_one("accounts", where={"id": p_destination})
    if cd is None:
        fail(-1403, "no data found")
    if co.status == "BLOCKED" or cd.status == "BLOCKED":
        fail(-20031, "Account blocked")
    cl = db.select_one("customers", where={"id": co.customer_id})
    if cl is None:
        fail(-1403, "no data found")
    tier = None
    for r in db.select_all("tbl_fees", where={"segment": cl.segment, "amount_from__le": p_amount}, order_by=["-amount_from"]):
        tier = r
        break
    if tier is None:
        fail(-1403, "no data found")
    fee_amt = rnd(p_amount * tier.pct, 0)
    if fee_amt < tier.min_fee:
        fee_amt = tier.min_fee
    if fee_amt > tier.max_fee:
        fee_amt = tier.max_fee
    if co.customer_id == cd.customer_id:
        fee_amt = 0
    today = trunc_date(db.sysdate())
    accumulated = nvl(db.sum("transfers", "amount", where={"origin": p_origin, "status": "OK", "created__ge": today}), 0)
    if accumulated + p_amount > 2000000:
        fail(-20032, "Daily limit exceeded")
    if co.credit_balance < p_amount + fee_amt:
        fail(-20033, "Insufficient balance")
    vd = today
    if hour(db.sysdate()) >= 14:
        vd = add_days(today, 1)
    for i in range(1000):
        if iso_dow(vd) >= 6 or db.count("holidays", where={"event_date": vd}) > 0:
            vd = add_days(vd, 1)
        else:
            break
    db.update("accounts", where={"id": p_origin}, values={"credit_balance": db.col("credit_balance") - p_amount - fee_amt})
    db.update("accounts", where={"id": p_destination}, values={"credit_balance": db.col("credit_balance") + p_amount})
    tid = db.nextval("seq_transfer")
    m2 = rnd(p_amount, 2)
    # insert trigger on transfers (it uses :new, already rounded to NUMBER(14,2))
    db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "TRANSFER", "entity_id": tid, "detail": "amount=" + to_char(m2) + " fee=" + to_char(rnd(fee_amt, 2)), "event_date": db.sysdate()})
    if m2 >= 1000000:
        db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "AMOUNT_ALERT", "entity_id": tid, "detail": "origin=" + to_char(p_origin), "event_date": db.sysdate()})
    db.insert("transfers", {"id": tid, "origin": p_origin, "destination": p_destination, "amount": p_amount, "fee": fee_amt, "value_date": vd, "created": db.sysdate(), "status": "OK"})
    return {"p_id": tid, "p_value_date": vd}
