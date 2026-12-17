def handler(db, p_cliente_id):
    cl = db.select_one("clientes", where={"id": p_cliente_id})
    if cl is None:
        return {"return": "X"}
    n = 0
    prob = 0
    tot = 0
    for r in db.select_all("cuentas", where={"cliente_id": p_cliente_id}):
        n += 1
        tot += r.saldo_deuda
        if r.estado == "MOROSA" or r.estado == "BLOQUEADA":
            prob += 1
    if n == 0:
        return {"return": "N"}
    if prob == 0:
        if cl.segmento == "PYME":
            if tot > 10000000:
                return {"return": "B"}
        elif tot > 3000000:
            return {"return": "B"}
        return {"return": "A"}
    if prob >= 2 or tot > 2000000:
        return {"return": "D"}
    return {"return": "C"}
