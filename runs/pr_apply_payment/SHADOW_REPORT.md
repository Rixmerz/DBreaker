# Shadow verification: pr_apply_payment

Verified code: `examples/pr_apply_payment.ora2pg_style.sql`

**Verdict: NOT EQUIVALENT (2/4 regions ready)** — 362/376 observations match the original Oracle.

| region (trace path) | outcome | observations | matching | status |
| --- | --- | --- | --- | --- |
| `ad9ed9e9c693` | OK | 237 (holdout=58, probe=10, traffic=169) | 234 | **NOT ready** |
| `4fa1e89dcedc` | ERROR -20001 | 79 (holdout=67, probe=1, traffic=11) | 68 | **NOT ready** |
| `5dc3f54e8c9f` | ERROR -20003 | 41 (holdout=10, probe=2, traffic=29) | 41 | ready |
| `295d455b65fb` | ERROR -20002 | 19 (holdout=6, traffic=13) | 19 | ready |

## Regions

### `ad9ed9e9c693` — OK — NOT ready
SQL executed by the original in this region:
- `INSERT INTO MOVEMENTS (ID, ACCOUNT_ID, KIND, AMOUNT, EVENT_DATE) VALUES (SEQ_MOVEMENTS.NEXTVAL, :B2 , 'PAYMENT', :B1 , SYSDATE)`
- `SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE`
- `UPDATE ACCOUNTS SET DEBT_BALANCE = :B4 , CREDIT_BALANCE = :B3 , STATUS = :B2 , LAST_PAYMENT_DATE = TRUNC(SYSDATE) WHERE ID = :B1`

Counterexamples:
```
[5fa467c5] pr_apply_payment(p_account_id=110, p_amount=1000.555) -> p_final_balance=7442349.45
  output p_final_balance: expected 7442349.45, got 7442349.445
```
```
[ac829cb9] pr_apply_payment(p_account_id=110, p_amount=7443349.995) -> p_final_balance=0.01
  output p_final_balance: expected 0.01, got 0.005
```
```
[1390b1eb] pr_apply_payment(p_account_id=110, p_amount=0.001) -> p_final_balance=7443350
  output p_final_balance: expected 7443350, got 7443349.999
```

### `4fa1e89dcedc` — ERROR -20001 — NOT ready
SQL executed by the original in this region:
- `SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE`

Counterexamples:
```
[c93be599] pr_apply_payment(p_account_id=NULL, p_amount=100) -> ERROR -20001: Account  does not exist
  expected error code -20001, got -99999
```
```
[0f399735] pr_apply_payment(p_account_id=NULL, p_amount=138) -> ERROR -20001: Account  does not exist
  expected error code -20001, got -99999
```
```
[cccda4bc] pr_apply_payment(p_account_id=NULL, p_amount=110) -> ERROR -20001: Account  does not exist
  expected error code -20001, got -99999
```

### `5dc3f54e8c9f` — ERROR -20003 — ready
SQL executed by the original in this region:
- (none)

### `295d455b65fb` — ERROR -20002 — ready
SQL executed by the original in this region:
- `SELECT DEBT_BALANCE, CREDIT_BALANCE, STATUS FROM ACCOUNTS WHERE ID = :B1 FOR UPDATE`

## Coverage

Only what was observed is certified. A region that traffic and probes never exercised does not appear in this table: broaden the exploration (`dbreaker probe`, `dbreaker certify -n`) before cutover, or keep that region on the legacy system through the cutover router.