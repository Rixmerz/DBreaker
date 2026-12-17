def handler(db, p_origen, p_destino, p_monto):
    if p_monto is None or p_monto <= 0:
        fail(-20034, "Monto invalido")
    if p_origen is not None and p_origen == p_destino:
        fail(-20030, "Origen y destino iguales")
    o = db.select_one("cuentas", where={"id": p_origen})
    if o is None:
        fail(-1403, "no data found")
    d = db.select_one("cuentas", where={"id": p_destino})
    if d is None:
        fail(-1403, "no data found")
    if o.estado == "BLOQUEADA" or d.estado == "BLOQUEADA":
        fail(-20031, "Cuenta bloqueada")
    cl = db.select_one("clientes", where={"id": o.cliente_id})
    if cl is None:
        fail(-1403, "no data found")
    tope = None
    for r in db.select_all("tbl_comisiones", where={"segmento": cl.segmento, "monto_desde__le": p_monto}, order_by=["-monto_desde"]):
        tope = r
        break
    if tope is None:
        fail(-1403, "no data found")
    com = rnd(p_monto * tope.pct, 0)
    if com < tope.minimo:
        com = tope.minimo
    if com > tope.maximo:
        com = tope.maximo
    if o.cliente_id == d.cliente_id:
        com = 0
    now = db.sysdate()
    hoy = trunc_date(now)
    acum = nvl(db.sum("transferencias", "monto", where={"origen": p_origen, "estado": "OK", "creada__ge": hoy}), 0)
    if acum + p_monto > 2000000:
        fail(-20032, "Limite diario excedido")
    if o.saldo_favor < p_monto + com:
        fail(-20033, "Saldo insuficiente")
    fv = hoy
    if hour(now) >= 14:
        fv = add_days(hoy, 1)
    for i in range(60):
        if iso_dow(fv) >= 6 or db.count("feriados", where={"fecha": fv}) > 0:
            fv = add_days(fv, 1)
        else:
            break
    db.update("cuentas", where={"id": p_origen}, values={"saldo_favor": db.col("saldo_favor") - p_monto - com})
    db.update("cuentas", where={"id": p_destino}, values={"saldo_favor": db.col("saldo_favor") + p_monto})
    tid = db.nextval("seq_transfer")
    aid = db.nextval("seq_auditoria")
    db.insert("auditoria", {"id": aid, "entidad": "TRANSFER", "entidad_id": tid, "detalle": "monto=" + to_char(p_monto) + " com=" + to_char(com), "fecha": now})
    if p_monto >= 1000000:
        db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "ALERTA_MONTO", "entidad_id": tid, "detalle": "origen=" + to_char(p_origen), "fecha": now})
    db.insert("transferencias", {"id": tid, "origen": p_origen, "destino": p_destino, "monto": p_monto, "comision": com, "fecha_valor": fv, "creada": now, "estado": "OK"})
    return {"p_id": tid, "p_fecha_valor": fv}
