def handler(db):
    hoy = trunc_date(db.sysdate())
    fin_mes = last_day(hoy) == hoy
    marcadas = 0
    for r in db.select_all("cuentas", where={"saldo_deuda__gt": 0, "estado__ne": "BLOQUEADA"},
                           order_by=["id"]):
        if r.fecha_ultimo_pago is None or r.fecha_ultimo_pago < add_days(hoy, -30):
            if r.estado == "AL_DIA":
                db.update("cuentas", where={"id": r.id}, values={"estado": "MOROSA"})
                db.insert("alertas", {"id": db.nextval("seq_alertas"), "cuenta_id": r.id,
                                      "motivo": "Mora sobre 30 dias", "fecha": db.sysdate()})
                marcadas += 1
            if fin_mes:
                db.update("cuentas", where={"id": r.id},
                          values={"saldo_deuda": db.col("saldo_deuda") + 5000})
                db.insert("movimientos", {"id": db.nextval("seq_movimientos"), "cuenta_id": r.id,
                                          "tipo": "CARGO_MORA", "monto": 5000, "fecha": db.sysdate()})
    return {"p_marcadas": marcadas}
