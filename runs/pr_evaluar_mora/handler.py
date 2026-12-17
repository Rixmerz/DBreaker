def handler(db):
    hoy = db.sysdate()
    fin_mes = trunc_date(hoy) == trunc_date(last_day(hoy))
    n = 0
    for c in db.select_all("cuentas", where={"saldo_deuda__gt": 0, "estado__ne": "BLOQUEADA"}, order_by=["id"]):
        if c.fecha_ultimo_pago is None:
            dias = 9999
        else:
            dias = days_between(trunc_date(hoy), c.fecha_ultimo_pago)
        if dias > 30:
            if c.estado == "AL_DIA":
                db.update("cuentas", where={"id": c.id}, values={"estado": "MOROSA"})
                db.insert("alertas", {"id": db.nextval("seq_alertas"), "cuenta_id": c.id, "motivo": "Mora sobre 30 dias", "fecha": hoy})
                n += 1
            if fin_mes:
                db.update("cuentas", where={"id": c.id}, values={"saldo_deuda": db.col("saldo_deuda") + 5000})
                db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": c.id, "tipo": "CARGO_MORA", "monto": 5000, "fecha": hoy})
    return {"p_marcadas": n}
