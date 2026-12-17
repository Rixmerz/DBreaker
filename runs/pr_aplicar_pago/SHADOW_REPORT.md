# Verificación en sombra: pr_aplicar_pago

Código verificado: `examples/pr_aplicar_pago.ora2pg_style.sql`

**Veredicto: NO EQUIVALENTE (2/4 regiones listas)** — 363/377 observaciones coinciden con el Oracle original.

| región (camino de traza) | resultado | observaciones | coinciden | estado |
| --- | --- | --- | --- | --- |
| `10ae09e399a4` | OK | 245 (holdout=66, probe=10, traffic=169) | 242 | **NO listo** |
| `98f2bfc0338f` | ERROR -20001 | 65 (holdout=53, probe=1, traffic=11) | 54 | **NO listo** |
| `5dc3f54e8c9f` | ERROR -20003 | 46 (holdout=15, probe=2, traffic=29) | 46 | listo |
| `a47c6bdcca27` | ERROR -20002 | 21 (holdout=8, traffic=13) | 21 | listo |

## Regiones

### `10ae09e399a4` — OK — NO listo
SQL que ejecuta el original en esta región:
- `INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE)`
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`
- `UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1`

Contraejemplos:
```
[5fa467c5] pr_aplicar_pago(p_cuenta_id=110, p_monto=1000.555) -> p_saldo_final=7442349.45
  output p_saldo_final: esperado 7442349.45, obtenido 7442349.445
```
```
[ac829cb9] pr_aplicar_pago(p_cuenta_id=110, p_monto=7443349.995) -> p_saldo_final=0.01
  output p_saldo_final: esperado 0.01, obtenido 0.005
```
```
[1390b1eb] pr_aplicar_pago(p_cuenta_id=110, p_monto=0.001) -> p_saldo_final=7443350
  output p_saldo_final: esperado 7443350, obtenido 7443349.999
```

### `98f2bfc0338f` — ERROR -20001 — NO listo
SQL que ejecuta el original en esta región:
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`

Contraejemplos:
```
[c93be599] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=100) -> ERROR -20001: Cuenta  no existe
  código de error esperado -20001, obtenido -99999
```
```
[45618d26] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=145) -> ERROR -20001: Cuenta  no existe
  código de error esperado -20001, obtenido -99999
```
```
[3efb4ff8] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=1000) -> ERROR -20001: Cuenta  no existe
  código de error esperado -20001, obtenido -99999
```

### `5dc3f54e8c9f` — ERROR -20003 — listo
SQL que ejecuta el original en esta región:
- (ninguno)

### `a47c6bdcca27` — ERROR -20002 — listo
SQL que ejecuta el original en esta región:
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`

## Cobertura

Solo se certifica lo observado. Una región que el tráfico y las sondas nunca ejercitaron no aparece en esta tabla: amplíe la exploración (`dbreaker probe`, `dbreaker certify -n`) antes del corte, o mantenga esa región en el sistema legacy mediante el router de cutover.