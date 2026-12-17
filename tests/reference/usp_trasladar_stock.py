def handler(db, origen, destino, producto, cantidad):
    if cantidad is None or cantidad <= 0:
        fail(-20001, "Cantidad invalida")
    if origen == destino:
        fail(-20002, "Origen igual a destino")
    o = db.select_one("stock", where={"bodega": origen, "producto": producto})
    if o is None or o.cantidad < cantidad:
        fail(-20003, "Stock insuficiente en origen")
    cap = db.select_one("capacidades", where={"bodega": destino})
    if cap is None:
        fail(-20004, "Bodega destino no existe")
    ocupado = nvl(db.sum("stock", "cantidad", where={"bodega": destino}), 0)
    if ocupado + cantidad > cap.max_unidades:
        fail(-20005, "Capacidad de destino excedida")
    urg = "S" if cantidad >= 100 else "N"
    db.update("stock", where={"bodega": origen, "producto": producto},
              values={"cantidad": db.col("cantidad") - cantidad})
    n = db.update("stock", where={"bodega": destino, "producto": producto},
                  values={"cantidad": db.col("cantidad") + cantidad})
    if n == 0:
        db.insert("stock", {"bodega": destino, "producto": producto, "cantidad": cantidad})
    db.insert("traslados", {"id": db.nextval("seq_traslados"), "origen": origen, "destino": destino,
                            "producto": producto, "cantidad": cantidad, "urgente": urg})
    return {"saldo_origen": o.cantidad - cantidad}
