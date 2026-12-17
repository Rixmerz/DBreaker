def handler(db, p_producto):
    h = hour(db.sysdate())
    if h < 8 or h >= 21:
        fail(-20010, "Fuera de horario de venta")
    prod = db.select_one("productos", where={"id": p_producto})
    if prod is None or prod.activo != "S":
        fail(-20002, "Producto no disponible")
    precio = prod.precio
    if iso_dow(db.sysdate()) in (6, 7):
        precio = rnd(precio * 1.10, 0)
    elif extract(db.sysdate(), "day") == 1:
        precio = rnd(precio * 0.85, 0)
    return {"p_precio": precio}
