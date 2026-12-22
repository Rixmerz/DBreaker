# Dossier: pkg_teller.withdraw

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pkg_teller.withdraw(p_account_id IN NUMBER, p_amount IN NUMBER, p_balance OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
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

TABLE withdrawals (
  id NUMBER(12,0) NOT NULL,
  account_id NUMBER(10,0) NOT NULL,
  amount NUMBER(14,2) NOT NULL,
  charge NUMBER(14,2) NOT NULL,
  event_date DATE NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_withdrawals

## Corpus: 510 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| f952e966e5a3 | 277 |
| fb31ac509d4a | 190 |
| 5cf51f5cea24 | 23 |
| ea00d6b12ba6 | 13 |
| 1918a0ef9576 | 7 |

## Representative sample

### Observation 86b8a876 (traffic, path f952e966e5a3)
- database session 0b73430b, step 0 (new session)
- clock (SYSDATE): 2026-01-05 10:01:00; sequences start at: seq_withdrawals=30000
- call: pkg_teller.withdraw(p_account_id=138, p_amount=100000)
- prior state `accounts` (19 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='CURRENT', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=2188000, credit_balance=0, last_payment_date=2025-12-09
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=7443350, credit_balance=0, last_payment_date=2025-11-09
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=6230990, credit_balance=0, last_payment_date=2025-10-27
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=2962350, credit_balance=0, last_payment_date=2025-12-27
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=3000000, last_payment_date=2026-01-03
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3580350, credit_balance=0, last_payment_date=2025-12-24
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=3000000, last_payment_date=2025-12-17
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='OVERDUE', debt_balance=3826000, credit_balance=3000000, last_payment_date=2025-11-23
    id=140, customer_id=16, kind='REVOLVING', status='CURRENT', debt_balance=1586000, credit_balance=0, last_payment_date=2025-12-12
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=3001350, last_payment_date=2025-11-27
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=4878350, credit_balance=0, last_payment_date=2025-11-27
    id=146, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[138] rows=1
    2. UPDATE ACCOUNTS SET CREDIT_BALANCE = CREDIT_BALANCE - :B3 - :B2 WHERE ID = :B1 binds=[100000, 0, 138] rows=1
    3. INSERT INTO WITHDRAWALS (ID, ACCOUNT_ID, AMOUNT, CHARGE, EVENT_DATE) VALUES (SEQ_WITHDRAWALS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[138, 100000, 0] rows=1
- result: p_balance=2900000
- state changes: UPDATE accounts [138] credit_balance=2900000; INSERT withdrawals id=30000, account_id=138, amount=100000, charge=0, event_date=2026-01-05 10:01:00

### Observation 0a56b093 (traffic, path f952e966e5a3)
- database session 4021b6c2, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-01-29 12:58:00; sequences start at: seq_withdrawals=68100
- call: pkg_teller.withdraw(p_account_id=103, p_amount=200000)
- prior state `accounts` (19 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='CURRENT', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=103, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=102874350, credit_balance=234700, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=2188000, credit_balance=0, last_payment_date=2025-12-09
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=7443350, credit_balance=0, last_payment_date=2025-11-09
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=6230990, credit_balance=0, last_payment_date=2025-10-27
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=2962350, credit_balance=0, last_payment_date=2025-12-27
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2790000, last_payment_date=2026-01-03
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3580350, credit_balance=0, last_payment_date=2025-12-24
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2780000, last_payment_date=2025-12-17
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=140, customer_id=16, kind='REVOLVING', status='CURRENT', debt_balance=1586000, credit_balance=0, last_payment_date=2025-12-12
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=2921050, last_payment_date=2025-11-27
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=4878350, credit_balance=0, last_payment_date=2025-11-27
    id=146, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[103] rows=1
    2. UPDATE ACCOUNTS SET CREDIT_BALANCE = CREDIT_BALANCE - :B3 - :B2 WHERE ID = :B1 binds=[200000, 0, 103] rows=1
    3. INSERT INTO WITHDRAWALS (ID, ACCOUNT_ID, AMOUNT, CHARGE, EVENT_DATE) VALUES (SEQ_WITHDRAWALS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[103, 200000, 0] rows=1
- result: p_balance=34700
- state changes: UPDATE accounts [103] credit_balance=34700; INSERT withdrawals id=68100, account_id=103, amount=200000, charge=0, event_date=2026-01-29 12:58:00

### Observation e0b6c5fc (traffic, path f952e966e5a3)
- database session 2d6e52c1, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-03-02 15:01:00; sequences start at: seq_withdrawals=113300
- call: pkg_teller.withdraw(p_account_id=147, p_amount=200000)
- prior state `accounts` (19 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='CURRENT', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=2188000, credit_balance=0, last_payment_date=2025-12-09
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=7443350, credit_balance=0, last_payment_date=2025-11-09
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=6230990, credit_balance=0, last_payment_date=2025-10-27
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=2962350, credit_balance=0, last_payment_date=2025-12-27
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2170000, last_payment_date=2026-01-03
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3580350, credit_balance=0, last_payment_date=2025-12-24
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2039400, last_payment_date=2025-12-17
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=140, customer_id=16, kind='REVOLVING', status='CURRENT', debt_balance=1586000, credit_balance=0, last_payment_date=2025-12-12
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=2921050, last_payment_date=2025-11-27
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=4878350, credit_balance=0, last_payment_date=2025-11-27
    id=146, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=4444350, credit_balance=2780000, last_payment_date=2025-10-26
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[147] rows=1
    2. UPDATE ACCOUNTS SET CREDIT_BALANCE = CREDIT_BALANCE - :B3 - :B2 WHERE ID = :B1 binds=[200000, 0, 147] rows=1
    3. INSERT INTO WITHDRAWALS (ID, ACCOUNT_ID, AMOUNT, CHARGE, EVENT_DATE) VALUES (SEQ_WITHDRAWALS.NEXTVAL, :B3 , :B2 , :B1 , SYSDATE) binds=[147, 200000, 0] rows=1
- result: p_balance=2580000
- state changes: UPDATE accounts [147] credit_balance=2580000; INSERT withdrawals id=113300, account_id=147, amount=200000, charge=0, event_date=2026-03-02 15:01:00

### Observation 1fdb1769 (traffic, path fb31ac509d4a)
- database session 818643ca, step 0 (new session)
- clock (SYSDATE): 2026-01-06 10:52:00; sequences start at: seq_withdrawals=32000
- call: pkg_teller.withdraw(p_account_id=131, p_amount=100000)
- prior state `accounts` (1 of 51 rows):
    id=131, customer_id=11, kind='REVOLVING', status='CURRENT', debt_balance=979000, credit_balance=34990, last_payment_date=2025-12-11
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[131] rows=1
- result: ERROR -20052: Insufficient balance
- state changes: (no changes)

### Observation 390fc70f (traffic, path fb31ac509d4a)
- database session 99324e14, step 0 (new session)
- clock (SYSDATE): 2026-02-10 11:45:00; sequences start at: seq_withdrawals=84000
- call: pkg_teller.withdraw(p_account_id=137, p_amount=10000)
- prior state `accounts` (1 of 51 rows):
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[137] rows=1
- result: ERROR -20052: Insufficient balance
- state changes: (no changes)

### Observation bbcb0de6 (traffic, path fb31ac509d4a)
- database session 4e976162, step 2 (same session as the previous step)
- clock (SYSDATE): 2026-03-09 11:43:00; sequences start at: seq_withdrawals=123200
- call: pkg_teller.withdraw(p_account_id=103, p_amount=150000)
- prior state `accounts` (1 of 51 rows):
    id=103, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=102874350, credit_balance=4700, last_payment_date=2025-11-25
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[103] rows=1
- result: ERROR -20052: Insufficient balance
- state changes: (no changes)

### Observation f2590832 (traffic, path 5cf51f5cea24)
- database session 66f0bfb3, step 2 (same session as the previous step)
- clock (SYSDATE): 2026-01-09 15:23:00; sequences start at: seq_withdrawals=39200
- call: pkg_teller.withdraw(p_account_id=145, p_amount=-1000)
- executed SQL: (none)
- result: ERROR -20050: Invalid amount
- state changes: (no changes)

### Observation 7b608a89 (traffic, path 5cf51f5cea24)
- database session fce938b4, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-01-29 12:38:00; sequences start at: seq_withdrawals=69100
- call: pkg_teller.withdraw(p_account_id=138, p_amount=-1000)
- executed SQL: (none)
- result: ERROR -20050: Invalid amount
- state changes: (no changes)

### Observation 6448d147 (traffic, path 5cf51f5cea24)
- database session f9ece55f, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-02-27 16:01:00; sequences start at: seq_withdrawals=110100
- call: pkg_teller.withdraw(p_account_id=102, p_amount=0)
- executed SQL: (none)
- result: ERROR -20050: Invalid amount
- state changes: (no changes)

### Observation 3f2f1cbc (traffic, path ea00d6b12ba6)
- database session 0585610e, step 2 (same session as the previous step)
- clock (SYSDATE): 2026-01-08 12:24:00; sequences start at: seq_withdrawals=37200
- call: pkg_teller.withdraw(p_account_id=129, p_amount=200000)
- executed SQL: (none)
- result: ERROR -20051: Session cap exceeded
- state changes: (no changes)

### Observation 4585dffa (traffic, path ea00d6b12ba6)
- database session 488da19f, step 4 (same session as the previous step)
- clock (SYSDATE): 2026-02-25 14:55:00; sequences start at: seq_withdrawals=103400
- call: pkg_teller.withdraw(p_account_id=114, p_amount=150000)
- executed SQL: (none)
- result: ERROR -20051: Session cap exceeded
- state changes: (no changes)

### Observation 8f7937df (probe, path ea00d6b12ba6)
- database session 1dd1b915, step 4 (same session as the previous step)
- clock (SYSDATE): 2026-01-15 12:12:00; sequences start at: seq_withdrawals=538400
- call: pkg_teller.withdraw(p_account_id=102, p_amount=0.001)
- executed SQL: (none)
- result: ERROR -20051: Session cap exceeded
- state changes: (no changes)

### Observation 80d4f1b6 (traffic, path 1918a0ef9576)
- database session b4480fd8, step 3 (same session as the previous step)
- clock (SYSDATE): 2026-01-30 13:23:00; sequences start at: seq_withdrawals=70300
- call: pkg_teller.withdraw(p_account_id=902, p_amount=100000)
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[902] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 7a355089 (traffic, path 1918a0ef9576)
- database session 3fc12a64, step 5 (same session as the previous step)
- clock (SYSDATE): 2026-02-13 11:52:00; sequences start at: seq_withdrawals=88500
- call: pkg_teller.withdraw(p_account_id=948, p_amount=10000)
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[948] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 1d588653 (traffic, path 1918a0ef9576)
- database session a8c07cb2, step 1 (same session as the previous step)
- clock (SYSDATE): 2026-03-25 09:31:00; sequences start at: seq_withdrawals=145100
- call: pkg_teller.withdraw(p_account_id=937, p_amount=100000)
- executed SQL (10046 trace):
    1. SELECT CREDIT_BALANCE FROM ACCOUNTS WHERE ID = :B1 binds=[937] rows=0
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
