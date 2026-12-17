def handler(db, p_id, p_motivo):
    ahora = db.sysdate()
    t = db.select_one("transferencias", where={"id": p_id})
    if t is None:
        db.autonomous_insert("bitacora_intentos", {"id": db.nextval("seq_bitacora"), "ref_id": p_id, "resultado": "NO_EXISTE",
                                                   "detalle": "id=" + to_char(p_id), "fecha": ahora})
        fail(-20040, "Transferencia no existe")
    if t.estado != "OK":
        db.autonomous_insert("bitacora_intentos", {"id": db.nextval("seq_bitacora"), "ref_id": p_id, "resultado": "RECHAZADO",
                                                   "detalle": "estado=" + t.estado, "fecha": ahora})
        fail(-20041, "Transferencia no reversable")
    if days_between(trunc_date(ahora), trunc_date(t.creada)) > 7:
        db.autonomous_insert("bitacora_intentos", {"id": db.nextval("seq_bitacora"), "ref_id": p_id, "resultado": "RECHAZADO",
                                                   "detalle": "plazo vencido", "fecha": ahora})
        fail(-20042, "Plazo de reverso vencido")
    if p_motivo is None or length(p_motivo) < 5:
        db.autonomous_insert("bitacora_intentos", {"id": db.nextval("seq_bitacora"), "ref_id": p_id, "resultado": "RECHAZADO",
                                                   "detalle": "motivo invalido", "fecha": ahora})
        fail(-20043, "Motivo invalido")
    db.update("cuentas", where={"id": t.origen}, values={"saldo_favor": db.col("saldo_favor") + t.monto + t.comision})
    db.update("cuentas", where={"id": t.destino}, values={"saldo_favor": db.col("saldo_favor") - t.monto})
    db.update("transferencias", where={"id": p_id}, values={"estado": "REVERSADA"})
    db.autonomous_insert("bitacora_intentos", {"id": db.nextval("seq_bitacora"), "ref_id": p_id, "resultado": "OK",
                                               "detalle": substr(p_motivo, 1, 200), "fecha": ahora})
    return {}
