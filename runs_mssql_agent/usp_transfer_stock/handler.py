def handler(db, origin, destination, product, quantity):
    if quantity is None or quantity <= 0:
        fail(-20001, "Invalid quantity")
    if origin == destination:
        fail(-20002, "Origin equals destination")
    s = db.select_one("stock", where={"warehouse": origin, "product": product})
    if s is None or s.quantity < quantity:
        fail(-20003, "Insufficient stock at origin")
    c = db.select_one("capacities", where={"warehouse": destination})
    if c is None:
        fail(-20004, "Destination warehouse does not exist")
    occupied = nvl(db.sum("stock", "quantity", where={"warehouse": destination}), 0)
    if occupied + quantity > c.max_units:
        fail(-20005, "Destination capacity exceeded")
    urg = "N"
    if quantity >= 100:
        urg = "Y"
    db.update("stock", where={"warehouse": origin, "product": product}, values={"quantity": db.col("quantity") - quantity})
    n = db.update("stock", where={"warehouse": destination, "product": product}, values={"quantity": db.col("quantity") + quantity})
    if n == 0:
        db.insert("stock", {"warehouse": destination, "product": product, "quantity": quantity})
    db.insert("stock_transfers", {"id": db.nextval("seq_stock_transfers"), "origin": origin, "destination": destination, "product": product, "quantity": quantity, "urgent": urg})
    s2 = db.select_one("stock", where={"warehouse": origin, "product": product})
    return {"origin_balance": s2.quantity}
