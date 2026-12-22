def handler(db, p_account_id):
    acct = db.select_one("accounts", where={"id": p_account_id})
    if acct is None:
        fail(-1403, "no data found")
    if acct.status == "BLOCKED" or acct.debt_balance == 0:
        return {"p_interest": 0}
    t = db.select_one("tbl_rates", where={"kind": acct.kind, "amount_min__le": acct.debt_balance,
                                          "amount_max__gt": acct.debt_balance})
    if t is None:
        fail(-20010, "No rate tier configured for " + acct.kind)
    rate = t.annual_rate
    if acct.status == "OVERDUE":
        rate = rnd(rate * 1.5, 4)
    interest = rnd(acct.debt_balance * rate / 12, 2)
    vat = rnd(interest * 0.19, 2)
    db.update("accounts", where={"id": p_account_id},
              values={"debt_balance": db.col("debt_balance") + interest + vat})
    db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": p_account_id,
                              "kind": "INTEREST", "amount": interest, "event_date": db.sysdate()})
    db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": p_account_id,
                              "kind": "VAT", "amount": vat, "event_date": db.sysdate()})
    return {"p_interest": interest + vat}
