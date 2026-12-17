# Dossier: pr_resumen_cliente

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_resumen_cliente(p_cliente_id IN INTEGER, p_desde IN DATE, p_resumen OUT VARCHAR2, p_categoria OUT VARCHAR2)`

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

TABLE movimientos (
  id NUMBER(12,0) NOT NULL,
  cuenta_id NUMBER(10,0) NOT NULL,
  tipo VARCHAR2(12) NOT NULL,
  monto NUMBER(14,2) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)

TABLE reportes (
  id NUMBER(12,0) NOT NULL,
  cliente_id NUMBER(10,0) NOT NULL,
  generado DATE NOT NULL,
  categoria VARCHAR2(20) NOT NULL,
  texto VARCHAR2 NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_reportes

## Corpus: 126 observations, 2 distinct paths according to the trace

| path | observations |
| --- | --- |
| b95efe2a4f86 | 115 |
| dc76b81c0abb | 11 |

## Representative sample

### Observation 7dbf3e1f (traffic, path b95efe2a4f86)
- clock (SYSDATE): 2026-01-05 09:28:00; sequences start at: seq_reportes=63000
- call: pr_resumen_cliente(p_cliente_id=5, p_desde=2025-12-01)
- prior state `clientes` (1 of 20 rows):
    id=5, nombre='Elisa Mora', segmento='PERSONA'
- prior state `cuentas` (3 of 51 rows):
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=59947000, saldo_favor=600000, fecha_ultimo_pago=2025-11-13
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3589000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2107000, saldo_favor=3000000, fecha_ultimo_pago=2025-11-14
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[5] rows=1
    2. SELECT C.TIPO, COUNT(*) AS N, SUM(C.SALDO_DEUDA) AS DEUDA, MAX(C.SALDO_DEUDA) AS MAYOR FROM CUENTAS C JOIN CLIENTES K ON K.ID = C.CLIENTE_ID WHERE K.ID = :B1 AND C.ESTADO <> 'BLOQUEADA' GROUP BY C.TIPO ORDER BY C.TIPO binds=[5] rows=2
    3. SELECT COUNT(*), NVL(SUM(M.MONTO), 0) FROM MOVIMIENTOS M JOIN CUENTAS C ON C.ID = M.CUENTA_ID WHERE C.CLIENTE_ID = :B2 AND M.TIPO = 'PAGO' AND M.FECHA >= :B1 binds=[5, 2025-12-01] rows=1
    4. SELECT DECODE(:B1 , 'PYME', 'EMPRESA', 'PERSONA', 'NATURAL', 'OTRO') FROM DUAL binds=['PERSONA'] rows=1
    5. INSERT INTO REPORTES (ID, CLIENTE_ID, GENERADO, CATEGORIA, TEXTO) VALUES (SEQ_REPORTES.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[5, 'NATURAL-RIESGO', 'ELISA_MORA [PERSONA] al 05-JAN-2026; CONSUMO:2x   5696000; HIPOTEC:1x  59947000; pagos=0 por 0'] rows=1
- result: p_resumen='ELISA_MORA [PERSONA] al 05-JAN-2026; CONSUMO:2x   5696000; HIPOTEC:1x  59947000; pagos=0 por 0', p_categoria='NATURAL-RIESGO'
- state changes: INSERT reportes id=63000, cliente_id=5, generado=2026-01-05 09:28:00, categoria='NATURAL-RIESGO', texto='ELISA_MORA [PERSONA] al 05-JAN-2026; CONSUMO:2x   5696000; HIPOTEC:1x  59947000; pagos=0 por 0'

### Observation a821d1d3 (traffic, path b95efe2a4f86)
- clock (SYSDATE): 2026-02-02 10:59:00; sequences start at: seq_reportes=150000
- call: pr_resumen_cliente(p_cliente_id=18, p_desde=2025-12-01)
- prior state `clientes` (1 of 20 rows):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- prior state `cuentas` (3 of 51 rows):
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4344350, saldo_favor=3000000, fecha_ultimo_pago=2026-01-30
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2147000, saldo_favor=600000, fecha_ultimo_pago=2026-01-08
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] rows=1
    2. SELECT C.TIPO, COUNT(*) AS N, SUM(C.SALDO_DEUDA) AS DEUDA, MAX(C.SALDO_DEUDA) AS MAYOR FROM CUENTAS C JOIN CLIENTES K ON K.ID = C.CLIENTE_ID WHERE K.ID = :B1 AND C.ESTADO <> 'BLOQUEADA' GROUP BY C.TIPO ORDER BY C.TIPO binds=[18] rows=2
    3. SELECT COUNT(*), NVL(SUM(M.MONTO), 0) FROM MOVIMIENTOS M JOIN CUENTAS C ON C.ID = M.CUENTA_ID WHERE C.CLIENTE_ID = :B2 AND M.TIPO = 'PAGO' AND M.FECHA >= :B1 binds=[18, 2025-12-01] rows=1
    4. SELECT DECODE(:B1 , 'PYME', 'EMPRESA', 'PERSONA', 'NATURAL', 'OTRO') FROM DUAL binds=['PERSONA'] rows=1
    5. INSERT INTO REPORTES (ID, CLIENTE_ID, GENERADO, CATEGORIA, TEXTO) VALUES (SEQ_REPORTES.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[18, 'NATURAL', 'SERGIO_LEON [PERSONA] al 02-FEB-2026; CONSUMO:2x   9449350; TARJETA:1x   2147000; pagos=4 por 120000'] rows=1
- result: p_resumen='SERGIO_LEON [PERSONA] al 02-FEB-2026; CONSUMO:2x   9449350; TARJETA:1x   2147000; pagos=4 por 120000', p_categoria='NATURAL'
- state changes: INSERT reportes id=150000, cliente_id=18, generado=2026-02-02 10:59:00, categoria='NATURAL', texto='SERGIO_LEON [PERSONA] al 02-FEB-2026; CONSUMO:2x   9449350; TARJETA:1x   2147000; pagos=4 por 120000'

### Observation 528d4d3e (traffic, path b95efe2a4f86)
- clock (SYSDATE): 2026-03-03 13:01:00; sequences start at: seq_reportes=234000
- call: pr_resumen_cliente(p_cliente_id=15, p_desde=2025-12-01)
- prior state `clientes` (1 of 20 rows):
    id=15, nombre='Olga Reyes', segmento='PERSONA'
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[15] rows=1
    2. SELECT C.TIPO, COUNT(*) AS N, SUM(C.SALDO_DEUDA) AS DEUDA, MAX(C.SALDO_DEUDA) AS MAYOR FROM CUENTAS C JOIN CLIENTES K ON K.ID = C.CLIENTE_ID WHERE K.ID = :B1 AND C.ESTADO <> 'BLOQUEADA' GROUP BY C.TIPO ORDER BY C.TIPO binds=[15] rows=0
    3. SELECT COUNT(*), NVL(SUM(M.MONTO), 0) FROM MOVIMIENTOS M JOIN CUENTAS C ON C.ID = M.CUENTA_ID WHERE C.CLIENTE_ID = :B2 AND M.TIPO = 'PAGO' AND M.FECHA >= :B1 binds=[15, 2025-12-01] rows=1
    4. SELECT DECODE(:B1 , 'PYME', 'EMPRESA', 'PERSONA', 'NATURAL', 'OTRO') FROM DUAL binds=['PERSONA'] rows=1
    5. INSERT INTO REPORTES (ID, CLIENTE_ID, GENERADO, CATEGORIA, TEXTO) VALUES (SEQ_REPORTES.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[15, 'NATURAL', 'OLGA_REYES [PERSONA] al 03-MAR-2026; pagos=0 por 0'] rows=1
- result: p_resumen='OLGA_REYES [PERSONA] al 03-MAR-2026; pagos=0 por 0', p_categoria='NATURAL'
- state changes: INSERT reportes id=234000, cliente_id=15, generado=2026-03-03 13:01:00, categoria='NATURAL', texto='OLGA_REYES [PERSONA] al 03-MAR-2026; pagos=0 por 0'

### Observation d51efb4c (traffic, path dc76b81c0abb)
- clock (SYSDATE): 2026-01-05 18:00:00; sequences start at: seq_reportes=62000
- call: pr_resumen_cliente(p_cliente_id=22, p_desde=2025-12-01)
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[22] rows=0
- result: ERROR -20060: Cliente 000022 no existe
- state changes: (no changes)

### Observation c3576114 (traffic, path dc76b81c0abb)
- clock (SYSDATE): 2026-01-27 17:03:00; sequences start at: seq_reportes=135000
- call: pr_resumen_cliente(p_cliente_id=22, p_desde=2026-01-01)
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[22] rows=0
- result: ERROR -20060: Cliente 000022 no existe
- state changes: (no changes)

### Observation 8d92e633 (traffic, path dc76b81c0abb)
- clock (SYSDATE): 2026-02-26 09:29:00; sequences start at: seq_reportes=219000
- call: pr_resumen_cliente(p_cliente_id=21, p_desde=2026-02-01)
- executed SQL (10046 trace):
    1. SELECT NOMBRE, SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[21] rows=0
- result: ERROR -20060: Cliente 000021 no existe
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
- `db.count("table", where={...})`, `db.sum/max/min/avg("table", "col", where={...})` (None if no rows)
- Joins: any read call accepts a "table alias" spec plus `join=[("other alias", {"a.col": "o.col"})]`
  (inner) and/or `left_join=[...]`; columns in where/order_by are then "alias.col", and each row is
  read as `r.alias.column` (a left-join miss gives NULL columns). Example:
  `for r in db.select_all("cuentas c", join=[("clientes k", {"k.id": "c.cliente_id"})], where={"k.segmento": s}, order_by=["c.id"])`
- GROUP BY: `for g in db.aggregate("movimientos m", group_by=["m.tipo"], aggs={"total": ("sum", "m.monto"),
  "n": ("count", "*")}, where={...}, having={"n__ge": 2}, order_by=["-total"])` -> rows `g.tipo`, `g.total`,
  `g.n` (aggregates: sum, count, min, max, avg; joins allowed; without group_by: one row)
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
`days_between(a, b)` (a - b in days), `extract(d, "day")` (parts: year, month, day, hour,
minute, second, isodow), `hour(d)` (0-23), `iso_dow(d)` (1=Monday..7=Sunday),
`length(s)` (LENGTH: '' and NULL -> NULL), `substr(s, start, n)` (Oracle SUBSTR), `to_char(x)` (Oracle implicit
number->text conversion, e.g. 0.5 -> '.5'), `abs`, `min`, `max` (LEAST/GREATEST: NULL if any is NULL),
`upper`, `lower`, `trim`, `ltrim(s[, chars])`, `rtrim(s[, chars])`, `replace(s, old[, new])`,
`instr(s, sub[, start[, occurrence]])`, `lpad(s, n[, pad])`, `rpad(s, n[, pad])`, `to_number(s)`,
`ceil`, `floor`, `sign`, `power(x, y)`, `mod(a, b)` (Oracle MOD), `nvl2(a, b, c)`,
`decode(x, s1, r1, ..., [default])` (NULL matches NULL), `to_char_date(d, "YYYY-MM-DD HH24:MI:SS")`
(masks YYYY YY MM MON DD DY HH24 HH MI SS), `to_date(s, mask)`, `months_between(a, b)`. Concatenate text with `+` or f-strings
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
