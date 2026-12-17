def handler(db, p_cliente, p_producto, p_cantidad):
    if p_cantidad is None or p_cantidad <= 0:
        fail(-20001, "Cantidad invalida")
    prod = db.select_one("productos", where={"id": p_producto})
    if prod is None or prod.activo != "S":
        fail(-20002, "Producto no disponible")
    if prod.stock < p_cantidad:
        fail(-20003, "Stock insuficiente")
    cli = db.select_one("clientes", where={"id": p_cliente})
    if cli is None:
        fail(-20004, "Cliente no existe")
    pct = None
    for d in db.select_all("descuentos", where={"cantidad_desde__le": p_cantidad}, order_by=["-cantidad_desde"]):
        pct = d.pct
        break
    total = rnd(prod.precio * p_cantidad * (1 - pct), 0)
    if cli.deuda + total > cli.limite_credito:
        fail(-20005, "Limite de credito excedido")
    db.update("productos", where={"id": p_producto}, values={"stock": db.col("stock") - p_cantidad})
    db.update("clientes", where={"id": p_cliente}, values={"deuda": db.col("deuda") + total})
    db.insert("ventas", {"id": db.nextval("seq_ventas"), "cliente_id": p_cliente, "producto_id": p_producto,
                         "cantidad": p_cantidad, "total": total})
    return {"p_total": total}
