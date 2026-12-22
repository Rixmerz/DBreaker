def handler(db, p_account_id, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20003, "Invalid amount")
    c = db.select_one("accounts", where={"id": p_account_id})
    if c is None:
        fail(-20001, "Account " + nvl(to_char(p_account_id), "") + " does not exist")
    if c.status == "BLOCKED":
        fail(-20002, "Account blocked")
    debt = rnd(c.debt_balance - p_amount, 2)
    credit = c.credit_balance
    status = c.status
    if debt <= 0:
        credit = rnd(credit - debt, 2)
        debt = 0
        if status == "OVERDUE":
            status = "CURRENT"
    db.update("accounts", where={"id": p_account_id}, values={"debt_balance": debt, "credit_balance": credit, "status": status, "last_payment_date": trunc_date(db.sysdate())})
    db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": p_account_id, "kind": "PAYMENT", "amount": p_amount, "event_date": db.sysdate()})
    return {"p_final_balance": debt}
