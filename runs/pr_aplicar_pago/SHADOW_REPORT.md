# Shadow verification: pr_aplicar_pago

Verified code: `examples/pr_aplicar_pago.ora2pg_style.sql`

**Verdict: NOT EQUIVALENT (2/4 regions ready)** — 363/377 observations match the original Oracle.

| region (trace path) | outcome | observations | matching | status |
| --- | --- | --- | --- | --- |
| `10ae09e399a4` | OK | 245 (holdout=66, probe=10, traffic=169) | 242 | **NOT ready** |
| `98f2bfc0338f` | ERROR -20001 | 65 (holdout=53, probe=1, traffic=11) | 54 | **NOT ready** |
| `5dc3f54e8c9f` | ERROR -20003 | 46 (holdout=15, probe=2, traffic=29) | 46 | ready |
| `a47c6bdcca27` | ERROR -20002 | 21 (holdout=8, traffic=13) | 21 | ready |

## Regions

### `10ae09e399a4` — OK — NOT ready
SQL executed by the original in this region:
- `INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE)`
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`
- `UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1`

Counterexamples:
```
[5fa467c5] pr_aplicar_pago(p_cuenta_id=110, p_monto=1000.555) -> p_saldo_final=7442349.45
  output p_saldo_final: expected 7442349.45, got 7442349.445
```
```
[ac829cb9] pr_aplicar_pago(p_cuenta_id=110, p_monto=7443349.995) -> p_saldo_final=0.01
  output p_saldo_final: expected 0.01, got 0.005
```
```
[1390b1eb] pr_aplicar_pago(p_cuenta_id=110, p_monto=0.001) -> p_saldo_final=7443350
  output p_saldo_final: expected 7443350, got 7443349.999
```

### `98f2bfc0338f` — ERROR -20001 — NOT ready
SQL executed by the original in this region:
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`

Counterexamples:
```
[c93be599] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=100) -> ERROR -20001: Cuenta  no existe
  expected error code -20001, got -99999
```
```
[45618d26] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=145) -> ERROR -20001: Cuenta  no existe
  expected error code -20001, got -99999
```
```
[3efb4ff8] pr_aplicar_pago(p_cuenta_id=NULL, p_monto=1000) -> ERROR -20001: Cuenta  no existe
  expected error code -20001, got -99999
```

### `5dc3f54e8c9f` — ERROR -20003 — ready
SQL executed by the original in this region:
- (none)

### `a47c6bdcca27` — ERROR -20002 — ready
SQL executed by the original in this region:
- `SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE`

## Coverage

Only what was observed is certified. A region that traffic and probes never exercised does not appear in this table: broaden the exploration (`dbreaker probe`, `dbreaker certify -n`) before cutover, or keep that region on the legacy system through the cutover router.