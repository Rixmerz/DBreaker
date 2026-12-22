def handler(db, p_customer_id, p_from):
    k = db.select_one("customers", where={"id": p_customer_id})
    if k is None:
        fail(-20060, "Customer " + nvl(lpad(to_char(p_customer_id), 6, "0"), "") + " does not exist")
    txt = upper(replace(k.name, " ", "_")) + " [" + k.segment + "] as of " + to_char_date(db.sysdate(), "DD-MON-YYYY")
    total = 0
    for g in db.aggregate("accounts c", join=[("customers k", {"k.id": "c.customer_id"})], group_by=["c.kind"], aggs={"n": ("count", "*"), "debt": ("sum", "c.debt_balance")}, where={"k.id": p_customer_id, "c.status__ne": "BLOCKED"}, order_by=["kind"]):
        txt = txt + "; " + g.kind + ":" + to_char(g.n) + "x" + lpad(to_char(g.debt), 10)
        total += g.debt
    n_payments = db.count("movements m", join=[("accounts c", {"c.id": "m.account_id"})], where={"c.customer_id": p_customer_id, "m.kind": "PAYMENT", "m.event_date__ge": p_from})
    spag = nvl(db.sum("movements m", "m.amount", join=[("accounts c", {"c.id": "m.account_id"})], where={"c.customer_id": p_customer_id, "m.kind": "PAYMENT", "m.event_date__ge": p_from}), 0)
    txt = txt + "; payments=" + to_char(n_payments) + " for " + to_char(spag)
    cat = decode(k.segment, "SMB", "BUSINESS", "RETAIL", "PERSONAL", "OTHER")
    if n_payments == 0 and total > 1000000:
        cat = cat + "-RISK"
    db.insert("reports", {"id": db.nextval("seq_reports"), "customer_id": p_customer_id, "generated": db.sysdate(), "category": cat, "body": txt})
    return {"p_summary": txt, "p_category": cat}
