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
    cust = db.select_one("customers", where={"id": co.customer_id})
    tier = None
    for t in db.select_all("tbl_fees", where={"segment": cust.segment, "amount_from__le": p_amount}, order_by=["-amount_from"]):
        tier = t
        break
    if tier is None:
        fail(-1403, "no data found")
    if co.customer_id == cd.customer_id:
        fee_amt = 0
    else:
        fee_amt = min(max(rnd(p_amount * tier.pct, 0), tier.min_fee), tier.max_fee)
    today = db.sum("transfers", "amount", where={"origin": p_origin, "status": "OK", "created__ge": trunc_date(db.sysdate())})
    if nvl(today, 0) + p_amount > 2000000:
        fail(-20032, "Daily limit exceeded")
    if co.credit_balance < p_amount + fee_amt:
        fail(-20033, "Insufficient balance")
    now_ts = db.sysdate()
    vd = trunc_date(now_ts)
    if hour(now_ts) >= 14:
        vd = add_days(vd, 1)
    for i in range(1000):
        if iso_dow(vd) >= 6 or db.count("holidays", where={"event_date": vd}) > 0:
            vd = add_days(vd, 1)
        else:
            break
    db.update("accounts", where={"id": p_origin}, values={"credit_balance": db.col("credit_balance") - p_amount - fee_amt})
    db.update("accounts", where={"id": p_destination}, values={"credit_balance": db.col("credit_balance") + p_amount})
    v_id = db.nextval("seq_transfer")
    db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "TRANSFER", "entity_id": v_id,
                            "detail": "amount=" + to_char(p_amount) + " fee=" + to_char(fee_amt), "event_date": now_ts})
    if p_amount >= 1000000:
        db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "AMOUNT_ALERT", "entity_id": v_id,
                                "detail": "origin=" + to_char(p_origin), "event_date": now_ts})
    db.insert("transfers", {"id": v_id, "origin": p_origin, "destination": p_destination, "amount": p_amount,
                                 "fee": fee_amt, "value_date": vd, "created": now_ts, "status": "OK"})
    return {"p_id": v_id, "p_value_date": vd}
