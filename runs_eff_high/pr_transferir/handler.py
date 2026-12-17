def handler(db, p_origen, p_destino, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20034, "Monto invalido")
    if p_origen == p_destino:
        fail(-20030, "Origen y destino iguales")
    co = db.select_one("cuentas", where={"id": p_origen})
    if co is None:
        fail(-1403, "no data found")
    cd = db.select_one("cuentas", where={"id": p_destino})
    if cd is None:
        fail(-1403, "no data found")
    if co.estado == "BLOQUEADA" or cd.estado == "BLOQUEADA":
        fail(-20031, "Cuenta bloqueada")
    cli = db.select_one("clientes", where={"id": co.cliente_id})
    tramo = None
    for t in db.select_all("tbl_comisiones", where={"segmento": cli.segmento, "monto_desde__le": p_monto}, order_by=["-monto_desde"]):
        tramo = t
        break
    if tramo is None:
        fail(-1403, "no data found")
    if co.cliente_id == cd.cliente_id:
        com = 0
    else:
        com = min(max(rnd(p_monto * tramo.pct, 0), tramo.minimo), tramo.maximo)
    hoy = db.sum("transferencias", "monto", where={"origen": p_origen, "estado": "OK", "creada__ge": trunc_date(db.sysdate())})
    if nvl(hoy, 0) + p_monto > 2000000:
        fail(-20032, "Limite diario excedido")
    if co.saldo_favor < p_monto + com:
        fail(-20033, "Saldo insuficiente")
    ahora = db.sysdate()
    fv = trunc_date(ahora)
    if hour(ahora) >= 14:
        fv = add_days(fv, 1)
    for i in range(1000):
        if iso_dow(fv) >= 6 or db.count("feriados", where={"fecha": fv}) > 0:
            fv = add_days(fv, 1)
        else:
            break
    db.update("cuentas", where={"id": p_origen}, values={"saldo_favor": db.col("saldo_favor") - p_monto - com})
    db.update("cuentas", where={"id": p_destino}, values={"saldo_favor": db.col("saldo_favor") + p_monto})
    v_id = db.nextval("seq_transfer")
    db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "TRANSFER", "entidad_id": v_id,
                            "detalle": "monto=" + to_char(p_monto) + " com=" + to_char(com), "fecha": ahora})
    if p_monto >= 1000000:
        db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "ALERTA_MONTO", "entidad_id": v_id,
                                "detalle": "origen=" + to_char(p_origen), "fecha": ahora})
    db.insert("transferencias", {"id": v_id, "origen": p_origen, "destino": p_destino, "monto": p_monto,
                                 "comision": com, "fecha_valor": fv, "creada": ahora, "estado": "OK"})
    return {"p_id": v_id, "p_fecha_valor": fv}
