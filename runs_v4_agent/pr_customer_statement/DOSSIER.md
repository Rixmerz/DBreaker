# Dossier: pr_customer_statement

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_customer_statement(p_customer_id IN INTEGER, p_from IN DATE, p_summary OUT VARCHAR2, p_category OUT VARCHAR2)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE customers (
  id NUMBER(10,0) NOT NULL,
  name VARCHAR2(100) NOT NULL,
  segment VARCHAR2(10) NOT NULL,
  PRIMARY KEY (id)
)

TABLE accounts (
  id NUMBER(10,0) NOT NULL,
  customer_id NUMBER(10,0) NOT NULL,
  kind VARCHAR2(10) NOT NULL,
  status VARCHAR2(10) NOT NULL,
  debt_balance NUMBER(14,2) NOT NULL,
  credit_balance NUMBER(14,2) NOT NULL,
  last_payment_date DATE,
  PRIMARY KEY (id)
)

TABLE movements (
  id NUMBER(12,0) NOT NULL,
  account_id NUMBER(10,0) NOT NULL,
  kind VARCHAR2(12) NOT NULL,
  amount NUMBER(14,2) NOT NULL,
  event_date DATE NOT NULL,
  PRIMARY KEY (id)
)

TABLE reports (
  id NUMBER(12,0) NOT NULL,
  customer_id NUMBER(10,0) NOT NULL,
  generated DATE NOT NULL,
  category VARCHAR2(20) NOT NULL,
  body VARCHAR2 NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_reports

## Corpus: 140 observations, 2 distinct paths according to the trace

| path | observations |
| --- | --- |
| 8f2d9b806718 | 126 |
| 9867864a68a0 | 14 |

## Representative sample

### Observation 7dbf3e1f (traffic, path 8f2d9b806718)
- clock (SYSDATE): 2026-01-05 09:28:00; sequences start at: seq_reports=63000
- call: pr_customer_statement(p_customer_id=5, p_from=2025-12-01)
- prior state `customers` (1 of 20 rows):
    id=5, name='Ellen Moore', segment='RETAIL'
- prior state `accounts` (3 of 51 rows):
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=59947000, credit_balance=600000, last_payment_date=2025-11-13
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=2107000, credit_balance=3000000, last_payment_date=2025-11-14
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[5] rows=1
    2. SELECT C.KIND, COUNT(*) AS N, SUM(C.DEBT_BALANCE) AS DEBT, MAX(C.DEBT_BALANCE) AS MAYOR FROM ACCOUNTS C JOIN CUSTOMERS K ON K.ID = C.CUSTOMER_ID WHERE K.ID = :B1 AND C.STATUS <> 'BLOCKED' GROUP BY C.KIND ORDER BY C.KIND binds=[5] rows=2
    3. SELECT COUNT(*), NVL(SUM(M.AMOUNT), 0) FROM MOVEMENTS M JOIN ACCOUNTS C ON C.ID = M.ACCOUNT_ID WHERE C.CUSTOMER_ID = :B2 AND M.KIND = 'PAYMENT' AND M.EVENT_DATE >= :B1 binds=[5, 2025-12-01] rows=1
    4. SELECT DECODE(:B1 , 'SMB', 'BUSINESS', 'RETAIL', 'PERSONAL', 'OTHER') FROM DUAL binds=['RETAIL'] rows=1
    5. INSERT INTO REPORTS (ID, CUSTOMER_ID, GENERATED, CATEGORY, BODY) VALUES (SEQ_REPORTS.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[5, 'PERSONAL-RISK', 'ELLEN_MOORE [RETAIL] as of 05-JAN-2026; CONSUMER:2x   5696000; MORTGAGE:1x  59947000; payments=0 for 0'] rows=1
- result: p_summary='ELLEN_MOORE [RETAIL] as of 05-JAN-2026; CONSUMER:2x   5696000; MORTGAGE:1x  59947000; payments=0 for 0', p_category='PERSONAL-RISK'
- state changes: INSERT reports id=63000, customer_id=5, generated=2026-01-05 09:28:00, category='PERSONAL-RISK', body='ELLEN_MOORE [RETAIL] as of 05-JAN-2026; CONSUMER:2x   5696000; MORTGAGE:1x  59947000; payments=0 for 0'

### Observation 55b0cc07 (traffic, path 8f2d9b806718)
- clock (SYSDATE): 2026-02-03 09:53:00; sequences start at: seq_reports=157000
- call: pr_customer_statement(p_customer_id=3, p_from=2026-02-01)
- prior state `customers` (1 of 20 rows):
    id=3, name='Carol Stone', segment='RETAIL'
- prior state `accounts` (2 of 51 rows):
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=3000000, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=5178000, credit_balance=600000, last_payment_date=2026-02-03
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[3] rows=1
    2. SELECT C.KIND, COUNT(*) AS N, SUM(C.DEBT_BALANCE) AS DEBT, MAX(C.DEBT_BALANCE) AS MAYOR FROM ACCOUNTS C JOIN CUSTOMERS K ON K.ID = C.CUSTOMER_ID WHERE K.ID = :B1 AND C.STATUS <> 'BLOCKED' GROUP BY C.KIND ORDER BY C.KIND binds=[3] rows=1
    3. SELECT COUNT(*), NVL(SUM(M.AMOUNT), 0) FROM MOVEMENTS M JOIN ACCOUNTS C ON C.ID = M.ACCOUNT_ID WHERE C.CUSTOMER_ID = :B2 AND M.KIND = 'PAYMENT' AND M.EVENT_DATE >= :B1 binds=[3, 2026-02-01] rows=1
    4. SELECT DECODE(:B1 , 'SMB', 'BUSINESS', 'RETAIL', 'PERSONAL', 'OTHER') FROM DUAL binds=['RETAIL'] rows=1
    5. INSERT INTO REPORTS (ID, CUSTOMER_ID, GENERATED, CATEGORY, BODY) VALUES (SEQ_REPORTS.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[3, 'PERSONAL', 'CAROL_STONE [RETAIL] as of 03-FEB-2026; CONSUMER:1x   5178000; payments=1 for 75000'] rows=1
- result: p_summary='CAROL_STONE [RETAIL] as of 03-FEB-2026; CONSUMER:1x   5178000; payments=1 for 75000', p_category='PERSONAL'
- state changes: INSERT reports id=157000, customer_id=3, generated=2026-02-03 09:53:00, category='PERSONAL', body='CAROL_STONE [RETAIL] as of 03-FEB-2026; CONSUMER:1x   5178000; payments=1 for 75000'

### Observation 93310ac8 (traffic, path 8f2d9b806718)
- clock (SYSDATE): 2026-03-06 15:53:00; sequences start at: seq_reports=249000
- call: pr_customer_statement(p_customer_id=12, p_from=2026-03-01)
- prior state `customers` (1 of 20 rows):
    id=12, name='Lewis Parker', segment='SMB'
- prior state `accounts` (5 of 51 rows):
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=45274000, credit_balance=3000000, last_payment_date=2026-02-19
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=600000, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3485350, credit_balance=0, last_payment_date=2026-01-15
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=3095000, last_payment_date=2026-02-19
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=538990, credit_balance=600000, last_payment_date=2025-11-27
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[12] rows=1
    2. SELECT C.KIND, COUNT(*) AS N, SUM(C.DEBT_BALANCE) AS DEBT, MAX(C.DEBT_BALANCE) AS MAYOR FROM ACCOUNTS C JOIN CUSTOMERS K ON K.ID = C.CUSTOMER_ID WHERE K.ID = :B1 AND C.STATUS <> 'BLOCKED' GROUP BY C.KIND ORDER BY C.KIND binds=[12] rows=3
    3. SELECT COUNT(*), NVL(SUM(M.AMOUNT), 0) FROM MOVEMENTS M JOIN ACCOUNTS C ON C.ID = M.ACCOUNT_ID WHERE C.CUSTOMER_ID = :B2 AND M.KIND = 'PAYMENT' AND M.EVENT_DATE >= :B1 binds=[12, 2026-03-01] rows=1
    4. SELECT DECODE(:B1 , 'SMB', 'BUSINESS', 'RETAIL', 'PERSONAL', 'OTHER') FROM DUAL binds=['SMB'] rows=1
    5. INSERT INTO REPORTS (ID, CUSTOMER_ID, GENERATED, CATEGORY, BODY) VALUES (SEQ_REPORTS.NEXTVAL, :B3 , SYSDATE, :B2 , :B1 ) binds=[12, 'BUSINESS-RISK', 'LEWIS_PARKER [SMB] as of 06-MAR-2026; CONSUMER:2x   3485350; MORTGAGE:1x  45274000; REVOLVING:1x    538990; payments=0 for 0'] rows=1
- result: p_summary='LEWIS_PARKER [SMB] as of 06-MAR-2026; CONSUMER:2x   3485350; MORTGAGE:1x  45274000; REVOLVING:1x    538990; payments=0 for 0', p_category='BUSINESS-RISK'
- state changes: INSERT reports id=249000, customer_id=12, generated=2026-03-06 15:53:00, category='BUSINESS-RISK', body='LEWIS_PARKER [SMB] as of 06-MAR-2026; CONSUMER:2x   3485350; MORTGAGE:1x  45274000; REVOLVING:1x    538990; payments=0 for 0'

### Observation d51efb4c (traffic, path 9867864a68a0)
- clock (SYSDATE): 2026-01-05 18:00:00; sequences start at: seq_reports=62000
- call: pr_customer_statement(p_customer_id=22, p_from=2025-12-01)
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[22] rows=0
- result: ERROR -20060: Customer 000022 does not exist
- state changes: (no changes)

### Observation 8e23ea88 (traffic, path 9867864a68a0)
- clock (SYSDATE): 2026-02-11 18:27:00; sequences start at: seq_reports=178000
- call: pr_customer_statement(p_customer_id=21, p_from=2026-02-01)
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[21] rows=0
- result: ERROR -20060: Customer 000021 does not exist
- state changes: (no changes)

### Observation 2a7ce762 (traffic, path 9867864a68a0)
- clock (SYSDATE): 2026-03-02 18:50:00; sequences start at: seq_reports=230000
- call: pr_customer_statement(p_customer_id=22, p_from=2026-03-01)
- executed SQL (10046 trace):
    1. SELECT NAME, SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[22] rows=0
- result: ERROR -20060: Customer 000022 does not exist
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
  `for r in db.select_all("accounts c", join=[("customers k", {"k.id": "c.customer_id"})], where={"k.segment": s}, order_by=["c.id"])`
- GROUP BY: `for g in db.aggregate("movements m", group_by=["m.kind"], aggs={"total": ("sum", "m.amount"),
  "n": ("count", "*")}, where={...}, having={"n__ge": 2}, order_by=["-total"])` -> rows `g.kind`, `g.total`,
  `g.n` (aggregates: sum, count, min, max, avg; joins allowed; order_by/having may use output names or
  grouped columns). Several aggregates in one query, stored in a variable:
  `t = db.aggregate_one("movements m", aggs={"n": ("count", "*"), "s": ("sum", "m.amount")}, where={...})`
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
def handler(db, p_id, p_amount):
    c = db.select_one("accounts", where={"id": p_id})
    if c is None:
        fail(-20001, "Not found: " + to_char(p_id))
    db.update("accounts", where={"id": p_id}, values={"balance": db.col("balance") - p_amount})
    return {"p_balance": rnd(c.balance - p_amount, 2)}
```
