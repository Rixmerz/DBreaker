def handler(db):
    today = trunc_date(db.sysdate())
    month_end = last_day(today) == today
    flagged = 0
    for r in db.select_all("accounts", where={"debt_balance__gt": 0, "status__ne": "BLOCKED"},
                           order_by=["id"]):
        if r.last_payment_date is None or r.last_payment_date < add_days(today, -30):
            if r.status == "CURRENT":
                db.update("accounts", where={"id": r.id}, values={"status": "OVERDUE"})
                db.insert("alerts", {"id": db.nextval("seq_alerts"), "account_id": r.id,
                                      "reason": "Past due over 30 days", "event_date": db.sysdate()})
                flagged += 1
            if month_end:
                db.update("accounts", where={"id": r.id},
                          values={"debt_balance": db.col("debt_balance") + 5000})
                db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": r.id,
                                          "kind": "LATE_FEE", "amount": 5000, "event_date": db.sysdate()})
    return {"p_flagged": flagged}
