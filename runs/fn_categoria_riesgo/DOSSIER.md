# Dossier: fn_categoria_riesgo

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`FUNCTION fn_categoria_riesgo(p_cliente_id IN NUMBER) RETURN VARCHAR2`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE clientes (
  id NUMBER(10,0) NOT NULL,
  nombre VARCHAR2(100) NOT NULL,
  segmento VARCHAR2(10) NOT NULL,
  PRIMARY KEY (id)
)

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
```
Sequences: (none)

## Corpus: 268 observations, 2 distinct paths according to the trace

| path | observations |
| --- | --- |
| 16d518edd72d | 240 |
| 35bede616b48 | 28 |

## Representative sample

### Observation 2dc37b10 (traffic, path 16d518edd72d)
- clock (SYSDATE): 2026-01-05 09:25:09
- call: fn_categoria_riesgo(p_cliente_id=18)
- prior state `clientes` (1 of 20 rows):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- prior state `cuentas` (3 of 51 rows):
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=0, fecha_ultimo_pago=2025-10-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=0, fecha_ultimo_pago=NULL
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] rows=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[18] rows=3
- result: return='D'
- state changes: (no changes)

### Observation cba1c401 (traffic, path 16d518edd72d)
- clock (SYSDATE): 2026-02-10 10:02:56
- call: fn_categoria_riesgo(p_cliente_id=16)
- prior state `clientes` (1 of 20 rows):
    id=16, nombre='Pablo Tapia', segmento='PYME'
- prior state `cuentas` (3 of 51 rows):
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=39000, fecha_ultimo_pago=2026-02-06
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[16] rows=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[16] rows=3
- result: return='C'
- state changes: (no changes)

### Observation 19ace1cb (traffic, path 16d518edd72d)
- clock (SYSDATE): 2026-03-16 09:12:49
- call: fn_categoria_riesgo(p_cliente_id=18)
- prior state `clientes` (1 of 20 rows):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- prior state `cuentas` (3 of 51 rows):
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2312099.05, saldo_favor=0, fecha_ultimo_pago=2026-02-26
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1537280.85, saldo_favor=0, fecha_ultimo_pago=2026-03-13
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1362803.46, saldo_favor=0, fecha_ultimo_pago=2026-03-06
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] rows=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[18] rows=3
- result: return='D'
- state changes: (no changes)

### Observation 421065dd (traffic, path 35bede616b48)
- clock (SYSDATE): 2026-01-06 13:39:07
- call: fn_categoria_riesgo(p_cliente_id=22)
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[22] rows=0
- result: return='X'
- state changes: (no changes)

### Observation 4640dac4 (traffic, path 35bede616b48)
- clock (SYSDATE): 2026-02-05 09:29:53
- call: fn_categoria_riesgo(p_cliente_id=21)
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[21] rows=0
- result: return='X'
- state changes: (no changes)

### Observation ff8f8faa (traffic, path 35bede616b48)
- clock (SYSDATE): 2026-03-09 14:04:40
- call: fn_categoria_riesgo(p_cliente_id=21)
- executed SQL (10046 trace):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[21] rows=0
- result: return='X'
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
