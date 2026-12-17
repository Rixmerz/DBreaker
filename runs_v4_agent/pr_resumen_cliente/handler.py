def handler(db, p_cliente_id, p_desde):
    k = db.select_one("clientes", where={"id": p_cliente_id})
    if k is None:
        fail(-20060, "Cliente " + nvl(lpad(to_char(p_cliente_id), 6, "0"), "") + " no existe")
    txt = upper(replace(k.nombre, " ", "_")) + " [" + k.segmento + "] al " + to_char_date(db.sysdate(), "DD-MON-YYYY")
    total = 0
    for g in db.aggregate("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})], group_by=["c.tipo"], aggs={"n": ("count", "*"), "deuda": ("sum", "c.saldo_deuda")}, where={"k.id": p_cliente_id, "c.estado__ne": "BLOQUEADA"}, order_by=["tipo"]):
        txt = txt + "; " + g.tipo + ":" + to_char(g.n) + "x" + lpad(to_char(g.deuda), 10)
        total += g.deuda
    npag = db.count("movimientos m", join=[("cuentas c", {"c.id": "m.cuenta_id"})], where={"c.cliente_id": p_cliente_id, "m.tipo": "PAGO", "m.fecha__ge": p_desde})
    spag = nvl(db.sum("movimientos m", "m.monto", join=[("cuentas c", {"c.id": "m.cuenta_id"})], where={"c.cliente_id": p_cliente_id, "m.tipo": "PAGO", "m.fecha__ge": p_desde}), 0)
    txt = txt + "; pagos=" + to_char(npag) + " por " + to_char(spag)
    cat = decode(k.segmento, "PYME", "EMPRESA", "PERSONA", "NATURAL", "OTRO")
    if npag == 0 and total > 1000000:
        cat = cat + "-RIESGO"
    db.insert("reportes", {"id": db.nextval("seq_reportes"), "cliente_id": p_cliente_id, "generado": db.sysdate(), "categoria": cat, "texto": txt})
    return {"p_resumen": txt, "p_categoria": cat}
