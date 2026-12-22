def handler(db, p_customer, p_product, p_quantity):
    if p_quantity is None or p_quantity <= 0:
        fail(-20001, "Invalid quantity")
    p = db.select_one("products", where={"id": p_product})
    if p is None or p.active != "Y":
        fail(-20002, "Product not available")
    if p.stock < p_quantity:
        fail(-20003, "Insufficient stock")
    c = db.select_one("customers", where={"id": p_customer})
    if c is None:
        fail(-20004, "Customer does not exist")
    pct = None
    for d in db.select_all("discounts", where={"qty_from__le": p_quantity}, order_by=["-qty_from"]):
        pct = d.pct
        break
    total = rnd(p.price * p_quantity * (1 - pct), 0)
    if c.debt + total > c.credit_limit:
        fail(-20005, "Credit limit exceeded")
    db.update("products", where={"id": p_product}, values={"stock": db.col("stock") - p_quantity})
    db.update("customers", where={"id": p_customer}, values={"debt": db.col("debt") + total})
    db.insert("sales", {"id": db.nextval("seq_sales"), "customer_id": p_customer, "product_id": p_product, "quantity": p_quantity, "total": total})
    return {"p_total": total}
