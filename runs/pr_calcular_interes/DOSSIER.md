# Dossier: pr_calcular_interes

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_calcular_interes(p_cuenta_id IN NUMBER, p_interes OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE cuentas (
  id NUMBER(10,0) NOT NULL,
  cliente_id NUMBER(10,0) NOT NULL,
  tipo VARCHAR2(10) NOT NULL,
  estado VARCHAR2(10) NOT NULL,
  saldo_deuda NUMBER(14,2) NOT NULL,
  saldo_favor NUMBER(14,2) NOT NULL,
  fecha_ultimo_pago DATE,
  PRIMARY KEY (id)
)

TABLE movimientos (
  id NUMBER(12,0) NOT NULL,
  cuenta_id NUMBER(10,0) NOT NULL,
  tipo VARCHAR2(12) NOT NULL,
  monto NUMBER(14,2) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)

TABLE tbl_tasas (
  tipo VARCHAR2(10) NOT NULL,
  monto_min NUMBER(14,2) NOT NULL,
  monto_max NUMBER(14,2) NOT NULL,
  tasa_anual NUMBER(6,4) NOT NULL,
  PRIMARY KEY (tipo, monto_min)
)
```
Sequences: seq_movimientos

## Corpus: 157 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| c660cae218c2 | 71 |
| bf8cf2656320 | 70 |
| 0af98d3e603d | 9 |
| 399d8c181c1e | 6 |
| cb26f80f7e19 | 1 |

## Representative sample

### Observation e41b039c (traffic, path c660cae218c2)
- clock (SYSDATE): 2026-01-06 18:40:00; sequences start at: seq_movimientos=25000
- call: pr_calcular_interes(p_cuenta_id=112)
- prior state `cuentas` (1 of 51 rows):
    id=112, cliente_id=3, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5273000, saldo_favor=0, fecha_ultimo_pago=2025-11-22
- prior state `tbl_tasas` (3 of 7 rows):
    tipo='CONSUMO', monto_min=0, monto_max=1000000, tasa_anual=0.245
    tipo='CONSUMO', monto_min=1000000, monto_max=5000000, tasa_anual=0.1875
    tipo='CONSUMO', monto_min=5000000, monto_max=50000000, tasa_anual=0.152
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[112] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['CONSUMO', 5273000, 5273000] rows=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[100187, 19035.53, 112] rows=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[112, 100187] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[112, 19035.53] rows=1
- result: p_interes=119222.53
- state changes: UPDATE cuentas [112] saldo_deuda=5392222.53; INSERT movimientos id=25000, cuenta_id=112, tipo='INTERES', monto=100187, fecha=2026-01-06 18:40:00; INSERT movimientos id=25001, cuenta_id=112, tipo='IVA', monto=19035.53, fecha=2026-01-06 18:40:00

### Observation a9a6ddfa (traffic, path c660cae218c2)
- clock (SYSDATE): 2026-01-26 18:56:00; sequences start at: seq_movimientos=179000
- call: pr_calcular_interes(p_cuenta_id=105)
- prior state `cuentas` (1 of 51 rows):
    id=105, cliente_id=1, tipo='CONSUMO', estado='MOROSA', saldo_deuda=521726, saldo_favor=0, fecha_ultimo_pago=2026-01-13
- prior state `tbl_tasas` (3 of 7 rows):
    tipo='CONSUMO', monto_min=0, monto_max=1000000, tasa_anual=0.245
    tipo='CONSUMO', monto_min=1000000, monto_max=5000000, tasa_anual=0.1875
    tipo='CONSUMO', monto_min=5000000, monto_max=50000000, tasa_anual=0.152
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[105] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['CONSUMO', 521726, 521726] rows=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[15977.86, 3035.79, 105] rows=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[105, 15977.86] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[105, 3035.79] rows=1
- result: p_interes=19013.65
- state changes: UPDATE cuentas [105] saldo_deuda=540739.65; INSERT movimientos id=179000, cuenta_id=105, tipo='INTERES', monto=15977.86, fecha=2026-01-26 18:56:00; INSERT movimientos id=179001, cuenta_id=105, tipo='IVA', monto=3035.79, fecha=2026-01-26 18:56:00

### Observation af4b8b0c (traffic, path c660cae218c2)
- clock (SYSDATE): 2026-03-02 18:15:00; sequences start at: seq_movimientos=448000
- call: pr_calcular_interes(p_cuenta_id=121)
- prior state `cuentas` (1 of 51 rows):
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=172767.16, saldo_favor=0, fecha_ultimo_pago=2026-02-27
- prior state `tbl_tasas` (2 of 7 rows):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[121] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 172767.16, 172767.16] rows=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[7126.65, 1354.06, 121] rows=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[121, 7126.65] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[121, 1354.06] rows=1
- result: p_interes=8480.71
- state changes: UPDATE cuentas [121] saldo_deuda=181247.87; INSERT movimientos id=448000, cuenta_id=121, tipo='INTERES', monto=7126.65, fecha=2026-03-02 18:15:00; INSERT movimientos id=448001, cuenta_id=121, tipo='IVA', monto=1354.06, fecha=2026-03-02 18:15:00

### Observation 9902990c (traffic, path bf8cf2656320)
- clock (SYSDATE): 2026-01-05 18:40:00; sequences start at: seq_movimientos=17000
- call: pr_calcular_interes(p_cuenta_id=104)
- prior state `cuentas` (1 of 51 rows):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[104] rows=1
- result: p_interes=0
- state changes: (no changes)

### Observation 2ca91763 (traffic, path bf8cf2656320)
- clock (SYSDATE): 2026-02-12 18:03:00; sequences start at: seq_movimientos=314000
- call: pr_calcular_interes(p_cuenta_id=149)
- prior state `cuentas` (1 of 51 rows):
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[149] rows=1
- result: p_interes=0
- state changes: (no changes)

### Observation db5a700f (traffic, path bf8cf2656320)
- clock (SYSDATE): 2026-03-07 18:59:00; sequences start at: seq_movimientos=493000
- call: pr_calcular_interes(p_cuenta_id=119)
- prior state `cuentas` (1 of 51 rows):
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[119] rows=1
- result: p_interes=0
- state changes: (no changes)

### Observation 1877dba2 (traffic, path 0af98d3e603d)
- clock (SYSDATE): 2026-01-22 18:28:00; sequences start at: seq_movimientos=152000
- call: pr_calcular_interes(p_cuenta_id=908)
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[908] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 019cedb5 (traffic, path 0af98d3e603d)
- clock (SYSDATE): 2026-02-21 18:09:00; sequences start at: seq_movimientos=385000
- call: pr_calcular_interes(p_cuenta_id=976)
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[976] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 50f54530 (traffic, path 0af98d3e603d)
- clock (SYSDATE): 2026-03-23 18:57:00; sequences start at: seq_movimientos=610000
- call: pr_calcular_interes(p_cuenta_id=933)
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[933] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 40412b06 (traffic, path 399d8c181c1e)
- clock (SYSDATE): 2026-01-05 18:07:00; sequences start at: seq_movimientos=16000
- call: pr_calcular_interes(p_cuenta_id=128)
- prior state `cuentas` (1 of 51 rows):
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
- prior state `tbl_tasas` (2 of 7 rows):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[128] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3137000, 3137000] rows=0
- result: ERROR -20010: Tramo no configurado para TARJETA
- state changes: (no changes)

### Observation 61c48082 (traffic, path 399d8c181c1e)
- clock (SYSDATE): 2026-01-28 18:15:00; sequences start at: seq_movimientos=197000
- call: pr_calcular_interes(p_cuenta_id=118)
- prior state `cuentas` (1 of 51 rows):
    id=118, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3373000, saldo_favor=0, fecha_ultimo_pago=2025-11-18
- prior state `tbl_tasas` (2 of 7 rows):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[118] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3373000, 3373000] rows=0
- result: ERROR -20010: Tramo no configurado para TARJETA
- state changes: (no changes)

### Observation de2459d6 (traffic, path 399d8c181c1e)
- clock (SYSDATE): 2026-02-10 18:53:00; sequences start at: seq_movimientos=295000
- call: pr_calcular_interes(p_cuenta_id=101)
- prior state `cuentas` (1 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3437000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
- prior state `tbl_tasas` (2 of 7 rows):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[101] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3437000, 3437000] rows=0
- result: ERROR -20010: Tramo no configurado para TARJETA
- state changes: (no changes)

### Observation 5a83c521 (probe, path cb26f80f7e19)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_movimientos=508000
- call: pr_calcular_interes(p_cuenta_id=102)
- prior state `cuentas` (1 of 51 rows):
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=13060350, saldo_favor=0, fecha_ultimo_pago=2025-12-25
- prior state `tbl_tasas` (2 of 7 rows):
    tipo='HIPOTEC', monto_min=0, monto_max=20000000, tasa_anual=0.065
    tipo='HIPOTEC', monto_min=10000000, monto_max=200000000, tasa_anual=0.059
- executed SQL (10046 trace):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[102] rows=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['HIPOTEC', 13060350, 13060350] rows=1
- result: ERROR -1422: exact fetch returned more than the requested number of rows 
- state changes: (no changes)


## Handler language (IR)

Write ONE Python function `handler(db, <IN parameters in order>)` in a restricted
subset. Numeric literals are exact Decimals. NULL is `None`.

Allowed statements: assignment to a simple name, `+=` `-=` `*=`, `if/elif/else`,
`for r in db.select_all(...)`, `for i in range(N)` (N literal <= 1000; for bounded loops,
with `break`), `break`, `continue`, `pass`, `return {...}`,
and as a standalone statement: `db.insert/update/delete/autonomous_insert(...)` or `fail(...)`.
No imports, no while, no helper functions, no lists/dicts except the literals
for where/values/order_by and the return dict.

Data API (`db`):
- `db.select_one("table", where={...})` -> row or None (more than 1 row = error -1422)
- `db.select_all("table", where={...}, order_by=["col", "-col_desc"])` -> list of rows
- `db.count("table", where={...})`, `db.sum("table", "col", where={...})` (None if there are no rows)
- `db.insert("table", {"col": value, ...})`
- `db.update("table", where={...}, values={"col": value, "col2": db.col("col2") + x})` -> rows
- `db.delete("table", where={...})` -> rows
- `db.autonomous_insert("table", {...})` -> INSERT in an autonomous transaction (PRAGMA
  AUTONOMOUS_TRANSACTION): stays committed even if the call later ends in an error
- Trigger effects are part of the call's behavior: model them as ordinary
  writes inside the handler.
- `db.nextval("sequence")`, `db.sysdate()` (current system date-time = SYSDATE)
- rows: attribute access `row.column` (read-only)
- where: `{"col": v}` equality; suffixes `__lt __le __gt __ge __ne __in __isnull`.
  Comparing with NULL is never true (SQL semantics).

Functions: `fail(code, message)` (= RAISE_APPLICATION_ERROR / ORA error; Oracle errors
are expressed with their negative code, e.g. fail(-1403, "no data found")),
`rnd(x, n)` (Oracle ROUND, half away from zero), `trunc(x, n)`, `nvl(a, b)`,
`trunc_date(d)`, `last_day(d)`, `add_days(d, n)`, `add_months(d, n)`,
`days_between(a, b)` (a - b in days), `hour(d)` (0-23), `iso_dow(d)` (1=Monday..7=Sunday),
`length(s)` (LENGTH: '' and NULL -> NULL), `substr(s, start, n)` (Oracle SUBSTR), `to_char(x)` (Oracle implicit
number->text conversion, e.g. 0.5 -> '.5'), `abs`, `min`, `max`. Concatenate text with `+` or f-strings
(numbers inside text always with to_char).

Storage semantics: when writing to a NUMBER(p,s) column the value is rounded
to s decimals; a VARCHAR2(n) value that is too long raises -12899; NOT NULL raises -1400; a duplicate PK raises -1.
If the call ends in an error, its changes are rolled back (sequences are not).

Return: `return {"p_out": value, ...}` with the OUT parameters; for functions the key
is `"return"`. Example:

```python
def handler(db, p_id, p_monto):
    c = db.select_one("cuentas", where={"id": p_id})
    if c is None:
        fail(-20001, "No existe " + to_char(p_id))
    db.update("cuentas", where={"id": p_id}, values={"saldo": db.col("saldo") - p_monto})
    return {"p_saldo": rnd(c.saldo - p_monto, 2)}
```
