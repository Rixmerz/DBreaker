def handler(db, p_origen, p_destino, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20034, "Monto invalido")
    if p_origen == p_destino:
        fail(-20030, "Origen y destino iguales")
    org = db.select_one("cuentas", where={"id": p_origen})
    if org is None:
        fail(-1403, "no data found")
    dst = db.select_one("cuentas", where={"id": p_destino})
    if dst is None:
        fail(-1403, "no data found")
    if org.estado == "BLOQUEADA" or dst.estado == "BLOQUEADA":
        fail(-20031, "Cuenta bloqueada")
    cli = db.select_one("clientes", where={"id": org.cliente_id})
    if cli is None:
        fail(-1403, "no data found")
    tramo = None
    for t in db.select_all("tbl_comisiones", where={"segmento": cli.segmento, "monto_desde__le": p_monto},
                           order_by=["-monto_desde"]):
        tramo = t
        break
    if tramo is None:
        fail(-1403, "no data found")
    com = min(max(rnd(p_monto * tramo.pct, 0), tramo.minimo), tramo.maximo)
    if org.cliente_id == dst.cliente_id:
        com = 0
    hoy = nvl(db.sum("transferencias", "monto", where={"origen": p_origen, "estado": "OK",
                                                       "creada__ge": trunc_date(db.sysdate())}), 0)
    if hoy + p_monto > 2000000:
        fail(-20032, "Limite diario excedido")
    if org.saldo_favor < p_monto + com:
        fail(-20033, "Saldo insuficiente")
    fv = trunc_date(db.sysdate())
    if hour(db.sysdate()) >= 14:
        fv = add_days(fv, 1)
    for i in range(400):
        if db.count("feriados", where={"fecha": fv}) == 0 and iso_dow(fv) < 6:
            break
        fv = add_days(fv, 1)
    db.update("cuentas", where={"id": p_origen}, values={"saldo_favor": db.col("saldo_favor") - p_monto - com})
    db.update("cuentas", where={"id": p_destino}, values={"saldo_favor": db.col("saldo_favor") + p_monto})
    tid = db.nextval("seq_transfer")
    db.insert("transferencias", {"id": tid, "origen": p_origen, "destino": p_destino, "monto": p_monto,
                                 "comision": com, "fecha_valor": fv, "creada": db.sysdate(), "estado": "OK"})
    db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "TRANSFER", "entidad_id": tid,
                            "detalle": "monto=" + to_char(rnd(p_monto, 2)) + " com=" + to_char(rnd(com, 2)),
                            "fecha": db.sysdate()})
    if p_monto >= 1000000:
        db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "ALERTA_MONTO", "entidad_id": tid,
                                "detalle": "origen=" + to_char(p_origen), "fecha": db.sysdate()})
    return {"p_id": tid, "p_fecha_valor": fv}
