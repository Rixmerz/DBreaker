def handler(db, p_id, p_reason):
    now_ts = db.sysdate()
    t = db.select_one("transfers", where={"id": p_id})
    if t is None:
        db.autonomous_insert("attempt_log", {"id": db.nextval("seq_attempts"), "ref_id": p_id, "outcome": "NOT_FOUND",
                                                   "detail": "id=" + to_char(p_id), "event_date": now_ts})
        fail(-20040, "Transfer does not exist")
    if t.status != "OK":
        db.autonomous_insert("attempt_log", {"id": db.nextval("seq_attempts"), "ref_id": p_id, "outcome": "REJECTED",
                                                   "detail": "status=" + t.status, "event_date": now_ts})
        fail(-20041, "Transfer not reversible")
    if days_between(trunc_date(now_ts), trunc_date(t.created)) > 7:
        db.autonomous_insert("attempt_log", {"id": db.nextval("seq_attempts"), "ref_id": p_id, "outcome": "REJECTED",
                                                   "detail": "window expired", "event_date": now_ts})
        fail(-20042, "Reversal window expired")
    if p_reason is None or length(p_reason) < 5:
        db.autonomous_insert("attempt_log", {"id": db.nextval("seq_attempts"), "ref_id": p_id, "outcome": "REJECTED",
                                                   "detail": "invalid reason", "event_date": now_ts})
        fail(-20043, "Invalid reason")
    db.update("accounts", where={"id": t.origin}, values={"credit_balance": db.col("credit_balance") + t.amount + t.fee})
    db.update("accounts", where={"id": t.destination}, values={"credit_balance": db.col("credit_balance") - t.amount})
    db.update("transfers", where={"id": p_id}, values={"status": "REVERSED"})
    db.autonomous_insert("attempt_log", {"id": db.nextval("seq_attempts"), "ref_id": p_id, "outcome": "OK",
                                               "detail": substr(p_reason, 1, 200), "event_date": now_ts})
    return {}
