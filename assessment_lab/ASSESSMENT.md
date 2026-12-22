# Forensic assessment

11 routines assessed from a restored dump with no production traffic (98s). Estimated effort: **~119 hours** including certification. This is a sizing aid, not a certificate: only observed behavior can be certified.

| routine | tier | wrapped | paths found | saturated | tables (written) | flags | est. hours |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `pr_accounts_cursor` | red | yes | 1 | yes | 1 (0) | unsupported types | 4.0 |
| `pkg_teller.withdraw` | amber | yes | 5 | yes | 2 (2) | package state? | 16.5 |
| `pr_transfer` | amber | yes | 4 | yes | 6 (3) | triggers | 16.0 |
| `pr_calculate_interest` | amber | yes | 4 | no | 3 (2) | — | 15.5 |
| `pr_reverse_transfer` | amber | yes | 3 | yes | 4 (1) | commit inside; triggers | 14.5 |
| `pkg_teller.session_withdrawals` | amber | yes | 1 | yes | 2 (0) | package state? | 8.5 |
| `pr_apply_payment` | green | yes | 4 | yes | 2 (2) | — | 11.0 |
| `pr_evaluate_delinquency` | green | yes | 3 | yes | 3 (3) | — | 11.0 |
| `pr_audit_transfer` | green | yes | 3 | yes | 1 (1) | — | 8.0 |
| `pr_customer_statement` | green | yes | 2 | yes | 4 (1) | — | 8.0 |
| `fn_risk_category` | green | yes | 2 | yes | 2 (0) | — | 6.0 |

## Details

### `fn_risk_category` — green
- signature: `FUNCTION fn_risk_category(p_customer_id IN NUMBER) RETURN VARCHAR2`
- dependencies: tables accounts, customers; sequences —; triggers —
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
- outcomes: OK×39
- tables written: —

### `pr_accounts_cursor` — red
- signature: `PROCEDURE pr_accounts_cursor(p_customer_id IN NUMBER, p_rc OUT REF CURSOR)`
- dependencies: tables accounts; sequences —; triggers —
- synthetic probes: 35 valid, 5 discarded; paths found over time: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
- outcomes: -6550×35
- tables written: —
- not expressible in the IR yet: parameter p_rc of type REF CURSOR

### `pr_apply_payment` — green
- signature: `PROCEDURE pr_apply_payment(p_account_id IN NUMBER, p_amount IN NUMBER, p_final_balance OUT NUMBER)`
- dependencies: tables accounts, movements; sequences seq_movements; triggers —
- synthetic probes: 36 valid, 4 discarded; paths found over time: [1, 1, 2, 2, 4, 4, 4, 4, 4, 4, 4, 4]
- outcomes: -20001×22, -20002×3, -20003×1, OK×10
- tables written: accounts, movements

### `pr_audit_transfer` — green
- signature: `PROCEDURE pr_audit_transfer(p_id IN NUMBER, p_origin IN NUMBER, p_amount IN NUMBER, p_fee IN NUMBER)`
- dependencies: tables audit_log; sequences seq_audit; triggers —
- synthetic probes: 40 valid, 0 discarded; paths found over time: [1, 2, 2, 2, 2, 3, 3, 3, 3, 3]
- outcomes: -1400×2, OK×38
- tables written: audit_log

### `pr_calculate_interest` — amber
- signature: `PROCEDURE pr_calculate_interest(p_account_id IN NUMBER, p_interest OUT NUMBER)`
- dependencies: tables accounts, movements, tbl_rates; sequences seq_movements; triggers —
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4]
- outcomes: -1403×27, -20010×1, OK×11
- tables written: accounts, movements
- path discovery did not saturate: more probing/traffic needed

### `pr_customer_statement` — green
- signature: `PROCEDURE pr_customer_statement(p_customer_id IN INTEGER, p_from IN DATE, p_summary OUT VARCHAR2, p_category OUT VARCHAR2)`
- dependencies: tables accounts, customers, movements, reports; sequences seq_reports; triggers —
- synthetic probes: 38 valid, 2 discarded; paths found over time: [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
- outcomes: -20060×25, OK×13
- tables written: reports

### `pr_evaluate_delinquency` — green
- signature: `PROCEDURE pr_evaluate_delinquency(p_flagged OUT NUMBER)`
- dependencies: tables accounts, alerts, movements; sequences seq_alerts, seq_movements; triggers —
- synthetic probes: 36 valid, 4 discarded; paths found over time: [1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]
- outcomes: OK×36
- tables written: accounts, alerts, movements

### `pr_reverse_transfer` — amber
- signature: `PROCEDURE pr_reverse_transfer(p_id IN NUMBER, p_reason IN VARCHAR2)`
- dependencies: tables accounts, attempt_log, audit_log, transfers; sequences seq_attempts, seq_audit; triggers trg_transfers_audit
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
- outcomes: -20040×25, -20041×2, -20042×12
- tables written: attempt_log
- commits inside the call (autonomous transaction or explicit COMMIT)
- trigger cascade on dependent tables

### `pr_transfer` — amber
- signature: `PROCEDURE pr_transfer(p_origin IN NUMBER, p_destination IN NUMBER, p_amount IN NUMBER, p_id OUT NUMBER, p_value_date OUT DATE)`
- dependencies: tables accounts, audit_log, customers, holidays, tbl_fees, transfers; sequences seq_audit, seq_transfer; triggers trg_transfers_audit
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 1, 1, 2, 2, 2, 2, 2, 3, 4, 4, 4, 4]
- outcomes: -1403×29, -20033×3, -20034×4, OK×3
- tables written: accounts, audit_log, transfers
- trigger cascade on dependent tables

### `pkg_teller.session_withdrawals` — amber
- signature: `FUNCTION pkg_teller.session_withdrawals() RETURN NUMBER`
- dependencies: tables accounts, withdrawals; sequences seq_withdrawals; triggers —
- synthetic probes: 37 valid, 3 discarded; paths found over time: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
- outcomes: OK×130
- tables written: —
- packaged: may keep session (package) state; probe as sessions

### `pkg_teller.withdraw` — amber
- signature: `PROCEDURE pkg_teller.withdraw(p_account_id IN NUMBER, p_amount IN NUMBER, p_balance OUT NUMBER)`
- dependencies: tables accounts, withdrawals; sequences seq_withdrawals; triggers —
- synthetic probes: 37 valid, 3 discarded; paths found over time: [1, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
- outcomes: -1403×64, -20050×25, -20051×4, -20052×10, OK×26
- tables written: accounts, withdrawals
- packaged: may keep session (package) state; probe as sessions
