def handler(db, p_account_id, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20050, "Invalid amount")
    total = db.session_get("total", 0)
    if total + p_amount > 500000:
        fail(-20051, "Session cap exceeded")
    c = db.select_one("accounts", where={"id": p_account_id})
    if c is None:
        fail(-1403, "no data found")
    call_count = db.session_get("call_count", 0) + 1
    db.session_set("call_count", call_count)
    charge = 300 if call_count % 3 == 0 else 0
    if c.credit_balance < p_amount + charge:
        fail(-20052, "Insufficient balance")
    db.update("accounts", where={"id": p_account_id},
              values={"credit_balance": db.col("credit_balance") - p_amount - charge})
    db.insert("withdrawals", {"id": db.nextval("seq_withdrawals"), "account_id": p_account_id, "amount": p_amount,
                          "charge": charge, "event_date": db.sysdate()})
    db.session_set("total", total + p_amount)
    return {"p_balance": c.credit_balance - p_amount - charge}
