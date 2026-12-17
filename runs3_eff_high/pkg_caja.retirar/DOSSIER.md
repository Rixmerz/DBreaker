# Dossier: pkg_caja.retirar

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pkg_caja.retirar(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo OUT NUMBER)`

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

TABLE retiros (
  id NUMBER(12,0) NOT NULL,
  cuenta_id NUMBER(10,0) NOT NULL,
  monto NUMBER(14,2) NOT NULL,
  cargo NUMBER(14,2) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_retiros

## Corpus: 457 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| 612ecc032a83 | 242 |
| 8d1d98317cc4 | 183 |
| 5cf51f5cea24 | 22 |
| ea00d6b12ba6 | 5 |
| a5d15175c0ac | 5 |

## Representative sample

### Observation 86b8a876 (traffic, path 612ecc032a83)
- database session 0b73430b, step 0 (new session)
- clock (SYSDATE): 2026-01-05 10:01:00; sequences start at: seq_retiros=30000
- call: pkg_caja.retirar(p_cuenta_id=138, p_monto=100000)
- prior state `cuentas` (19 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2188000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=0, fecha_ultimo_pago=2025-11-09
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3589000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2962350, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2473990, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000000, fecha_ultimo_pago=2026-01-03
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3580350, saldo_favor=0, fecha_ultimo_pago=2025-12-24
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000000, fecha_ultimo_pago=2025-12-17
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3826000, saldo_favor=3000000, fecha_ultimo_pago=2025-11-23
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=0, fecha_ultimo_pago=2025-12-12
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=3001350, fecha_ultimo_pago=2025-11-27
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[138] rows=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[100000, 0, 138] rows=1
    3. INSERT INTO RETIROS (ID, CUENTA_ID, MONTO, CARGO, FECHA) VALUES (SEQ_RETIROS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[138, 100000, 0] rows=1
- result: p_saldo=2900000
- state changes: UPDATE cuentas [138] saldo_favor=2900000; INSERT retiros id=30000, cuenta_id=138, monto=100000, cargo=0, fecha=2026-01-05 10:01:00

### Observation 2320cfae (traffic, path 612ecc032a83)
- database session e5688dfc, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-01-27 10:37:00; sequences start at: seq_retiros=62300
- call: pkg_caja.retirar(p_cuenta_id=105, p_monto=150000)
- prior state `cuentas` (1 of 51 rows):
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1131000, saldo_favor=2859700, fecha_ultimo_pago=2025-11-02
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[105] rows=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[150000, 300, 105] rows=1
    3. INSERT INTO RETIROS (ID, CUENTA_ID, MONTO, CARGO, FECHA) VALUES (SEQ_RETIROS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[105, 150000, 300] rows=1
- result: p_saldo=2709400
- state changes: UPDATE cuentas [105] saldo_favor=2709400; INSERT retiros id=62300, cuenta_id=105, monto=150000, cargo=300, fecha=2026-01-27 10:37:00

### Observation 80d27bc2 (traffic, path 612ecc032a83)
- database session 488da19f, step 5 (same session as the previous step)
- clock (SYSDATE): 2026-02-25 14:59:00; sequences start at: seq_retiros=103500
- call: pkg_caja.retirar(p_cuenta_id=114, p_monto=10000)
- prior state `cuentas` (19 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2188000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=0, fecha_ultimo_pago=2025-11-09
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=54552000, saldo_favor=2459100, fecha_ultimo_pago=2025-11-15
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3589000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2962350, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2473990, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2390000, fecha_ultimo_pago=2026-01-03
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3580350, saldo_favor=0, fecha_ultimo_pago=2025-12-24
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2209400, fecha_ultimo_pago=2025-12-17
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=0, fecha_ultimo_pago=2025-12-12
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=2921050, fecha_ultimo_pago=2025-11-27
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[114] rows=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[10000, 0, 114] rows=1
    3. INSERT INTO RETIROS (ID, CUENTA_ID, MONTO, CARGO, FECHA) VALUES (SEQ_RETIROS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[114, 10000, 0] rows=1
- result: p_saldo=2449100
- state changes: UPDATE cuentas [114] saldo_favor=2449100; INSERT retiros id=103500, cuenta_id=114, monto=10000, cargo=0, fecha=2026-02-25 14:59:00

### Observation 1fdb1769 (traffic, path 8d1d98317cc4)
- database session 818643ca, step 0 (new session)
- clock (SYSDATE): 2026-01-06 10:52:00; sequences start at: seq_retiros=32000
- call: pkg_caja.retirar(p_cuenta_id=131, p_monto=100000)
- prior state `cuentas` (1 of 51 rows):
    id=131, cliente_id=11, tipo='TARJETA', estado='AL_DIA', saldo_deuda=979000, saldo_favor=34990, fecha_ultimo_pago=2025-12-11
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[131] rows=1
- result: ERROR -20052: Saldo insuficiente
- state changes: (no changes)

### Observation 0c129bc6 (traffic, path 8d1d98317cc4)
- database session cad0a64b, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-02-09 11:45:00; sequences start at: seq_retiros=83100
- call: pkg_caja.retirar(p_cuenta_id=127, p_monto=20000)
- prior state `cuentas` (1 of 51 rows):
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=9400, fecha_ultimo_pago=2025-12-27
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[127] rows=1
- result: ERROR -20052: Saldo insuficiente
- state changes: (no changes)

### Observation 025f983d (traffic, path 8d1d98317cc4)
- database session a4560c16, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-03-05 16:17:00; sequences start at: seq_retiros=119300
- call: pkg_caja.retirar(p_cuenta_id=149, p_monto=150000)
- prior state `cuentas` (1 of 51 rows):
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[149] rows=1
- result: ERROR -20052: Saldo insuficiente
- state changes: (no changes)

### Observation f2590832 (traffic, path 5cf51f5cea24)
- database session 66f0bfb3, step 2 (same session as the previous step)
- clock (SYSDATE): 2026-01-09 15:23:00; sequences start at: seq_retiros=39200
- call: pkg_caja.retirar(p_cuenta_id=145, p_monto=-1000)
- executed SQL: (none)
- result: ERROR -20050: Monto invalido
- state changes: (no changes)

### Observation 7b608a89 (traffic, path 5cf51f5cea24)
- database session fce938b4, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-01-29 12:38:00; sequences start at: seq_retiros=69100
- call: pkg_caja.retirar(p_cuenta_id=138, p_monto=-1000)
- executed SQL: (none)
- result: ERROR -20050: Monto invalido
- state changes: (no changes)

### Observation 6448d147 (traffic, path 5cf51f5cea24)
- database session f9ece55f, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-02-27 16:01:00; sequences start at: seq_retiros=110100
- call: pkg_caja.retirar(p_cuenta_id=102, p_monto=0)
- executed SQL: (none)
- result: ERROR -20050: Monto invalido
- state changes: (no changes)

### Observation 3f2f1cbc (traffic, path ea00d6b12ba6)
- database session 0585610e, step 2 (same session as the previous step)
- clock (SYSDATE): 2026-01-08 12:24:00; sequences start at: seq_retiros=37200
- call: pkg_caja.retirar(p_cuenta_id=129, p_monto=200000)
- executed SQL: (none)
- result: ERROR -20051: Tope de sesion excedido
- state changes: (no changes)

### Observation c384e15f (traffic, path ea00d6b12ba6)
- database session 3baee25a, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-01-15 14:17:00; sequences start at: seq_retiros=45300
- call: pkg_caja.retirar(p_cuenta_id=121, p_monto=150000)
- executed SQL: (none)
- result: ERROR -20051: Tope de sesion excedido
- state changes: (no changes)

### Observation 4db2d00a (traffic, path ea00d6b12ba6)
- database session 3baee25a, step 4 (same session as the previous step)
- clock (SYSDATE): 2026-01-15 14:21:00; sequences start at: seq_retiros=45400
- call: pkg_caja.retirar(p_cuenta_id=121, p_monto=150000)
- executed SQL: (none)
- result: ERROR -20051: Tope de sesion excedido
- state changes: (no changes)

### Observation 80d4f1b6 (traffic, path a5d15175c0ac)
- database session b4480fd8, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-01-30 13:23:00; sequences start at: seq_retiros=70300
- call: pkg_caja.retirar(p_cuenta_id=902, p_monto=100000)
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[902] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation e03e55ef (traffic, path a5d15175c0ac)
- database session 4e48660f, step 0 (new session)
- clock (SYSDATE): 2026-02-13 09:14:00; sequences start at: seq_retiros=87000
- call: pkg_caja.retirar(p_cuenta_id=945, p_monto=100000)
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[945] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 7a355089 (traffic, path a5d15175c0ac)
- database session 3fc12a64, step 5 (same session as the previous step)
- clock (SYSDATE): 2026-02-13 11:52:00; sequences start at: seq_retiros=88500
- call: pkg_caja.retirar(p_cuenta_id=948, p_monto=10000)
- executed SQL (10046 trace):
    1. SELECT SALDO_FAVOR FROM CUENTAS WHERE ID = :B1 binds=[948] rows=0
- result: ERROR -1403: no data found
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
- `db.session_get("name", default)` / `db.session_set("name", value)` -> package (session)
  state, like Oracle package globals: it starts empty on every new database session, carries
  over between calls of the same session (observations show `session` and `step`), is shared
  by all routines of the same package, and is NOT undone when a call fails. The default
  fixes the variable's type (e.g. `db.session_get("total", 0)`).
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
