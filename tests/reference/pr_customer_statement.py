def handler(db, p_customer_id, p_from):
    cust = db.select_one("customers", where={"id": p_customer_id})
    if cust is None:
        fail(-20060, "Customer " + lpad(to_char(p_customer_id), 6, "0") + " does not exist")
    txt = upper(replace(cust.name, " ", "_")) + " [" + cust.segment + "] as of " + to_char_date(db.sysdate(), "DD-MON-YYYY")
    debt = 0
    for r in db.aggregate("accounts c", join=[("customers k", {"k.id": "c.customer_id"})],
                          where={"k.id": p_customer_id, "c.status__ne": "BLOCKED"}, group_by=["c.kind"],
                          aggs={"n": ("count", "*"), "debt": ("sum", "c.debt_balance")}, order_by=["kind"]):
        txt = txt + "; " + r.kind + ":" + to_char(r.n) + "x" + lpad(to_char(r.debt), 10, " ")
        debt = debt + r.debt
    payments = db.count("movements m", join=[("accounts c", {"c.id": "m.account_id"})],
                     where={"c.customer_id": p_customer_id, "m.kind": "PAYMENT", "m.event_date__ge": p_from})
    amount = nvl(db.sum("movements m", "m.amount", join=[("accounts c", {"c.id": "m.account_id"})],
                       where={"c.customer_id": p_customer_id, "m.kind": "PAYMENT", "m.event_date__ge": p_from}), 0)
    txt = txt + "; payments=" + to_char(payments) + " for " + to_char(amount)
    cat = decode(cust.segment, "SMB", "BUSINESS", "RETAIL", "PERSONAL", "OTHER")
    if payments == 0 and debt > 1000000:
        cat = cat + "-RISK"
    db.insert("reports", {"id": db.nextval("seq_reports"), "customer_id": p_customer_id, "generated": db.sysdate(),
                           "category": cat, "body": txt})
    return {"p_summary": substr(txt, 1, 200), "p_category": cat}
