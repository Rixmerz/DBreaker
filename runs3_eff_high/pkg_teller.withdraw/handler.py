def handler(db, p_account_id, p_amount):
    if p_amount is None:
        fail(-20050, "Invalid amount")
    if p_amount <= 0:
        fail(-20050, "Invalid amount")
    total = db.session_get("total", 0)
    if total + p_amount > 500000:
        fail(-20051, "Session cap exceeded")
    c = db.select_one("accounts", where={"id": p_account_id})
    if c is None:
        fail(-1403, "no data found")
    n = db.session_get("counter", 0) + 1
    db.session_set("counter", n)
    charge = 0
    if n - trunc(n / 3, 0) * 3 == 0:
        charge = 300
    if c.credit_balance < p_amount + charge:
        fail(-20052, "Insufficient balance")
    db.update("accounts", where={"id": p_account_id}, values={"credit_balance": db.col("credit_balance") - p_amount - charge})
    db.insert("withdrawals", {"id": db.nextval("seq_withdrawals"), "account_id": p_account_id, "amount": p_amount, "charge": charge, "event_date": db.sysdate()})
    db.session_set("total", total + p_amount)
    return {"p_balance": c.credit_balance - p_amount - charge}
