# Dossier: fn_risk_category

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`FUNCTION fn_risk_category(p_customer_id IN NUMBER) RETURN VARCHAR2`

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
```
Sequences: (none)

## Corpus: 268 observations, 2 distinct paths according to the trace

| path | observations |
| --- | --- |
| 4e7034dca473 | 240 |
| 025546737b93 | 28 |

## Representative sample

### Observation 2dc37b10 (traffic, path 4e7034dca473)
- clock (SYSDATE): 2026-01-05 09:25:09
- call: fn_risk_category(p_customer_id=18)
- prior state `customers` (1 of 20 rows):
    id=18, name='Simon Lyons', segment='RETAIL'
- prior state `accounts` (3 of 51 rows):
    id=146, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=4444350, credit_balance=0, last_payment_date=2025-10-26
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=2167000, credit_balance=0, last_payment_date=NULL
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[18] rows=1
    2. SELECT STATUS, DEBT_BALANCE FROM ACCOUNTS WHERE CUSTOMER_ID = :B1 binds=[18] rows=3
- result: return='D'
- state changes: (no changes)

### Observation cba1c401 (traffic, path 4e7034dca473)
- clock (SYSDATE): 2026-02-10 10:02:56
- call: fn_risk_category(p_customer_id=16)
- prior state `customers` (1 of 20 rows):
    id=16, name='Paul Taylor', segment='SMB'
- prior state `accounts` (3 of 51 rows):
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1218903, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=39000, last_payment_date=2026-02-06
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[16] rows=1
    2. SELECT STATUS, DEBT_BALANCE FROM ACCOUNTS WHERE CUSTOMER_ID = :B1 binds=[16] rows=3
- result: return='C'
- state changes: (no changes)

### Observation 19ace1cb (traffic, path 4e7034dca473)
- clock (SYSDATE): 2026-03-16 09:12:49
- call: fn_risk_category(p_customer_id=18)
- prior state `customers` (1 of 20 rows):
    id=18, name='Simon Lyons', segment='RETAIL'
- prior state `accounts` (3 of 51 rows):
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2312099.05, credit_balance=0, last_payment_date=2026-02-26
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1537280.85, credit_balance=0, last_payment_date=2026-03-13
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1362803.46, credit_balance=0, last_payment_date=2026-03-06
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[18] rows=1
    2. SELECT STATUS, DEBT_BALANCE FROM ACCOUNTS WHERE CUSTOMER_ID = :B1 binds=[18] rows=3
- result: return='D'
- state changes: (no changes)

### Observation 421065dd (traffic, path 025546737b93)
- clock (SYSDATE): 2026-01-06 13:39:07
- call: fn_risk_category(p_customer_id=22)
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[22] rows=0
- result: return='X'
- state changes: (no changes)

### Observation 4640dac4 (traffic, path 025546737b93)
- clock (SYSDATE): 2026-02-05 09:29:53
- call: fn_risk_category(p_customer_id=21)
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[21] rows=0
- result: return='X'
- state changes: (no changes)

### Observation ff8f8faa (traffic, path 025546737b93)
- clock (SYSDATE): 2026-03-09 14:04:40
- call: fn_risk_category(p_customer_id=21)
- executed SQL (10046 trace):
    1. SELECT SEGMENT FROM CUSTOMERS WHERE ID = :B1 binds=[21] rows=0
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
