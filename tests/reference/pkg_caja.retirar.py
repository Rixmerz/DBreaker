def handler(db, p_cuenta_id, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20050, "Monto invalido")
    total = db.session_get("total", 0)
    if total + p_monto > 500000:
        fail(-20051, "Tope de sesion excedido")
    c = db.select_one("cuentas", where={"id": p_cuenta_id})
    if c is None:
        fail(-1403, "no data found")
    conteo = db.session_get("conteo", 0) + 1
    db.session_set("conteo", conteo)
    cargo = 300 if conteo % 3 == 0 else 0
    if c.saldo_favor < p_monto + cargo:
        fail(-20052, "Saldo insuficiente")
    db.update("cuentas", where={"id": p_cuenta_id},
              values={"saldo_favor": db.col("saldo_favor") - p_monto - cargo})
    db.insert("retiros", {"id": db.nextval("seq_retiros"), "cuenta_id": p_cuenta_id, "monto": p_monto,
                          "cargo": cargo, "fecha": db.sysdate()})
    db.session_set("total", total + p_monto)
    return {"p_saldo": c.saldo_favor - p_monto - cargo}
