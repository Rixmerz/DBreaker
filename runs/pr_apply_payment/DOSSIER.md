# Dossier: pr_apply_payment

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_apply_payment(p_account_id IN NUMBER, p_amount IN NUMBER, p_final_balance OUT NUMBER)`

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
```
Sequences: seq_movements

## Corpus: 235 observations, 4 distinct paths according to the trace

| path | observations |
| --- | --- |
| ad9ed9e9c693 | 179 |
| 5dc3f54e8c9f | 31 |
| 295d455b65fb | 13 |
| 4fa1e89dcedc | 12 |

## Representative sample

### Observation 3ebe5f1a (traffic, path ad9ed9e9c693)
- clock (SYSDATE): 2026-01-05 09:20:09; sequences start at: seq_movements=10000
- call: pr_apply_payment(p_account_id=126, p_amount=1000)
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='CURRENT', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=13060350, credit_balance=0, last_payment_date=2025-12-25
    id=103, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=102874350, credit_balance=35000, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=1131000, credit_balance=0, last_payment_date=2025-11-02
    id=106, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=2803000, credit_balance=0, last_payment_date=2025-11-07
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=2188000, credit_balance=0, last_payment_date=2025-12-09
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1450000, credit_balance=0, last_payment_date=2026-01-04
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=715350, credit_balance=0, last_payment_date=2025-10-29
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=7443350, credit_balance=0, last_payment_date=2025-11-09
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=5273000, credit_balance=0, last_payment_date=2025-11-22
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=6230990, credit_balance=0, last_payment_date=2025-10-27
    id=114, customer_id=4, kind='MORTGAGE', status='CURRENT', debt_balance=54552000, credit_balance=0, last_payment_date=2025-11-15
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=59947000, credit_balance=0, last_payment_date=2025-11-13
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=2107000, credit_balance=0, last_payment_date=2025-11-14
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=3373000, credit_balance=0, last_payment_date=2025-11-18
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=2962350, credit_balance=0, last_payment_date=2025-12-27
    id=120, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=3321000, credit_balance=0, last_payment_date=2025-11-13
    id=121, customer_id=8, kind='REVOLVING', status='CURRENT', debt_balance=230990, credit_balance=0, last_payment_date=2025-11-10
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=4388000, credit_balance=6350, last_payment_date=2025-11-12
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=613000, credit_balance=0, last_payment_date=2025-12-02
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7053000, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-03
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=7838000, credit_balance=0, last_payment_date=2025-12-27
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
    id=129, customer_id=10, kind='MORTGAGE', status='CURRENT', debt_balance=118768000, credit_balance=0, last_payment_date=2025-12-28
    id=130, customer_id=10, kind='CONSUMER', status='CURRENT', debt_balance=7314990, credit_balance=0, last_payment_date=2025-12-09
    id=131, customer_id=11, kind='REVOLVING', status='CURRENT', debt_balance=979000, credit_balance=34990, last_payment_date=2025-12-11
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=45369000, credit_balance=0, last_payment_date=2025-11-12
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3580350, credit_balance=0, last_payment_date=2025-12-24
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-12-17
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=538990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='OVERDUE', debt_balance=3826000, credit_balance=0, last_payment_date=2025-11-23
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2119990, credit_balance=0, last_payment_date=2025-12-14
    id=140, customer_id=16, kind='REVOLVING', status='CURRENT', debt_balance=1586000, credit_balance=0, last_payment_date=2025-12-12
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='CURRENT', debt_balance=2595350, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=4878350, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='CURRENT', debt_balance=41444000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=1780990, credit_balance=0, last_payment_date=2025-11-23
    id=146, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='CURRENT', debt_balance=4444350, credit_balance=0, last_payment_date=2025-10-26
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=2167000, credit_balance=0, last_payment_date=NULL
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='CURRENT', debt_balance=6935000, credit_balance=0, last_payment_date=2025-11-05
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[126] rows=1
    2. UPDATE ACCOUNTS SET DEBT_BALANCE = :B4 , CREDIT_BALANCE = :B3 , STATUS = :B2 , LAST_PAYMENT_DATE = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 1000, 'CURRENT', 126] rows=1
    3. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'PAYMENT', :B1 , SYSDATE) binds=[126, 1000] rows=1
- result: p_final_balance=0
- state changes: UPDATE accounts [126] credit_balance=1000, last_payment_date=2026-01-05; INSERT movements id=10000, account_id=126, kind='PAYMENT', amount=1000, event_date=2026-01-05 09:20:09

### Observation c38b4ab3 (traffic, path ad9ed9e9c693)
- clock (SYSDATE): 2026-02-04 11:48:32; sequences start at: seq_movements=246000
- call: pr_apply_payment(p_account_id=137, p_amount=1000)
- prior state `accounts` (49 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=3437000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=10297101.84, credit_balance=0, last_payment_date=2026-01-26
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2348143.36, credit_balance=0, last_payment_date=2026-01-15
    id=107, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=2233683.13, credit_balance=0, last_payment_date=2025-12-09
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1234127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=3000, last_payment_date=2026-01-27
    id=110, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-03
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-01-19
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5733435.68, credit_balance=0, last_payment_date=2026-01-20
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=46763613.99, credit_balance=0, last_payment_date=2026-01-30
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=40788435, credit_balance=0, last_payment_date=2026-01-16
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=2356376, credit_balance=0, last_payment_date=2026-02-02
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-27
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-29
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
    id=120, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3326000, credit_balance=0, last_payment_date=2025-11-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=235990, credit_balance=0, last_payment_date=2025-11-10
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=79350, last_payment_date=2026-02-02
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-01-20
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7058000, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='OVERDUE', debt_balance=1794122, credit_balance=0, last_payment_date=2026-01-31
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=37000, last_payment_date=2026-01-27
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=8201441.24, credit_balance=0, last_payment_date=2025-12-27
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=2519235, credit_balance=0, last_payment_date=2026-01-07
    id=129, customer_id=10, kind='MORTGAGE', status='OVERDUE', debt_balance=119467891.78, credit_balance=0, last_payment_date=2025-12-28
    id=130, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=7598136.21, credit_balance=0, last_payment_date=2025-12-09
    id=132, customer_id=12, kind='MORTGAGE', status='OVERDUE', debt_balance=23809514.77, credit_balance=0, last_payment_date=2026-01-30
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1340707, credit_balance=0, last_payment_date=2026-01-29
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='OVERDUE', debt_balance=543990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2040964.2, credit_balance=0, last_payment_date=2026-01-08
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1218903, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='OVERDUE', debt_balance=2747306.69, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5019434.41, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41449000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=5225424.05, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1707198, credit_balance=0, last_payment_date=2026-02-04
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1768962, credit_balance=0, last_payment_date=2026-01-31
    id=149, customer_id=19, kind='MORTGAGE', status='OVERDUE', debt_balance=6010350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5231563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[137] rows=1
    2. UPDATE ACCOUNTS SET DEBT_BALANCE = :B4 , CREDIT_BALANCE = :B3 , STATUS = :B2 , LAST_PAYMENT_DATE = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 1000, 'CURRENT', 137] rows=1
    3. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'PAYMENT', :B1 , SYSDATE) binds=[137, 1000] rows=1
- result: p_final_balance=0
- state changes: UPDATE accounts [137] credit_balance=1000, last_payment_date=2026-02-04; INSERT movements id=246000, account_id=137, kind='PAYMENT', amount=1000, event_date=2026-02-04 11:48:32

### Observation 179e5b1d (traffic, path ad9ed9e9c693)
- clock (SYSDATE): 2026-03-06 13:25:46; sequences start at: seq_movements=482000
- call: pr_apply_payment(p_account_id=126, p_amount=1000)
- prior state `accounts` (49 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=2090935, credit_balance=0, last_payment_date=2026-02-27
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=29000, last_payment_date=2026-02-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2189018.5, credit_balance=0, last_payment_date=2026-02-23
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=11000, last_payment_date=2026-03-03
    id=108, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=1239127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-02-28
    id=110, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-03-05
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=45000, last_payment_date=2026-03-05
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5511328.64, credit_balance=0, last_payment_date=2026-02-27
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=28462199.37, credit_balance=0, last_payment_date=2026-02-24
    id=115, customer_id=5, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=9109250, last_payment_date=2026-03-03
    id=116, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=38000, last_payment_date=2026-03-02
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-03-04
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-12
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
    id=120, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=181247.87, credit_balance=0, last_payment_date=2026-02-27
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=80350, last_payment_date=2026-02-14
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-01-20
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7222581.38, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-11
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=57000, last_payment_date=2026-02-23
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=5825376.24, credit_balance=0, last_payment_date=2026-02-28
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=13000, last_payment_date=2026-02-14
    id=129, customer_id=10, kind='MORTGAGE', status='OVERDUE', debt_balance=88579288.78, credit_balance=0, last_payment_date=2026-02-05
    id=130, customer_id=10, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=49000, last_payment_date=2026-02-21
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-21
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1297644, credit_balance=0, last_payment_date=2026-02-23
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=32000, last_payment_date=2026-03-05
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-04
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='OVERDUE', debt_balance=1733165.2, credit_balance=0, last_payment_date=2026-03-04
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1277849.31, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=2350, last_payment_date=2026-02-26
    id=142, customer_id=16, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=71000, last_payment_date=2026-02-19
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5137923.82, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41817766.79, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2312099.05, credit_balance=0, last_payment_date=2026-02-26
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1609542.85, credit_balance=0, last_payment_date=2026-02-06
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1362803.46, credit_balance=0, last_payment_date=2026-03-06
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-11
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=4407945.19, credit_balance=0, last_payment_date=2026-03-06
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[126] rows=1
    2. UPDATE ACCOUNTS SET DEBT_BALANCE = :B4 , CREDIT_BALANCE = :B3 , STATUS = :B2 , LAST_PAYMENT_DATE = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 58000, 'CURRENT', 126] rows=1
    3. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'PAYMENT', :B1 , SYSDATE) binds=[126, 1000] rows=1
- result: p_final_balance=0
- state changes: UPDATE accounts [126] credit_balance=58000, last_payment_date=2026-03-06; INSERT movements id=482000, account_id=126, kind='PAYMENT', amount=1000, event_date=2026-03-06 13:25:46

### Observation a13d1886 (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-01-05 11:06:23; sequences start at: seq_movements=12000
- call: pr_apply_payment(p_account_id=138, p_amount=0)
- executed SQL: (none)
- result: ERROR -20003: Invalid amount
- state changes: (no changes)

### Observation a077cb32 (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-02-03 09:19:40; sequences start at: seq_movements=235000
- call: pr_apply_payment(p_account_id=115, p_amount=0)
- executed SQL: (none)
- result: ERROR -20003: Invalid amount
- state changes: (no changes)

### Observation ec87a79f (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-02-24 09:00:05; sequences start at: seq_movements=397000
- call: pr_apply_payment(p_account_id=118, p_amount=-100)
- executed SQL: (none)
- result: ERROR -20003: Invalid amount
- state changes: (no changes)

### Observation bce692bc (traffic, path 295d455b65fb)
- clock (SYSDATE): 2026-01-06 09:40:37; sequences start at: seq_movements=19000
- call: pr_apply_payment(p_account_id=104, p_amount=111492)
- prior state `accounts` (1 of 51 rows):
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[104] rows=1
- result: ERROR -20002: Account blocked
- state changes: (no changes)

### Observation 0555905e (traffic, path 295d455b65fb)
- clock (SYSDATE): 2026-01-26 09:45:27; sequences start at: seq_movements=172000
- call: pr_apply_payment(p_account_id=133, p_amount=16925294)
- prior state `accounts` (1 of 51 rows):
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[133] rows=1
- result: ERROR -20002: Account blocked
- state changes: (no changes)

### Observation 2f0a0d7f (traffic, path 295d455b65fb)
- clock (SYSDATE): 2026-02-16 13:08:43; sequences start at: seq_movements=338000
- call: pr_apply_payment(p_account_id=133, p_amount=30105136)
- prior state `accounts` (1 of 51 rows):
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[133] rows=1
- result: ERROR -20002: Account blocked
- state changes: (no changes)

### Observation 4c9c2350 (traffic, path 4fa1e89dcedc)
- clock (SYSDATE): 2026-01-14 09:06:23; sequences start at: seq_movements=82000
- call: pr_apply_payment(p_account_id=926, p_amount=1626000)
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[926] rows=0
- result: ERROR -20001: Account 926 does not exist
- state changes: (no changes)

### Observation 3dfb897c (traffic, path 4fa1e89dcedc)
- clock (SYSDATE): 2026-02-19 13:15:35; sequences start at: seq_movements=365000
- call: pr_apply_payment(p_account_id=952, p_amount=2352281)
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[952] rows=0
- result: ERROR -20001: Account 952 does not exist
- state changes: (no changes)

### Observation 580e2ce7 (traffic, path 4fa1e89dcedc)
- clock (SYSDATE): 2026-03-17 13:57:20; sequences start at: seq_movements=563000
- call: pr_apply_payment(p_account_id=904, p_amount=1552280.85)
- executed SQL (10046 trace):
    1. SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE binds=[904] rows=0
- result: ERROR -20001: Account 904 does not exist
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
