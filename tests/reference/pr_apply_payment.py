def handler(db, p_account_id, p_amount):
    if p_amount is None or p_amount <= 0:
        fail(-20003, "Invalid amount")
    acct = db.select_one("accounts", where={"id": p_account_id})
    if acct is None:
        fail(-20001, "Account " + to_char(p_account_id) + " does not exist")
    if acct.status == "BLOCKED":
        fail(-20002, "Account blocked")
    debt = acct.debt_balance
    credit = acct.credit_balance
    status = acct.status
    if p_amount > debt:
        credit = credit + (p_amount - debt)
        debt = 0
    else:
        debt = rnd(debt - p_amount, 2)
    if debt == 0 and status == "OVERDUE":
        status = "CURRENT"
    db.update("accounts", where={"id": p_account_id},
              values={"debt_balance": debt, "credit_balance": credit, "status": status,
                      "last_payment_date": trunc_date(db.sysdate())})
    db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": p_account_id,
                              "kind": "PAYMENT", "amount": p_amount, "event_date": db.sysdate()})
    return {"p_final_balance": debt}
