def handler(db, p_cuenta_id, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20003, "Monto invalido")
    c = db.select_one("cuentas", where={"id": p_cuenta_id})
    if c is None:
        fail(-20001, "Cuenta " + nvl(to_char(p_cuenta_id), "") + " no existe")
    if c.estado == "BLOQUEADA":
        fail(-20002, "Cuenta bloqueada")
    deuda = rnd(c.saldo_deuda - p_monto, 2)
    favor = c.saldo_favor
    estado = c.estado
    if deuda <= 0:
        favor = rnd(favor - deuda, 2)
        deuda = 0
        if estado == "MOROSA":
            estado = "AL_DIA"
    db.update("cuentas", where={"id": p_cuenta_id}, values={"saldo_deuda": deuda, "saldo_favor": favor, "estado": estado, "fecha_ultimo_pago": trunc_date(db.sysdate())})
    db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": p_cuenta_id, "tipo": "PAGO", "monto": p_monto, "fecha": db.sysdate()})
    return {"p_saldo_final": deuda}
