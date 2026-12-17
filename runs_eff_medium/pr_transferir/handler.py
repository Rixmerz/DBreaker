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
    cl = db.select_one("clientes", where={"id": co.cliente_id})
    if cl is None:
        fail(-1403, "no data found")
    tramo = None
    for r in db.select_all("tbl_comisiones", where={"segmento": cl.segmento, "monto_desde__le": p_monto}, order_by=["-monto_desde"]):
        tramo = r
        break
    if tramo is None:
        fail(-1403, "no data found")
    com = rnd(p_monto * tramo.pct, 0)
    if com < tramo.minimo:
        com = tramo.minimo
    if com > tramo.maximo:
        com = tramo.maximo
    if co.cliente_id == cd.cliente_id:
        com = 0
    hoy = trunc_date(db.sysdate())
    acum = nvl(db.sum("transferencias", "monto", where={"origen": p_origen, "estado": "OK", "creada__ge": hoy}), 0)
    if acum + p_monto > 2000000:
        fail(-20032, "Limite diario excedido")
    if co.saldo_favor < p_monto + com:
        fail(-20033, "Saldo insuficiente")
    fv = hoy
    if hour(db.sysdate()) >= 14:
        fv = add_days(hoy, 1)
    for i in range(1000):
        if iso_dow(fv) >= 6 or db.count("feriados", where={"fecha": fv}) > 0:
            fv = add_days(fv, 1)
        else:
            break
    db.update("cuentas", where={"id": p_origen}, values={"saldo_favor": db.col("saldo_favor") - p_monto - com})
    db.update("cuentas", where={"id": p_destino}, values={"saldo_favor": db.col("saldo_favor") + p_monto})
    tid = db.nextval("seq_transfer")
    m2 = rnd(p_monto, 2)
    # trigger BEFORE INSERT en transferencias (usa :new ya redondeado a NUMBER(14,2))
    db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "TRANSFER", "entidad_id": tid, "detalle": "monto=" + to_char(m2) + " com=" + to_char(rnd(com, 2)), "fecha": db.sysdate()})
    if m2 >= 1000000:
        db.insert("auditoria", {"id": db.nextval("seq_auditoria"), "entidad": "ALERTA_MONTO", "entidad_id": tid, "detalle": "origen=" + to_char(p_origen), "fecha": db.sysdate()})
    db.insert("transferencias", {"id": tid, "origen": p_origen, "destino": p_destino, "monto": p_monto, "comision": com, "fecha_valor": fv, "creada": db.sysdate(), "estado": "OK"})
    return {"p_id": tid, "p_fecha_valor": fv}
