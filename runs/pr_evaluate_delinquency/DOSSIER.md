# Dossier: pr_evaluate_delinquency

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_evaluate_delinquency(p_flagged OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE alerts (
  id NUMBER(12,0) NOT NULL,
  account_id NUMBER(10,0) NOT NULL,
  reason VARCHAR2(200) NOT NULL,
  event_date DATE NOT NULL,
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
```
Sequences: seq_alerts, seq_movements

## Corpus: 82 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| 995efa8fb96e | 65 |
| 422164edd934 | 10 |
| e99071e7a8de | 4 |
| f8ff122e7be2 | 2 |
| 7e332d51590e | 1 |

## Representative sample

### Observation 738c62fb (traffic, path 995efa8fb96e)
- clock (SYSDATE): 2026-01-06 23:30:00; sequences start at: seq_alerts=27000, seq_movements=27000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='CURRENT', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=13060350, credit_balance=0, last_payment_date=2025-12-25
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=102874350, credit_balance=35000, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='OVERDUE', debt_balance=1131000, credit_balance=0, last_payment_date=2025-11-02
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2803000, credit_balance=0, last_payment_date=2025-11-07
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=2228683.13, credit_balance=0, last_payment_date=2025-12-09
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1450000, credit_balance=0, last_payment_date=2026-01-04
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-06
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=7443350, credit_balance=0, last_payment_date=2025-11-09
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='OVERDUE', debt_balance=5392222.53, credit_balance=0, last_payment_date=2025-11-22
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=6230990, credit_balance=0, last_payment_date=2025-10-27
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=54552000, credit_balance=0, last_payment_date=2025-11-15
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=59947000, credit_balance=0, last_payment_date=2025-11-13
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=3589000, credit_balance=0, last_payment_date=NULL
    id=117, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=2107000, credit_balance=0, last_payment_date=2025-11-14
    id=118, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3373000, credit_balance=0, last_payment_date=2025-11-18
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=2962350, credit_balance=0, last_payment_date=2025-12-27
    id=120, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3321000, credit_balance=0, last_payment_date=2025-11-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=230990, credit_balance=0, last_payment_date=2025-11-10
    id=122, customer_id=8, kind='CONSUMER', status='OVERDUE', debt_balance=4388000, credit_balance=6350, last_payment_date=2025-11-12
    id=123, customer_id=9, kind='REVOLVING', status='OVERDUE', debt_balance=613000, credit_balance=0, last_payment_date=2025-12-02
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7053000, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='OVERDUE', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-01-05
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=7838000, credit_balance=0, last_payment_date=2025-12-27
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=3137000, credit_balance=0, last_payment_date=2025-12-08
    id=129, customer_id=10, kind='MORTGAGE', status='CURRENT', debt_balance=118768000, credit_balance=0, last_payment_date=2025-12-28
    id=130, customer_id=10, kind='CONSUMER', status='CURRENT', debt_balance=7314990, credit_balance=0, last_payment_date=2025-12-09
    id=131, customer_id=11, kind='REVOLVING', status='CURRENT', debt_balance=979000, credit_balance=34990, last_payment_date=2025-12-11
    id=132, customer_id=12, kind='MORTGAGE', status='OVERDUE', debt_balance=45369000, credit_balance=0, last_payment_date=2025-11-12
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=3580350, credit_balance=0, last_payment_date=2025-12-24
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-12-17
    id=136, customer_id=12, kind='REVOLVING', status='OVERDUE', debt_balance=538990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='OVERDUE', debt_balance=3826000, credit_balance=0, last_payment_date=2025-11-23
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2119990, credit_balance=0, last_payment_date=2025-12-14
    id=140, customer_id=16, kind='REVOLVING', status='CURRENT', debt_balance=1586000, credit_balance=0, last_payment_date=2025-12-12
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='OVERDUE', debt_balance=2595350, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=4878350, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41444000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='OVERDUE', debt_balance=1780990, credit_balance=0, last_payment_date=2025-11-23
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=5105000, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=4444350, credit_balance=0, last_payment_date=2025-10-26
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=2167000, credit_balance=0, last_payment_date=NULL
    id=149, customer_id=19, kind='MORTGAGE', status='OVERDUE', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=6935000, credit_balance=0, last_payment_date=2025-11-05
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=42
- result: p_flagged=0
- state changes: (no changes)

### Observation d3e60473 (traffic, path 995efa8fb96e)
- clock (SYSDATE): 2026-02-04 23:30:00; sequences start at: seq_alerts=252000, seq_movements=252000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=3437000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=10363475.24, credit_balance=0, last_payment_date=2026-01-26
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=103782201.01, credit_balance=35000, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2452067.69, credit_balance=0, last_payment_date=2026-01-15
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
    id=131, customer_id=11, kind='REVOLVING', status='OVERDUE', debt_balance=831443, credit_balance=34990, last_payment_date=2026-01-17
    id=132, customer_id=12, kind='MORTGAGE', status='OVERDUE', debt_balance=23809514.77, credit_balance=0, last_payment_date=2026-01-30
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1340707, credit_balance=0, last_payment_date=2026-01-29
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='OVERDUE', debt_balance=543990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-04
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2040964.2, credit_balance=0, last_payment_date=2026-01-08
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1218903, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='OVERDUE', debt_balance=2747306.69, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5019434.41, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41449000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=3744205.05, credit_balance=0, last_payment_date=2026-02-04
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1707198, credit_balance=0, last_payment_date=2026-02-04
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1768962, credit_balance=0, last_payment_date=2026-01-31
    id=149, customer_id=19, kind='MORTGAGE', status='OVERDUE', debt_balance=6010350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5231563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=32
- result: p_flagged=0
- state changes: (no changes)

### Observation 93ea4709 (traffic, path 995efa8fb96e)
- clock (SYSDATE): 2026-03-04 23:30:00; sequences start at: seq_alerts=468000, seq_movements=468000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=2090935, credit_balance=0, last_payment_date=2026-02-27
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=29000, last_payment_date=2026-02-25
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=83405683.01, credit_balance=35000, last_payment_date=2026-02-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2189018.5, credit_balance=0, last_payment_date=2026-02-23
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=11000, last_payment_date=2026-03-03
    id=108, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=1239127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-02-28
    id=110, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-03
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-01-19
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
    id=131, customer_id=11, kind='REVOLVING', status='OVERDUE', debt_balance=836443, credit_balance=34990, last_payment_date=2026-01-17
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-21
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1297644, credit_balance=0, last_payment_date=2026-02-23
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=31000, last_payment_date=2026-02-13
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
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1614177.46, credit_balance=0, last_payment_date=2026-02-16
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-11
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5236563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=20
- result: p_flagged=0
- state changes: (no changes)

### Observation 8b3d0687 (traffic, path 422164edd934)
- clock (SYSDATE): 2026-01-05 23:30:00; sequences start at: seq_alerts=18000, seq_movements=18000
- call: pr_evaluate_delinquency()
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
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-01-05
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
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=43
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[103] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[103, 30] rows=1
    4. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[105] rows=1
    5. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[105, 30] rows=1
    6. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[106] rows=1
    7. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[106, 30] rows=1
    8. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[109] rows=1
    9. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[109, 30] rows=1
    10. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[112] rows=1
    11. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[112, 30] rows=1
    12. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[114] rows=1
    13. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[114, 30] rows=1
    14. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[117] rows=1
    ... (31 more executions)
- result: p_flagged=22
- state changes: UPDATE accounts [103] status='OVERDUE'; UPDATE accounts [105] status='OVERDUE'; UPDATE accounts [106] status='OVERDUE'; UPDATE accounts [109] status='OVERDUE'; UPDATE accounts [112] status='OVERDUE'; UPDATE accounts [114] status='OVERDUE'; UPDATE accounts [117] status='OVERDUE'; UPDATE accounts [118] status='OVERDUE'; UPDATE accounts [120] status='OVERDUE'; UPDATE accounts [121] status='OVERDUE'; UPDATE accounts [122] status='OVERDUE'; UPDATE accounts [123] status='OVERDUE'; UPDATE accounts [125] status='OVERDUE'; UPDATE accounts [132] status='OVERDUE'; UPDATE accounts [136] status='OVERDUE'; UPDATE accounts [142] status='OVERDUE'; UPDATE accounts [144] status='OVERDUE'; UPDATE accounts [145] status='OVERDUE'; UPDATE accounts [146] status='OVERDUE'; UPDATE accounts [147] status='OVERDUE'; UPDATE accounts [149] status='OVERDUE'; UPDATE accounts [150] status='OVERDUE'; INSERT alerts id=18000, account_id=103, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18001, account_id=105, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18002, account_id=106, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18003, account_id=109, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18004, account_id=112, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18005, account_id=114, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18006, account_id=117, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18007, account_id=118, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18008, account_id=120, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18009, account_id=121, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18010, account_id=122, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18011, account_id=123, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18012, account_id=125, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18013, account_id=132, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18014, account_id=136, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18015, account_id=142, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18016, account_id=144, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18017, account_id=145, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18018, account_id=146, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18019, account_id=147, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18020, account_id=149, reason='Past due over 30 days', event_date=2026-01-05 23:30:00; INSERT alerts id=18021, account_id=150, reason='Past due over 30 days', event_date=2026-01-05 23:30:00

### Observation 78b30132 (traffic, path 422164edd934)
- clock (SYSDATE): 2026-01-28 23:30:00; sequences start at: seq_alerts=198000, seq_movements=198000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=10297101.84, credit_balance=0, last_payment_date=2026-01-26
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=102874350, credit_balance=35000, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2248623.59, credit_balance=0, last_payment_date=2026-01-15
    id=107, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=2228683.13, credit_balance=0, last_payment_date=2025-12-09
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1234127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=3000, last_payment_date=2026-01-27
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=3369408, credit_balance=0, last_payment_date=2026-01-24
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-01-19
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5733435.68, credit_balance=0, last_payment_date=2026-01-20
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=55030761.99, credit_balance=0, last_payment_date=2025-11-15
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=40788435, credit_balance=0, last_payment_date=2026-01-16
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=2563917, credit_balance=0, last_payment_date=2026-01-07
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-27
    id=118, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3373000, credit_balance=0, last_payment_date=2025-11-18
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
    id=120, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3321000, credit_balance=0, last_payment_date=2025-11-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=230990, credit_balance=0, last_payment_date=2025-11-10
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=78350, last_payment_date=2026-01-17
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-01-20
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7053000, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='OVERDUE', debt_balance=2473990, credit_balance=0, last_payment_date=2025-11-07
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=37000, last_payment_date=2026-01-27
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=8196441.24, credit_balance=0, last_payment_date=2025-12-27
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=2519235, credit_balance=0, last_payment_date=2026-01-07
    id=129, customer_id=10, kind='MORTGAGE', status='CURRENT', debt_balance=119462891.78, credit_balance=0, last_payment_date=2025-12-28
    id=130, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=7593136.21, credit_balance=0, last_payment_date=2025-12-09
    id=131, customer_id=11, kind='REVOLVING', status='OVERDUE', debt_balance=831443, credit_balance=34990, last_payment_date=2026-01-17
    id=132, customer_id=12, kind='MORTGAGE', status='OVERDUE', debt_balance=37070064.77, credit_balance=0, last_payment_date=2026-01-14
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1541371, credit_balance=0, last_payment_date=2026-01-22
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='OVERDUE', debt_balance=538990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2040964.2, credit_balance=0, last_payment_date=2026-01-08
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1218903, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='OVERDUE', debt_balance=2667748.8, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5014434.41, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41444000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=5220424.05, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2166785, credit_balance=0, last_payment_date=2026-01-26
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=2167000, credit_balance=0, last_payment_date=NULL
    id=149, customer_id=19, kind='MORTGAGE', status='OVERDUE', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5231563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=34
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[129] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[129, 30] rows=1
- result: p_flagged=1
- state changes: UPDATE accounts [129] status='OVERDUE'; INSERT alerts id=198000, account_id=129, reason='Past due over 30 days', event_date=2026-01-28 23:30:00

### Observation 26fe7250 (probe, path 422164edd934)
- clock (SYSDATE): 2026-01-09; sequences start at: seq_alerts=500000, seq_movements=500000
- call: pr_evaluate_delinquency()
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
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=43
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[103] rows=1
    5. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[103, 30] rows=1
    6. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[105] rows=1
    7. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[105, 30] rows=1
    8. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[106] rows=1
    9. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[106, 30] rows=1
    10. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[107] rows=1
    11. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[107, 30] rows=1
    12. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[109] rows=1
    13. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[109, 30] rows=1
    14. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[112] rows=1
    ... (39 more executions)
- result: p_flagged=26
- state changes: UPDATE accounts [101] status='OVERDUE'; UPDATE accounts [103] status='OVERDUE'; UPDATE accounts [105] status='OVERDUE'; UPDATE accounts [106] status='OVERDUE'; UPDATE accounts [107] status='OVERDUE'; UPDATE accounts [109] status='OVERDUE'; UPDATE accounts [112] status='OVERDUE'; UPDATE accounts [114] status='OVERDUE'; UPDATE accounts [117] status='OVERDUE'; UPDATE accounts [118] status='OVERDUE'; UPDATE accounts [120] status='OVERDUE'; UPDATE accounts [121] status='OVERDUE'; UPDATE accounts [122] status='OVERDUE'; UPDATE accounts [123] status='OVERDUE'; UPDATE accounts [125] status='OVERDUE'; UPDATE accounts [128] status='OVERDUE'; UPDATE accounts [130] status='OVERDUE'; UPDATE accounts [132] status='OVERDUE'; UPDATE accounts [136] status='OVERDUE'; UPDATE accounts [142] status='OVERDUE'; UPDATE accounts [144] status='OVERDUE'; UPDATE accounts [145] status='OVERDUE'; UPDATE accounts [146] status='OVERDUE'; UPDATE accounts [147] status='OVERDUE'; UPDATE accounts [149] status='OVERDUE'; UPDATE accounts [150] status='OVERDUE'; INSERT alerts id=500000, account_id=101, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500001, account_id=103, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500002, account_id=105, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500003, account_id=106, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500004, account_id=107, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500005, account_id=109, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500006, account_id=112, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500007, account_id=114, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500008, account_id=117, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500009, account_id=118, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500010, account_id=120, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500011, account_id=121, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500012, account_id=122, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500013, account_id=123, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500014, account_id=125, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500015, account_id=128, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500016, account_id=130, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500017, account_id=132, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500018, account_id=136, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500019, account_id=142, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500020, account_id=144, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500021, account_id=145, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500022, account_id=146, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500023, account_id=147, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500024, account_id=149, reason='Past due over 30 days', event_date=2026-01-09; INSERT alerts id=500025, account_id=150, reason='Past due over 30 days', event_date=2026-01-09

### Observation 887f6611 (traffic, path e99071e7a8de)
- clock (SYSDATE): 2026-02-28 23:30:00; sequences start at: seq_alerts=441000, seq_movements=441000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=2090935, credit_balance=0, last_payment_date=2026-02-27
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=29000, last_payment_date=2026-02-25
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=83405683.01, credit_balance=35000, last_payment_date=2026-02-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2189018.5, credit_balance=0, last_payment_date=2026-02-23
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=10000, last_payment_date=2026-02-17
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1234127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-02-28
    id=110, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-03
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-01-19
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5389472.66, credit_balance=0, last_payment_date=2026-02-27
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=28462199.37, credit_balance=0, last_payment_date=2026-02-24
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=24754213, credit_balance=0, last_payment_date=2026-02-20
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=2370616.05, credit_balance=0, last_payment_date=2026-02-05
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-02-18
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-12
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
    id=120, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=172767.16, credit_balance=0, last_payment_date=2026-02-27
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=80350, last_payment_date=2026-02-14
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-01-20
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7217581.38, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-11
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=57000, last_payment_date=2026-02-23
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=5825376.24, credit_balance=0, last_payment_date=2026-02-28
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=13000, last_payment_date=2026-02-14
    id=129, customer_id=10, kind='MORTGAGE', status='OVERDUE', debt_balance=88579288.78, credit_balance=0, last_payment_date=2026-02-05
    id=130, customer_id=10, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=49000, last_payment_date=2026-02-21
    id=131, customer_id=11, kind='REVOLVING', status='OVERDUE', debt_balance=831443, credit_balance=34990, last_payment_date=2026-01-17
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-21
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1297644, credit_balance=0, last_payment_date=2026-02-23
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=31000, last_payment_date=2026-02-13
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-04
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='OVERDUE', debt_balance=2040964.2, credit_balance=0, last_payment_date=2026-01-08
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1272849.31, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=2350, last_payment_date=2026-02-26
    id=142, customer_id=16, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=71000, last_payment_date=2026-02-19
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5132923.82, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41812766.79, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2312099.05, credit_balance=0, last_payment_date=2026-02-26
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1565862.21, credit_balance=0, last_payment_date=2026-02-06
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1614177.46, credit_balance=0, last_payment_date=2026-02-16
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-11
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5231563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=22
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[108] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[108, 30] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 108] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[108, 5000] rows=1
    6. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 124] rows=1
    7. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[124, 5000] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 131] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[131, 5000] rows=1
    10. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 139] rows=1
    11. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[139, 5000] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 140] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[140, 5000] rows=1
    14. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 143] rows=1
    ... (5 more executions)
- result: p_flagged=1
- state changes: UPDATE accounts [108] status='OVERDUE', debt_balance=1239127; UPDATE accounts [124] debt_balance=7222581.38; UPDATE accounts [131] debt_balance=836443; UPDATE accounts [139] debt_balance=2045964.2; UPDATE accounts [140] debt_balance=1277849.31; UPDATE accounts [143] debt_balance=5137923.82; UPDATE accounts [144] debt_balance=41817766.79; UPDATE accounts [150] debt_balance=5236563.19; INSERT alerts id=441000, account_id=108, reason='Past due over 30 days', event_date=2026-02-28 23:30:00; INSERT movements id=441000, account_id=108, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441001, account_id=124, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441002, account_id=131, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441003, account_id=139, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441004, account_id=140, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441005, account_id=143, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441006, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00; INSERT movements id=441007, account_id=150, kind='LATE_FEE', amount=5000, event_date=2026-02-28 23:30:00

### Observation b4ec5976 (probe, path e99071e7a8de)
- clock (SYSDATE): 2026-12-31 12:00:00; sequences start at: seq_alerts=504000, seq_movements=504000
- call: pr_evaluate_delinquency()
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
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=43
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[105] rows=1
    ... (139 more executions)
- result: p_flagged=33
- state changes: UPDATE accounts [101] status='OVERDUE', debt_balance=3437000; UPDATE accounts [102] status='OVERDUE', debt_balance=13065350; UPDATE accounts [103] status='OVERDUE', debt_balance=102879350; UPDATE accounts [105] status='OVERDUE', debt_balance=1136000; UPDATE accounts [106] status='OVERDUE', debt_balance=2808000; UPDATE accounts [107] status='OVERDUE', debt_balance=2193000; UPDATE accounts [108] status='OVERDUE', debt_balance=1455000; UPDATE accounts [109] status='OVERDUE', debt_balance=720350; UPDATE accounts [110] debt_balance=7448350; UPDATE accounts [112] status='OVERDUE', debt_balance=5278000; UPDATE accounts [113] debt_balance=6235990; UPDATE accounts [114] status='OVERDUE', debt_balance=54557000; UPDATE accounts [115] debt_balance=59952000; UPDATE accounts [116] debt_balance=3594000; UPDATE accounts [117] status='OVERDUE', debt_balance=2112000; UPDATE accounts [118] status='OVERDUE', debt_balance=3378000; UPDATE accounts [119] status='OVERDUE', debt_balance=2967350; UPDATE accounts [120] status='OVERDUE', debt_balance=3326000; UPDATE accounts [121] status='OVERDUE', debt_balance=235990; UPDATE accounts [122] status='OVERDUE', debt_balance=4393000; UPDATE accounts [123] status='OVERDUE', debt_balance=618000; UPDATE accounts [124] debt_balance=7058000; UPDATE accounts [125] status='OVERDUE', debt_balance=2478990; UPDATE accounts [127] debt_balance=7843000; UPDATE accounts [128] status='OVERDUE', debt_balance=3142000; UPDATE accounts [129] status='OVERDUE', debt_balance=118773000; UPDATE accounts [130] status='OVERDUE', debt_balance=7319990; UPDATE accounts [131] status='OVERDUE', debt_balance=984000; UPDATE accounts [132] status='OVERDUE', debt_balance=45374000; UPDATE accounts [134] debt_balance=3585350; UPDATE accounts [136] status='OVERDUE', debt_balance=543990; UPDATE accounts [138] debt_balance=3831000; UPDATE accounts [139] status='OVERDUE', debt_balance=2124990; UPDATE accounts [140] status='OVERDUE', debt_balance=1591000; UPDATE accounts [142] status='OVERDUE', debt_balance=2600350; UPDATE accounts [143] debt_balance=4883350; UPDATE accounts [144] status='OVERDUE', debt_balance=41449000; UPDATE accounts [145] status='OVERDUE', debt_balance=1785990; UPDATE accounts [146] status='OVERDUE', debt_balance=5110000; UPDATE accounts [147] status='OVERDUE', debt_balance=4449350; UPDATE accounts [148] debt_balance=2172000; UPDATE accounts [149] status='OVERDUE', debt_balance=6010350; UPDATE accounts [150] status='OVERDUE', debt_balance=6940000; INSERT alerts id=504000, account_id=101, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504001, account_id=102, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504002, account_id=103, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504003, account_id=105, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504004, account_id=106, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504005, account_id=107, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504006, account_id=108, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504007, account_id=109, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504008, account_id=112, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504009, account_id=114, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504010, account_id=117, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504011, account_id=118, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504012, account_id=119, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504013, account_id=120, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504014, account_id=121, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504015, account_id=122, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504016, account_id=123, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504017, account_id=125, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504018, account_id=128, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504019, account_id=129, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504020, account_id=130, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504021, account_id=131, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504022, account_id=132, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504023, account_id=136, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504024, account_id=139, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504025, account_id=140, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504026, account_id=142, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504027, account_id=144, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504028, account_id=145, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504029, account_id=146, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504030, account_id=147, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504031, account_id=149, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT alerts id=504032, account_id=150, reason='Past due over 30 days', event_date=2026-12-31 12:00:00; INSERT movements id=504000, account_id=101, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504001, account_id=102, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504002, account_id=103, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504003, account_id=105, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504004, account_id=106, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504005, account_id=107, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504006, account_id=108, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504007, account_id=109, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504008, account_id=110, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504009, account_id=112, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504010, account_id=113, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504011, account_id=114, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504012, account_id=115, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504013, account_id=116, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504014, account_id=117, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504015, account_id=118, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504016, account_id=119, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504017, account_id=120, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504018, account_id=121, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504019, account_id=122, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504020, account_id=123, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504021, account_id=124, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504022, account_id=125, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504023, account_id=127, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504024, account_id=128, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504025, account_id=129, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504026, account_id=130, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504027, account_id=131, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504028, account_id=132, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504029, account_id=134, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504030, account_id=136, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504031, account_id=138, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504032, account_id=139, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504033, account_id=140, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504034, account_id=142, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504035, account_id=143, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504036, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504037, account_id=145, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504038, account_id=146, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504039, account_id=147, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504040, account_id=148, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504041, account_id=149, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00; INSERT movements id=504042, account_id=150, kind='LATE_FEE', amount=5000, event_date=2026-12-31 12:00:00

### Observation f99f1fa3 (probe, path e99071e7a8de)
- clock (SYSDATE): 2026-04-30 08:00:00; sequences start at: seq_alerts=505000, seq_movements=505000
- call: pr_evaluate_delinquency()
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
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=43
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[105] rows=1
    ... (139 more executions)
- result: p_flagged=33
- state changes: UPDATE accounts [101] status='OVERDUE', debt_balance=3437000; UPDATE accounts [102] status='OVERDUE', debt_balance=13065350; UPDATE accounts [103] status='OVERDUE', debt_balance=102879350; UPDATE accounts [105] status='OVERDUE', debt_balance=1136000; UPDATE accounts [106] status='OVERDUE', debt_balance=2808000; UPDATE accounts [107] status='OVERDUE', debt_balance=2193000; UPDATE accounts [108] status='OVERDUE', debt_balance=1455000; UPDATE accounts [109] status='OVERDUE', debt_balance=720350; UPDATE accounts [110] debt_balance=7448350; UPDATE accounts [112] status='OVERDUE', debt_balance=5278000; UPDATE accounts [113] debt_balance=6235990; UPDATE accounts [114] status='OVERDUE', debt_balance=54557000; UPDATE accounts [115] debt_balance=59952000; UPDATE accounts [116] debt_balance=3594000; UPDATE accounts [117] status='OVERDUE', debt_balance=2112000; UPDATE accounts [118] status='OVERDUE', debt_balance=3378000; UPDATE accounts [119] status='OVERDUE', debt_balance=2967350; UPDATE accounts [120] status='OVERDUE', debt_balance=3326000; UPDATE accounts [121] status='OVERDUE', debt_balance=235990; UPDATE accounts [122] status='OVERDUE', debt_balance=4393000; UPDATE accounts [123] status='OVERDUE', debt_balance=618000; UPDATE accounts [124] debt_balance=7058000; UPDATE accounts [125] status='OVERDUE', debt_balance=2478990; UPDATE accounts [127] debt_balance=7843000; UPDATE accounts [128] status='OVERDUE', debt_balance=3142000; UPDATE accounts [129] status='OVERDUE', debt_balance=118773000; UPDATE accounts [130] status='OVERDUE', debt_balance=7319990; UPDATE accounts [131] status='OVERDUE', debt_balance=984000; UPDATE accounts [132] status='OVERDUE', debt_balance=45374000; UPDATE accounts [134] debt_balance=3585350; UPDATE accounts [136] status='OVERDUE', debt_balance=543990; UPDATE accounts [138] debt_balance=3831000; UPDATE accounts [139] status='OVERDUE', debt_balance=2124990; UPDATE accounts [140] status='OVERDUE', debt_balance=1591000; UPDATE accounts [142] status='OVERDUE', debt_balance=2600350; UPDATE accounts [143] debt_balance=4883350; UPDATE accounts [144] status='OVERDUE', debt_balance=41449000; UPDATE accounts [145] status='OVERDUE', debt_balance=1785990; UPDATE accounts [146] status='OVERDUE', debt_balance=5110000; UPDATE accounts [147] status='OVERDUE', debt_balance=4449350; UPDATE accounts [148] debt_balance=2172000; UPDATE accounts [149] status='OVERDUE', debt_balance=6010350; UPDATE accounts [150] status='OVERDUE', debt_balance=6940000; INSERT alerts id=505000, account_id=101, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505001, account_id=102, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505002, account_id=103, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505003, account_id=105, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505004, account_id=106, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505005, account_id=107, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505006, account_id=108, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505007, account_id=109, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505008, account_id=112, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505009, account_id=114, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505010, account_id=117, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505011, account_id=118, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505012, account_id=119, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505013, account_id=120, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505014, account_id=121, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505015, account_id=122, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505016, account_id=123, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505017, account_id=125, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505018, account_id=128, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505019, account_id=129, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505020, account_id=130, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505021, account_id=131, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505022, account_id=132, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505023, account_id=136, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505024, account_id=139, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505025, account_id=140, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505026, account_id=142, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505027, account_id=144, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505028, account_id=145, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505029, account_id=146, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505030, account_id=147, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505031, account_id=149, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT alerts id=505032, account_id=150, reason='Past due over 30 days', event_date=2026-04-30 08:00:00; INSERT movements id=505000, account_id=101, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505001, account_id=102, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505002, account_id=103, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505003, account_id=105, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505004, account_id=106, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505005, account_id=107, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505006, account_id=108, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505007, account_id=109, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505008, account_id=110, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505009, account_id=112, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505010, account_id=113, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505011, account_id=114, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505012, account_id=115, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505013, account_id=116, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505014, account_id=117, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505015, account_id=118, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505016, account_id=119, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505017, account_id=120, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505018, account_id=121, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505019, account_id=122, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505020, account_id=123, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505021, account_id=124, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505022, account_id=125, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505023, account_id=127, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505024, account_id=128, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505025, account_id=129, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505026, account_id=130, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505027, account_id=131, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505028, account_id=132, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505029, account_id=134, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505030, account_id=136, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505031, account_id=138, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505032, account_id=139, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505033, account_id=140, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505034, account_id=142, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505035, account_id=143, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505036, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505037, account_id=145, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505038, account_id=146, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505039, account_id=147, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505040, account_id=148, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505041, account_id=149, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00; INSERT movements id=505042, account_id=150, kind='LATE_FEE', amount=5000, event_date=2026-04-30 08:00:00

### Observation 667588f6 (traffic, path f8ff122e7be2)
- clock (SYSDATE): 2026-01-31 23:30:00; sequences start at: seq_alerts=225000, seq_movements=225000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=3432000, credit_balance=0, last_payment_date=2025-12-09
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=10297101.84, credit_balance=0, last_payment_date=2026-01-26
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=103777201.01, credit_balance=35000, last_payment_date=2025-11-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-28
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2248623.59, credit_balance=0, last_payment_date=2026-01-15
    id=107, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=2228683.13, credit_balance=0, last_payment_date=2025-12-09
    id=108, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=1234127, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=3000, last_payment_date=2026-01-27
    id=110, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=3369408, credit_balance=0, last_payment_date=2026-01-24
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-01-19
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5733435.68, credit_balance=0, last_payment_date=2026-01-20
    id=114, customer_id=4, kind='MORTGAGE', status='OVERDUE', debt_balance=46763613.99, credit_balance=0, last_payment_date=2026-01-30
    id=115, customer_id=5, kind='MORTGAGE', status='OVERDUE', debt_balance=40788435, credit_balance=0, last_payment_date=2026-01-16
    id=116, customer_id=5, kind='CONSUMER', status='OVERDUE', debt_balance=2409090, credit_balance=0, last_payment_date=2026-01-30
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-27
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-01-29
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=16000, last_payment_date=2026-01-10
    id=120, customer_id=6, kind='REVOLVING', status='OVERDUE', debt_balance=3321000, credit_balance=0, last_payment_date=2025-11-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=230990, credit_balance=0, last_payment_date=2025-11-10
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=78350, last_payment_date=2026-01-17
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-01-20
    id=124, customer_id=9, kind='CONSUMER', status='OVERDUE', debt_balance=7053000, credit_balance=0, last_payment_date=2025-12-21
    id=125, customer_id=9, kind='REVOLVING', status='OVERDUE', debt_balance=1794122, credit_balance=0, last_payment_date=2026-01-31
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=37000, last_payment_date=2026-01-27
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=8196441.24, credit_balance=0, last_payment_date=2025-12-27
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=2519235, credit_balance=0, last_payment_date=2026-01-07
    id=129, customer_id=10, kind='MORTGAGE', status='OVERDUE', debt_balance=119462891.78, credit_balance=0, last_payment_date=2025-12-28
    id=130, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=7593136.21, credit_balance=0, last_payment_date=2025-12-09
    id=131, customer_id=11, kind='REVOLVING', status='OVERDUE', debt_balance=831443, credit_balance=34990, last_payment_date=2026-01-17
    id=132, customer_id=12, kind='MORTGAGE', status='OVERDUE', debt_balance=23809514.77, credit_balance=0, last_payment_date=2026-01-30
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1340707, credit_balance=0, last_payment_date=2026-01-29
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-23
    id=136, customer_id=12, kind='REVOLVING', status='OVERDUE', debt_balance=538990, credit_balance=0, last_payment_date=2025-11-27
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2025-11-01
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='CURRENT', debt_balance=2040964.2, credit_balance=0, last_payment_date=2026-01-08
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1218903, credit_balance=0, last_payment_date=2026-01-22
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=1350, last_payment_date=2025-11-27
    id=142, customer_id=16, kind='CONSUMER', status='OVERDUE', debt_balance=2667748.8, credit_balance=0, last_payment_date=NULL
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=5014434.41, credit_balance=0, last_payment_date=2025-11-27
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=41444000, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-01-15
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=5220424.05, credit_balance=0, last_payment_date=2025-11-10
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2166785, credit_balance=0, last_payment_date=2026-01-26
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1768962, credit_balance=0, last_payment_date=2026-01-31
    id=149, customer_id=19, kind='MORTGAGE', status='OVERDUE', debt_balance=6005350, credit_balance=0, last_payment_date=2025-10-30
    id=150, customer_id=19, kind='CONSUMER', status='OVERDUE', debt_balance=5231563.19, credit_balance=0, last_payment_date=2026-01-13
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=33
    2. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    3. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[101, 5000] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[103, 5000] rows=1
    6. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 107] rows=1
    7. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[107, 5000] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 120] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[120, 5000] rows=1
    10. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 121] rows=1
    11. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[121, 5000] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 124] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[124, 5000] rows=1
    14. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 127] rows=1
    ... (17 more executions)
- result: p_flagged=0
- state changes: UPDATE accounts [101] debt_balance=3437000; UPDATE accounts [103] debt_balance=103782201.01; UPDATE accounts [107] debt_balance=2233683.13; UPDATE accounts [120] debt_balance=3326000; UPDATE accounts [121] debt_balance=235990; UPDATE accounts [124] debt_balance=7058000; UPDATE accounts [127] debt_balance=8201441.24; UPDATE accounts [129] debt_balance=119467891.78; UPDATE accounts [130] debt_balance=7598136.21; UPDATE accounts [136] debt_balance=543990; UPDATE accounts [142] debt_balance=2672748.8; UPDATE accounts [143] debt_balance=5019434.41; UPDATE accounts [144] debt_balance=41449000; UPDATE accounts [146] debt_balance=5225424.05; UPDATE accounts [149] debt_balance=6010350; INSERT movements id=225000, account_id=101, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225001, account_id=103, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225002, account_id=107, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225003, account_id=120, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225004, account_id=121, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225005, account_id=124, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225006, account_id=127, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225007, account_id=129, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225008, account_id=130, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225009, account_id=136, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225010, account_id=142, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225011, account_id=143, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225012, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225013, account_id=146, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00; INSERT movements id=225014, account_id=149, kind='LATE_FEE', amount=5000, event_date=2026-01-31 23:30:00

### Observation 6a495057 (traffic, path f8ff122e7be2)
- clock (SYSDATE): 2026-03-31 23:30:00; sequences start at: seq_alerts=675000, seq_movements=675000
- call: pr_evaluate_delinquency()
- prior state `accounts` (51 of 51 rows):
    id=101, customer_id=1, kind='REVOLVING', status='OVERDUE', debt_balance=1807779, credit_balance=0, last_payment_date=2026-03-18
    id=102, customer_id=1, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=70000, last_payment_date=2026-03-27
    id=103, customer_id=1, kind='MORTGAGE', status='OVERDUE', debt_balance=84137672.13, credit_balance=35000, last_payment_date=2026-02-25
    id=104, customer_id=1, kind='CONSUMER', status='BLOCKED', debt_balance=653000, credit_balance=0, last_payment_date=2025-12-09
    id=105, customer_id=1, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-03-13
    id=106, customer_id=2, kind='REVOLVING', status='OVERDUE', debt_balance=2285900.27, credit_balance=0, last_payment_date=2026-02-23
    id=107, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=12000, last_payment_date=2026-03-31
    id=108, customer_id=2, kind='CONSUMER', status='OVERDUE', debt_balance=1309223.58, credit_balance=0, last_payment_date=2026-01-28
    id=109, customer_id=2, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-02-28
    id=110, customer_id=2, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-03-05
    id=111, customer_id=3, kind='MORTGAGE', status='BLOCKED', debt_balance=27669000, credit_balance=0, last_payment_date=2025-11-23
    id=112, customer_id=3, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=46000, last_payment_date=2026-03-14
    id=113, customer_id=4, kind='CONSUMER', status='OVERDUE', debt_balance=5635939.78, credit_balance=0, last_payment_date=2026-02-27
    id=114, customer_id=4, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=4000, last_payment_date=2026-03-30
    id=115, customer_id=5, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=9110250, last_payment_date=2026-03-18
    id=116, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=40000, last_payment_date=2026-03-24
    id=117, customer_id=5, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=6000, last_payment_date=2026-03-31
    id=118, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-03-23
    id=119, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=17000, last_payment_date=2026-03-28
    id=120, customer_id=6, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=0, last_payment_date=2026-02-13
    id=121, customer_id=8, kind='REVOLVING', status='OVERDUE', debt_balance=156717.8, credit_balance=0, last_payment_date=2026-03-12
    id=122, customer_id=8, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=81350, last_payment_date=2026-03-23
    id=123, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=53000, last_payment_date=2026-03-12
    id=124, customer_id=9, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=36000, last_payment_date=2026-03-27
    id=125, customer_id=9, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-02-11
    id=126, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=60000, last_payment_date=2026-03-25
    id=127, customer_id=10, kind='CONSUMER', status='OVERDUE', debt_balance=5825376.24, credit_balance=0, last_payment_date=2026-02-28
    id=128, customer_id=10, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=15000, last_payment_date=2026-03-28
    id=129, customer_id=10, kind='MORTGAGE', status='OVERDUE', debt_balance=89356682.76, credit_balance=0, last_payment_date=2026-02-05
    id=130, customer_id=10, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=82000, last_payment_date=2026-03-14
    id=131, customer_id=11, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=35990, last_payment_date=2026-03-24
    id=132, customer_id=12, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=44000, last_payment_date=2026-03-18
    id=133, customer_id=12, kind='MORTGAGE', status='BLOCKED', debt_balance=93985000, credit_balance=0, last_payment_date=2025-11-15
    id=134, customer_id=12, kind='CONSUMER', status='OVERDUE', debt_balance=1157329.54, credit_balance=0, last_payment_date=2026-03-23
    id=135, customer_id=12, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=3000, last_payment_date=2026-03-28
    id=136, customer_id=12, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=33000, last_payment_date=2026-03-10
    id=137, customer_id=13, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=27000, last_payment_date=2026-03-10
    id=138, customer_id=14, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=19000, last_payment_date=2026-01-12
    id=139, customer_id=14, kind='REVOLVING', status='OVERDUE', debt_balance=1809871.77, credit_balance=0, last_payment_date=2026-03-04
    id=140, customer_id=16, kind='REVOLVING', status='OVERDUE', debt_balance=1340022.75, credit_balance=0, last_payment_date=2026-03-17
    id=141, customer_id=16, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=3350, last_payment_date=2026-03-17
    id=142, customer_id=16, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=74000, last_payment_date=2026-03-19
    id=143, customer_id=17, kind='CONSUMER', status='OVERDUE', debt_balance=3935598.82, credit_balance=0, last_payment_date=2026-03-20
    id=144, customer_id=17, kind='MORTGAGE', status='OVERDUE', debt_balance=42184769.97, credit_balance=0, last_payment_date=2025-11-13
    id=145, customer_id=17, kind='REVOLVING', status='CURRENT', debt_balance=0, credit_balance=3000, last_payment_date=2026-03-16
    id=146, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=2312099.05, credit_balance=0, last_payment_date=2026-02-26
    id=147, customer_id=18, kind='CONSUMER', status='OVERDUE', debt_balance=1088622.85, credit_balance=0, last_payment_date=2026-03-21
    id=148, customer_id=18, kind='REVOLVING', status='OVERDUE', debt_balance=1236149.46, credit_balance=0, last_payment_date=2026-03-24
    id=149, customer_id=19, kind='MORTGAGE', status='CURRENT', debt_balance=0, credit_balance=2000, last_payment_date=2026-03-27
    id=150, customer_id=19, kind='CONSUMER', status='CURRENT', debt_balance=0, credit_balance=1000, last_payment_date=2026-03-07
    id=151, customer_id=20, kind='CONSUMER', status='BLOCKED', debt_balance=1050990, credit_balance=0, last_payment_date=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=16
    2. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    3. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[103, 5000] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 106] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[106, 5000] rows=1
    6. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 108] rows=1
    7. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[108, 5000] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 113] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[113, 5000] rows=1
    10. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 127] rows=1
    11. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[127, 5000] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 129] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[129, 5000] rows=1
    14. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 144] rows=1
    ... (3 more executions)
- result: p_flagged=0
- state changes: UPDATE accounts [103] debt_balance=84142672.13; UPDATE accounts [106] debt_balance=2290900.27; UPDATE accounts [108] debt_balance=1314223.58; UPDATE accounts [113] debt_balance=5640939.78; UPDATE accounts [127] debt_balance=5830376.24; UPDATE accounts [129] debt_balance=89361682.76; UPDATE accounts [144] debt_balance=42189769.97; UPDATE accounts [146] debt_balance=2317099.05; INSERT movements id=675000, account_id=103, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675001, account_id=106, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675002, account_id=108, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675003, account_id=113, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675004, account_id=127, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675005, account_id=129, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675006, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00; INSERT movements id=675007, account_id=146, kind='LATE_FEE', amount=5000, event_date=2026-03-31 23:30:00

### Observation a5f40f71 (probe, path 7e332d51590e)
- clock (SYSDATE): 2026-01-31; sequences start at: seq_alerts=503000, seq_movements=503000
- call: pr_evaluate_delinquency()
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
    1. SELECT ID, STATUS, DEBT_BALANCE, LAST_PAYMENT_DATE FROM ACCOUNTS WHERE DEBT_BALANCE > 0 AND STATUS <> 'BLOCKED' ORDER BY ID rows=43
    2. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTS (ID, ACCOUNT_ID, REASON, EVENT_DATE) VALUES (SEQ_ALERTS.NEXTVAL, :B2 , 'Past due over ' || :B1 || ' days', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE ACCOUNTS SET DEBT_BALANCE = DEBT_BALANCE + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'LATE_FEE', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE ACCOUNTS SET STATUS = 'OVERDUE' WHERE ID = :B1 binds=[105] rows=1
    ... (135 more executions)
- result: p_flagged=32
- state changes: UPDATE accounts [101] status='OVERDUE', debt_balance=3437000; UPDATE accounts [102] status='OVERDUE', debt_balance=13065350; UPDATE accounts [103] status='OVERDUE', debt_balance=102879350; UPDATE accounts [105] status='OVERDUE', debt_balance=1136000; UPDATE accounts [106] status='OVERDUE', debt_balance=2808000; UPDATE accounts [107] status='OVERDUE', debt_balance=2193000; UPDATE accounts [109] status='OVERDUE', debt_balance=720350; UPDATE accounts [110] debt_balance=7448350; UPDATE accounts [112] status='OVERDUE', debt_balance=5278000; UPDATE accounts [113] debt_balance=6235990; UPDATE accounts [114] status='OVERDUE', debt_balance=54557000; UPDATE accounts [115] debt_balance=59952000; UPDATE accounts [116] debt_balance=3594000; UPDATE accounts [117] status='OVERDUE', debt_balance=2112000; UPDATE accounts [118] status='OVERDUE', debt_balance=3378000; UPDATE accounts [119] status='OVERDUE', debt_balance=2967350; UPDATE accounts [120] status='OVERDUE', debt_balance=3326000; UPDATE accounts [121] status='OVERDUE', debt_balance=235990; UPDATE accounts [122] status='OVERDUE', debt_balance=4393000; UPDATE accounts [123] status='OVERDUE', debt_balance=618000; UPDATE accounts [124] debt_balance=7058000; UPDATE accounts [125] status='OVERDUE', debt_balance=2478990; UPDATE accounts [127] debt_balance=7843000; UPDATE accounts [128] status='OVERDUE', debt_balance=3142000; UPDATE accounts [129] status='OVERDUE', debt_balance=118773000; UPDATE accounts [130] status='OVERDUE', debt_balance=7319990; UPDATE accounts [131] status='OVERDUE', debt_balance=984000; UPDATE accounts [132] status='OVERDUE', debt_balance=45374000; UPDATE accounts [134] debt_balance=3585350; UPDATE accounts [136] status='OVERDUE', debt_balance=543990; UPDATE accounts [138] debt_balance=3831000; UPDATE accounts [139] status='OVERDUE', debt_balance=2124990; UPDATE accounts [140] status='OVERDUE', debt_balance=1591000; UPDATE accounts [142] status='OVERDUE', debt_balance=2600350; UPDATE accounts [143] debt_balance=4883350; UPDATE accounts [144] status='OVERDUE', debt_balance=41449000; UPDATE accounts [145] status='OVERDUE', debt_balance=1785990; UPDATE accounts [146] status='OVERDUE', debt_balance=5110000; UPDATE accounts [147] status='OVERDUE', debt_balance=4449350; UPDATE accounts [148] debt_balance=2172000; UPDATE accounts [149] status='OVERDUE', debt_balance=6010350; UPDATE accounts [150] status='OVERDUE', debt_balance=6940000; INSERT alerts id=503000, account_id=101, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503001, account_id=102, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503002, account_id=103, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503003, account_id=105, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503004, account_id=106, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503005, account_id=107, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503006, account_id=109, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503007, account_id=112, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503008, account_id=114, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503009, account_id=117, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503010, account_id=118, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503011, account_id=119, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503012, account_id=120, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503013, account_id=121, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503014, account_id=122, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503015, account_id=123, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503016, account_id=125, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503017, account_id=128, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503018, account_id=129, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503019, account_id=130, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503020, account_id=131, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503021, account_id=132, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503022, account_id=136, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503023, account_id=139, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503024, account_id=140, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503025, account_id=142, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503026, account_id=144, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503027, account_id=145, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503028, account_id=146, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503029, account_id=147, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503030, account_id=149, reason='Past due over 30 days', event_date=2026-01-31; INSERT alerts id=503031, account_id=150, reason='Past due over 30 days', event_date=2026-01-31; INSERT movements id=503000, account_id=101, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503001, account_id=102, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503002, account_id=103, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503003, account_id=105, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503004, account_id=106, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503005, account_id=107, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503006, account_id=109, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503007, account_id=110, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503008, account_id=112, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503009, account_id=113, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503010, account_id=114, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503011, account_id=115, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503012, account_id=116, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503013, account_id=117, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503014, account_id=118, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503015, account_id=119, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503016, account_id=120, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503017, account_id=121, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503018, account_id=122, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503019, account_id=123, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503020, account_id=124, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503021, account_id=125, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503022, account_id=127, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503023, account_id=128, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503024, account_id=129, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503025, account_id=130, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503026, account_id=131, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503027, account_id=132, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503028, account_id=134, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503029, account_id=136, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503030, account_id=138, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503031, account_id=139, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503032, account_id=140, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503033, account_id=142, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503034, account_id=143, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503035, account_id=144, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503036, account_id=145, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503037, account_id=146, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503038, account_id=147, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503039, account_id=148, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503040, account_id=149, kind='LATE_FEE', amount=5000, event_date=2026-01-31; INSERT movements id=503041, account_id=150, kind='LATE_FEE', amount=5000, event_date=2026-01-31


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
