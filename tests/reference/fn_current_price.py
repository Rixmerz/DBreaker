def handler(db, p_product):
    h = hour(db.sysdate())
    if h < 8 or h >= 21:
        fail(-20010, "Outside sales hours")
    prod = db.select_one("products", where={"id": p_product})
    if prod is None or prod.active != "Y":
        fail(-20002, "Product not available")
    price = prod.price
    if iso_dow(db.sysdate()) in (6, 7):
        price = rnd(price * 1.10, 0)
    elif extract(db.sysdate(), "day") == 1:
        price = rnd(price * 0.85, 0)
    return {"p_price": price}
