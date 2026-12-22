def handler(db, p_origin, p_destination, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20034, "Invalid amount")
    if p_origin == p_destination:
        fail(-20030, "Origin and destination are the same")
    org = db.select_one("accounts", where={"id": p_origin})
    if org is None:
        fail(-1403, "no data found")
    dst = db.select_one("accounts", where={"id": p_destination})
    if dst is None:
        fail(-1403, "no data found")
    if org.status == "BLOCKED" or dst.status == "BLOCKED":
        fail(-20031, "Account blocked")
    cust = db.select_one("customers", where={"id": org.customer_id})
    if cust is None:
        fail(-1403, "no data found")
    tier = None
    for t in db.select_all("tbl_fees", where={"segment": cust.segment, "amount_from__le": p_amount},
                           order_by=["-amount_from"]):
        tier = t
        break
    if tier is None:
        fail(-1403, "no data found")
    fee_amt = min(max(rnd(p_amount * tier.pct, 0), tier.min_fee), tier.max_fee)
    if org.customer_id == dst.customer_id:
        fee_amt = 0
    today = nvl(db.sum("transfers", "amount", where={"origin": p_origin, "status": "OK",
                                                       "created__ge": trunc_date(db.sysdate())}), 0)
    if today + p_amount > 2000000:
        fail(-20032, "Daily limit exceeded")
    if org.credit_balance < p_amount + fee_amt:
        fail(-20033, "Insufficient balance")
    vd = trunc_date(db.sysdate())
    if hour(db.sysdate()) >= 14:
        vd = add_days(vd, 1)
    for i in range(400):
        if db.count("holidays", where={"event_date": vd}) == 0 and iso_dow(vd) < 6:
            break
        vd = add_days(vd, 1)
    db.update("accounts", where={"id": p_origin}, values={"credit_balance": db.col("credit_balance") - p_amount - fee_amt})
    db.update("accounts", where={"id": p_destination}, values={"credit_balance": db.col("credit_balance") + p_amount})
    tid = db.nextval("seq_transfer")
    db.insert("transfers", {"id": tid, "origin": p_origin, "destination": p_destination, "amount": p_amount,
                                 "fee": fee_amt, "value_date": vd, "created": db.sysdate(), "status": "OK"})
    db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "TRANSFER", "entity_id": tid,
                            "detail": "amount=" + to_char(rnd(p_amount, 2)) + " fee=" + to_char(rnd(fee_amt, 2)),
                            "event_date": db.sysdate()})
    if rnd(p_amount, 2) >= 1000000:  # the trigger sees the stored (rounded) amount
        db.insert("audit_log", {"id": db.nextval("seq_audit"), "entity": "AMOUNT_ALERT", "entity_id": tid,
                                "detail": "origin=" + to_char(p_origin), "event_date": db.sysdate()})
    return {"p_id": tid, "p_value_date": vd}
