def handler(db, p_cuenta_id, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20003, "Monto invalido")
    cta = db.select_one("cuentas", where={"id": p_cuenta_id})
    if cta is None:
        fail(-20001, "Cuenta " + to_char(p_cuenta_id) + " no existe")
    if cta.estado == "BLOQUEADA":
        fail(-20002, "Cuenta bloqueada")
    deuda = cta.saldo_deuda
    favor = cta.saldo_favor
    estado = cta.estado
    if p_monto > deuda:
        favor = favor + (p_monto - deuda)
        deuda = 0
    else:
        deuda = rnd(deuda - p_monto, 2)
    if deuda == 0 and estado == "MOROSA":
        estado = "AL_DIA"
    db.update("cuentas", where={"id": p_cuenta_id},
              values={"saldo_deuda": deuda, "saldo_favor": favor, "estado": estado,
                      "fecha_ultimo_pago": trunc_date(db.sysdate())})
    db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": p_cuenta_id,
                              "tipo": "PAGO", "monto": p_monto, "fecha": db.sysdate()})
    return {"p_saldo_final": deuda}
