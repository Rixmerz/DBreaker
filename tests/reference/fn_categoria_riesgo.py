def handler(db, p_cliente_id):
    cli = db.select_one("clientes", where={"id": p_cliente_id})
    if cli is None:
        return {"return": "X"}
    total = 0
    morosas = 0
    n = 0
    for r in db.select_all("cuentas", where={"cliente_id": p_cliente_id}):
        n += 1
        total += r.saldo_deuda
        if r.estado in ("MOROSA", "BLOQUEADA"):
            morosas += 1
    if n == 0:
        return {"return": "N"}
    if morosas >= 2 or (morosas == 1 and total > 2000000):
        return {"return": "D"}
    if morosas == 1:
        return {"return": "C"}
    limite = 10000000 if cli.segmento == "PYME" else 3000000
    if total > limite:
        return {"return": "B"}
    return {"return": "A"}
