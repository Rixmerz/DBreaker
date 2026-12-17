def handler(db, p_cuenta_id):
    c = db.select_one("cuentas", where={"id": p_cuenta_id})
    if c is None:
        fail(-1403, "no data found")
    if c.estado == "BLOQUEADA" or c.saldo_deuda == 0:
        return {"p_interes": 0}
    t = db.select_one("tbl_tasas", where={"tipo": c.tipo, "monto_min__le": c.saldo_deuda, "monto_max__gt": c.saldo_deuda})
    if t is None:
        fail(-20010, "Tramo no configurado para " + c.tipo)
    tasa = t.tasa_anual
    if c.estado == "MOROSA":
        tasa = rnd(tasa * 1.5, 4)
    interes = rnd(c.saldo_deuda * tasa / 12, 2)
    iva = rnd(interes * 0.19, 2)
    db.update("cuentas", where={"id": p_cuenta_id}, values={"saldo_deuda": db.col("saldo_deuda") + interes + iva})
    db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": p_cuenta_id, "tipo": "INTERES", "monto": interes, "fecha": db.sysdate()})
    db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": p_cuenta_id, "tipo": "IVA", "monto": iva, "fecha": db.sysdate()})
    return {"p_interes": interes + iva}
