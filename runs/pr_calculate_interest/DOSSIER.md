# Dossier: pr_calculate_interest

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_calculate_interest(p_account_id IN NUMBER, p_interest OUT NUMBER)`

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

TABLE movements (
  id NUMBER(12,0) NOT NULL,
  account_id NUMBER(10,0) NOT NULL,
  kind VARCHAR2(12) NOT NULL,
  amount NUMBER(14,2) NOT NULL,
  event_date DATE NOT NULL,
  PRIMARY KEY (id)
)

TABLE tbl_rates (
  kind VARCHAR2(10) NOT NULL,
  amount_min NUMBER(14,2) NOT NULL,
  amount_max NUMBER(14,2) NOT NULL,
  annual_rate NUMBER(6,4) NOT NULL,
  PRIMARY KEY (kind, amount_min)
)
```
Sequences: seq_movements

## Corpus: 157 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| 9ac822759e49 | 71 |
| 92979db24a89 | 70 |
| 34a05ceffe90 | 9 |
| 72cf6ff19a01 | 6 |
| 63c5feece00f | 1 |

## Representative sample

### Observation e41b039c (traffic, path 9ac822759e49)
- clock (SYSDATE): 2026-01-06 18:40:00; sequences start at: seq_movements=25000
- call: pr_calculate_interest(p_account_id=112)
- prior state `accounts` (1 of 51 rows):
    id=112, customer_id=3, kind='CONSUMER', status='OVERDUE', debt_balance=5273000, credit_balance=0, last_payment_date=2025-11-22
- prior state `tbl_rates` (3 of 7 rows):
    kind='CONSUMER', amount_min=0, amount_max=1000000, annual_rate=0.245
    kind='CONSUMER', amount_min=1000000, amount_max=5000000, annual_rate=0.1875
    kind='CONSUMER', amount_min=5000000, amount_max=50000000, annual_rate=0.152
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[112] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['CONSUMER', 5273000, 5273000] rows=1
    3. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B3 + :B2 WHERE ID = :B1 binds=[100187, 19035.53, 112] rows=1
    4. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'INTEREST', :B1 , SYSDATE) binds=[112, 100187] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'VAT', :B1 , SYSDATE) binds=[112, 19035.53] rows=1
- result: p_interest=119222.53
- state changes: UPDATE accounts [112] debt_balance=5392222.53; INSERT movements id=25000, account_id=112, kind='INTEREST', amount=100187, event_date=2026-01-06 18:40:00; INSERT movements id=25001, account_id=112, kind='VAT', amount=19035.53, event_date=2026-01-06 18:40:00

### Observation a9a6ddfa (traffic, path 9ac822759e49)
- clock (SYSDATE): 2026-01-26 18:56:00; sequences start at: seq_movements=179000
- call: pr_calculate_interest(p_account_id=105)
- prior state `accounts` (1 of 51 rows):
    id=105, customer_id=1, kind='CONSUMER', status='OVERDUE', debt_balance=521726, credit_balance=0, last_payment_date=2026-01-13
- prior state `tbl_rates` (3 of 7 rows):
    kind='CONSUMER', amount_min=0, amount_max=1000000, annual_rate=0.245
    kind='CONSUMER', amount_min=1000000, amount_max=5000000, annual_rate=0.1875
    kind='CONSUMER', amount_min=5000000, amount_max=50000000, annual_rate=0.152
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[105] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['CONSUMER', 521726, 521726] rows=1
    3. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B3 + :B2 WHERE ID = :B1 binds=[15977.86, 3035.79, 105] rows=1
    4. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'INTEREST', :B1 , SYSDATE) binds=[105, 15977.86] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'VAT', :B1 , SYSDATE) binds=[105, 3035.79] rows=1
- result: p_interest=19013.65
- state changes: UPDATE accounts [105] debt_balance=540739.65; INSERT movements id=179000, account_id=105, kind='INTEREST', amount=15977.86, event_date=2026-01-26 18:56:00; INSERT movements id=179001, account_id=105, kind='VAT', amount=3035.79, event_date=2026-01-26 18:56:00

### Observation af4b8b0c (traffic, path 9ac822759e49)
- clock (SYSDATE): 2026-03-02 18:15:00; sequences start at: seq_movements=448000
- call: pr_calculate_interest(p_account_id=121)
- prior state `accounts` (1 of 51 rows):
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=172767.16, credit_balance=0, last_payment_date=2026-02-27
- prior state `tbl_rates` (2 of 7 rows):
    kind='REVOLVING', amount_min=0, amount_max=500000, annual_rate=0.33
    kind='REVOLVING', amount_min=500000, amount_max=3000000, annual_rate=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[121] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['REVOLVING', 172767.16, 172767.16] rows=1
    3. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B3 + :B2 WHERE ID = :B1 binds=[7126.65, 1354.06, 121] rows=1
    4. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'INTEREST', :B1 , SYSDATE) binds=[121, 7126.65] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'VAT', :B1 , SYSDATE) binds=[121, 1354.06] rows=1
- result: p_interest=8480.71
- state changes: UPDATE accounts [121] debt_balance=181247.87; INSERT movements id=448000, account_id=121, kind='INTEREST', amount=7126.65, event_date=2026-03-02 18:15:00; INSERT movements id=448001, account_id=121, kind='VAT', amount=1354.06, event_date=2026-03-02 18:15:00

### Observation 9902990c (traffic, path 92979db24a89)
- clock (SYSDATE): 2026-01-05 18:40:00; sequences start at: seq_movements=17000
- call: pr_calculate_interest(p_account_id=104)
- prior state `accounts` (1 of 51 rows):
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[104] rows=1
- result: p_interest=0
- state changes: (no changes)

### Observation 2ca91763 (traffic, path 92979db24a89)
- clock (SYSDATE): 2026-02-12 18:03:00; sequences start at: seq_movements=314000
- call: pr_calculate_interest(p_account_id=149)
- prior state `accounts` (1 of 51 rows):
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-11
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[149] rows=1
- result: p_interest=0
- state changes: (no changes)

### Observation db5a700f (traffic, path 92979db24a89)
- clock (SYSDATE): 2026-03-07 18:59:00; sequences start at: seq_movements=493000
- call: pr_calculate_interest(p_account_id=119)
- prior state `accounts` (1 of 51 rows):
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[119] rows=1
- result: p_interest=0
- state changes: (no changes)

### Observation 1877dba2 (traffic, path 34a05ceffe90)
- clock (SYSDATE): 2026-01-22 18:28:00; sequences start at: seq_movements=152000
- call: pr_calculate_interest(p_account_id=908)
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[908] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 019cedb5 (traffic, path 34a05ceffe90)
- clock (SYSDATE): 2026-02-21 18:09:00; sequences start at: seq_movements=385000
- call: pr_calculate_interest(p_account_id=976)
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[976] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 50f54530 (traffic, path 34a05ceffe90)
- clock (SYSDATE): 2026-03-23 18:57:00; sequences start at: seq_movements=610000
- call: pr_calculate_interest(p_account_id=933)
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[933] rows=0
- result: ERROR -1403: no data found
- state changes: (no changes)

### Observation 40412b06 (traffic, path 72cf6ff19a01)
- clock (SYSDATE): 2026-01-05 18:07:00; sequences start at: seq_movements=16000
- call: pr_calculate_interest(p_account_id=128)
- prior state `accounts` (1 of 51 rows):
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
- prior state `tbl_rates` (2 of 7 rows):
    kind='REVOLVING', amount_min=0, amount_max=500000, annual_rate=0.33
    kind='REVOLVING', amount_min=500000, amount_max=3000000, annual_rate=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[128] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['REVOLVING', 3137000, 3137000] rows=0
- result: ERROR -20010: No rate tier configured for REVOLVING
- state changes: (no changes)

### Observation 61c48082 (traffic, path 72cf6ff19a01)
- clock (SYSDATE): 2026-01-28 18:15:00; sequences start at: seq_movements=197000
- call: pr_calculate_interest(p_account_id=118)
- prior state `accounts` (1 of 51 rows):
    id=118, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3373000, credit_balance=0, last_payment_date=2025-11-18
- prior state `tbl_rates` (2 of 7 rows):
    kind='REVOLVING', amount_min=0, amount_max=500000, annual_rate=0.33
    kind='REVOLVING', amount_min=500000, amount_max=3000000, annual_rate=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[118] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['REVOLVING', 3373000, 3373000] rows=0
- result: ERROR -20010: No rate tier configured for REVOLVING
- state changes: (no changes)

### Observation de2459d6 (traffic, path 72cf6ff19a01)
- clock (SYSDATE): 2026-02-10 18:53:00; sequences start at: seq_movements=295000
- call: pr_calculate_interest(p_account_id=101)
- prior state `accounts` (1 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=3437000, credit_balance=0, last_payment_date=2025-12-09
- prior state `tbl_rates` (2 of 7 rows):
    kind='REVOLVING', amount_min=0, amount_max=500000, annual_rate=0.33
    kind='REVOLVING', amount_min=500000, amount_max=3000000, annual_rate=0.2975
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[101] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['REVOLVING', 3437000, 3437000] rows=0
- result: ERROR -20010: No rate tier configured for REVOLVING
- state changes: (no changes)

### Observation 5a83c521 (probe, path 63c5feece00f)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_movements=508000
- call: pr_calculate_interest(p_account_id=102)
- prior state `accounts` (1 of 51 rows):
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=13060350, credit_balance=0, last_payment_date=2025-12-25
- prior state `tbl_rates` (2 of 7 rows):
    kind='MORTGAGE', amount_min=0, amount_max=20000000, annual_rate=0.065
    kind='MORTGAGE', amount_min=10000000, amount_max=200000000, annual_rate=0.059
- executed SQL (10046 trace):
    1. SELECT * FROM ACCOUNTS WHERE ID = :B1 binds=[102] rows=1
    2. SELECT ANNUAL_RATE FROM TBL_RATES WHERE KIND = :B2 AND :B1 >= AMOUNT_MIN AND :B1 < AMOUNT_MAX binds=['MORTGAGE', 13060350, 13060350] rows=1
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
