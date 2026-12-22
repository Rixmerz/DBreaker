def handler(db):
    today = db.sysdate()
    month_end = trunc_date(today) == trunc_date(last_day(today))
    n = 0
    for c in db.select_all("accounts", where={"debt_balance__gt": 0, "status__ne": "BLOCKED"}, order_by=["id"]):
        if c.last_payment_date is None:
            days = 9999
        else:
            days = days_between(trunc_date(today), c.last_payment_date)
        if days > 30:
            if c.status == "CURRENT":
                db.update("accounts", where={"id": c.id}, values={"status": "OVERDUE"})
                db.insert("alerts", {"id": db.nextval("seq_alerts"), "account_id": c.id, "reason": "Past due over 30 days", "event_date": today})
                n += 1
            if month_end:
                db.update("accounts", where={"id": c.id}, values={"debt_balance": db.col("debt_balance") + 5000})
                db.insert("movements", {"id": db.nextval("seq_movements"), "account_id": c.id, "kind": "LATE_FEE", "amount": 5000, "event_date": today})
    return {"p_flagged": n}
