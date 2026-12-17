def handler(db, p_cliente_id, p_desde):
    cli = db.select_one("clientes", where={"id": p_cliente_id})
    if cli is None:
        fail(-20060, "Cliente " + lpad(to_char(p_cliente_id), 6, "0") + " no existe")
    txt = upper(replace(cli.nombre, " ", "_")) + " [" + cli.segmento + "] al " + to_char_date(db.sysdate(), "DD-MON-YYYY")
    deuda = 0
    for r in db.aggregate("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})],
                          where={"k.id": p_cliente_id, "c.estado__ne": "BLOQUEADA"}, group_by=["c.tipo"],
                          aggs={"n": ("count", "*"), "deuda": ("sum", "c.saldo_deuda")}, order_by=["tipo"]):
        txt = txt + "; " + r.tipo + ":" + to_char(r.n) + "x" + lpad(to_char(r.deuda), 10, " ")
        deuda = deuda + r.deuda
    pagos = db.count("movimientos m", join=[("cuentas c", {"c.id": "m.cuenta_id"})],
                     where={"c.cliente_id": p_cliente_id, "m.tipo": "PAGO", "m.fecha__ge": p_desde})
    monto = nvl(db.sum("movimientos m", "m.monto", join=[("cuentas c", {"c.id": "m.cuenta_id"})],
                       where={"c.cliente_id": p_cliente_id, "m.tipo": "PAGO", "m.fecha__ge": p_desde}), 0)
    txt = txt + "; pagos=" + to_char(pagos) + " por " + to_char(monto)
    cat = decode(cli.segmento, "PYME", "EMPRESA", "PERSONA", "NATURAL", "OTRO")
    if pagos == 0 and deuda > 1000000:
        cat = cat + "-RIESGO"
    db.insert("reportes", {"id": db.nextval("seq_reportes"), "cliente_id": p_cliente_id, "generado": db.sysdate(),
                           "categoria": cat, "texto": txt})
    return {"p_resumen": substr(txt, 1, 200), "p_categoria": cat}
