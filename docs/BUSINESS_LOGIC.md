# Business Logic Specification: Lab Bank, Store and Warehouse

|  |  |
| --- | --- |
| Document | Business logic specification |
| Date | 2026-12-22 |
| Scope | 10 operations |
| Basis | 4,324 recorded executions of the original system; the rules below reproduce 4,324 of them |

## How to read this document

This document describes what the system does, in business terms, for people who need to understand, approve or re-implement it. It was obtained by observing the system at work, not by reading its source code.

Each operation has the same parts: what it is for, what it needs and returns, the rules step by step, when it refuses to proceed, the fixed business values it applies, the information it reads and changes, real examples, and how solid the evidence is. Titles and purposes are editorial; the rules are generated from a model that was checked against every recorded execution.

Steps marked **(never observed)** come from the model but no recorded execution went through them.

## Summary of operations

| # | Operation | Purpose | System name |
| --- | --- | --- | --- |
| 1 | **Apply a payment** | Records a customer's payment against the debt of an account. Anything paid above the debt is kept in the customer's favor. | `pr_apply_payment` |
| 2 | **Charge monthly interest** | Calculates one month of interest plus tax on an account's debt and adds both to the debt. | `pr_calculate_interest` |
| 3 | **Flag overdue accounts** | Daily review of all accounts: flags those that have gone too long without a payment and, on the last day of the month, charges them a late fee. | `pr_evaluate_delinquency` |
| 4 | **Rate a customer's risk** | Gives a customer a risk letter: A (lowest) to D (highest), N when the customer has no accounts and X when the customer does not exist. | `fn_risk_category` |
| 5 | **Transfer money between accounts** | Moves money from one account to another, charging a fee, enforcing a daily limit and setting the business day on which the transfer takes effect. | `pr_transfer` |
| 6 | **Reverse a transfer** | Undoes a recent transfer, returning the amount and the fee. Every attempt is logged, including rejected ones. | `pr_reverse_transfer` |
| 7 | **Withdraw cash at a teller** | Pays out cash from an account's balance, with a cap per teller session and a charge on every third withdrawal of the session. | `pkg_teller.withdraw` |
| 8 | **Produce a customer statement** | Builds a one-line summary of a customer's accounts and payments, classifies the customer and files the report. | `pr_customer_statement` |
| 9 | **Register a sale** | Sells a quantity of a product to a customer on credit, applying the volume discount. | `fn_register_sale` |
| 10 | **Move stock between warehouses** | Moves units of a product from one warehouse to another, respecting the capacity of the destination. | `usp_transfer_stock` |

## 1. Apply a payment

Records a customer's payment against the debt of an account. Anything paid above the debt is kept in the customer's favor.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Account | needs | number |
| Amount | needs | number |
| Final balance | returns | number |

### Rules, step by step

1. If amount is missing or amount is at most 0: **Reject** with “Invalid amount” (code -20003).
2. Find the account by its number.
3. If the account does not exist: **Reject** with “Account {account} does not exist” (code -20001).
4. If the account's status is “BLOCKED”: **Reject** with “Account blocked” (code -20002).
5. Set **remaining debt** to the account's debt − amount, rounded to 2 decimals.
6. Set **credit in favor** to the account's balance in favor.
7. Set **new status** to the account's status.
8. If remaining debt is at most 0:
    1. Set **credit in favor** to credit in favor − remaining debt, rounded to 2 decimals.
    2. Set **remaining debt** to 0.
    3. If new status is “OVERDUE”: set **new status** to “CURRENT”.
9. Update the account: debt = remaining debt; balance in favor = credit in favor; status = new status; last payment date = today.
10. Record a new movement: account = as given; kind = “PAYMENT”; amount = as given; date = the current date and time.
11. Return final balance = remaining debt.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| Amount is missing or amount is at most 0 | “Invalid amount” | -20003 | 41 |
| The account does not exist | “Account {account} does not exist” | -20001 | 79 |
| The account's status is “BLOCKED” | “Account blocked” | -20002 | 19 |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | number | changes debt, balance in favor, status, last payment date |
| Movements | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 09:20 | account 126; amount 1,000 | final balance 0 | 1 account changed, 1 movement added |
| 2026-01-05 11:06 | account 138; amount 0 | Rejected: Invalid amount | nothing |
| 2026-01-06 09:40 | account 104; amount 111,492 | Rejected: Account blocked | nothing |
| 2026-01-14 09:06 | account 926; amount 1,626,000 | Rejected: Account 926 does not exist | nothing |

### How solid this is

The rules reproduce **376 of 376** recorded executions exactly: result, messages and data changes. 141 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 5 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 5 of them.

## 2. Charge monthly interest

Calculates one month of interest plus tax on an account's debt and adds both to the debt.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Account | needs | number |
| Interest | returns | number |

### Rules, step by step

1. Find the account by its number.
2. If the account does not exist: stop with a system error: a required record does not exist (code -1403).
3. If the account's status is “BLOCKED” or the account's debt is 0: return interest = 0.
4. Find the rate tier (the rate tier whose kind is the account's kind and lower amount is at most the account's debt and upper amount is greater than the account's debt).
5. If the rate tier does not exist: **Reject** with “No rate tier configured for {the account's kind}” (code -20010).
6. Set **annual rate** to the rate tier's annual rate.
7. If the account's status is “OVERDUE”: set **annual rate** to annual rate × 1.5, rounded to 4 decimals.
8. Set **interest** to the account's debt × annual rate ÷ 12, rounded to 2 decimals.
9. Set **tax on interest** to interest × 0.19, rounded to 2 decimals.
10. Update the account: debt = its current debt + interest + tax on interest.
11. Record a new movement: account = as given; kind = “INTEREST”; amount = interest; date = the current date and time.
12. Record a new movement: account = as given; kind = “VAT”; amount = tax on interest; date = the current date and time.
13. Return interest = interest + tax on interest.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| The account does not exist | A required record does not exist | -1403 | 217 |
| The rate tier does not exist | “No rate tier configured for {the account's kind}” | -20010 | 17 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 1.5 | annual rate = annual rate × 1.5, rounded to 4 decimals | confirmed |
| 12 | interest = the account's debt × annual rate ÷ 12, rounded to 2 decimals | confirmed |
| 0.19 | tax on interest = interest × 0.19, rounded to 2 decimals | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | number | changes debt |
| Movements | — | adds |
| Rate tiers | kind, lower amount, upper amount | — |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 18:07 | account 128 | Rejected: No rate tier configured for REVOLVING | nothing |
| 2026-01-05 18:40 | account 104 | interest 0 | nothing |
| 2026-01-06 18:40 | account 112 | interest 119,222.53 | 1 account changed, 2 movements added |
| 2026-01-22 18:28 | account 908 | A required record does not exist | nothing |
| 2026-01-15 12:00 | account 102 | More than one record matches where one was expected | nothing |
| 2026-03-18 04:30 | account 105 | interest 0 | 2 movements added |

### How solid this is

The rules reproduce **540 of 540** recorded executions exactly: result, messages and data changes. 383 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 9 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 9 of them.

## 3. Flag overdue accounts

Daily review of all accounts: flags those that have gone too long without a payment and, on the last day of the month, charges them a late fee.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Accounts flagged | returns | number |

### Rules, step by step

1. Set **accounts flagged** to 0.
2. For each account whose debt is greater than 0 and status is not “BLOCKED”, in order of number:
    1. If the account's last payment date is missing: set **days without payment** to 9,999.
    2. Otherwise: set **days without payment** to the days elapsed from the account's last payment date to today.
    3. If days without payment is greater than 30:
        1. If the account's status is “CURRENT”:
            1. Update the account: status = “OVERDUE”.
            2. Record a new alert: account = the account's number; reason = “Past due over 30 days”; date = the current date and time.
            3. Add 1 to **accounts flagged**.
        2. If today is the last day of the month:
            1. Update the account: debt = its current debt + 5,000.
            2. Record a new movement: account = the account's number; kind = “LATE_FEE”; amount = 5,000; date = the current date and time.
3. Return accounts flagged.

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 9,999 | days without payment = 9,999 | exact value not confirmed |
| 30 | days without payment is greater than 30 | confirmed |
| 5,000 | debt = its current debt + 5,000 | confirmed |
| 5,000 | amount = 5,000 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | debt, number, status | changes debt; changes status |
| Alerts | — | adds |
| Movements | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 23:30 | (no inputs) | accounts flagged 22 | 22 alerts added, 22 accounts changed |
| 2026-01-06 23:30 | (no inputs) | accounts flagged 0 | nothing |
| 2026-01-31 23:30 | (no inputs) | accounts flagged 0 | 15 accounts changed, 15 movements added |
| 2026-02-28 23:30 | (no inputs) | accounts flagged 1 | 1 alert added, 8 accounts changed, 8 movements added |

### How solid this is

The rules reproduce **219 of 219** recorded executions exactly: result, messages and data changes. 137 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 8 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 7 of them.

Points the evidence does not settle, to confirm with someone who knows the business:

- The exact value 9,999 is not confirmed: a nearby value would explain the same cases.

## 4. Rate a customer's risk

Gives a customer a risk letter: A (lowest) to D (highest), N when the customer has no accounts and X when the customer does not exist.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Customer | needs | number |
| Risk letter | returns | text |

### Rules, step by step

1. Find the customer by its number.
2. If the customer does not exist: return “X”.
3. Set **number of accounts** to 0.
4. Set **problem accounts** to 0.
5. Set **total debt** to 0.
6. For each account whose customer is customer:
    1. Add 1 to **number of accounts**.
    2. Add the account's debt to **total debt**.
    3. If the account's status is “OVERDUE” or the account's status is “BLOCKED”: add 1 to **problem accounts**.
7. If number of accounts is 0: return “N”.
8. If problem accounts is 0:
    1. If the customer's segment is “SMB”:
        1. If total debt is greater than 10,000,000: return “B”.
    2. Otherwise, if total debt is greater than 3,000,000: return “B”.
    3. Return “A”.
9. If problem accounts is at least 2 or total debt is greater than 2,000,000: return “D”.
10. Return “C”.

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 10,000,000 | total debt is greater than 10,000,000 | confirmed |
| 3,000,000 | total debt is greater than 3,000,000 | confirmed |
| 2 | problem accounts is at least 2 | confirmed |
| 2,000,000 | total debt is greater than 2,000,000 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | customer | — |
| Customers | number | — |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 09:25 | customer 18 | result D | nothing |

### How solid this is

The rules reproduce **412 of 412** recorded executions exactly: result, messages and data changes. 144 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 15 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 15 of them.

## 5. Transfer money between accounts

Moves money from one account to another, charging a fee, enforcing a daily limit and setting the business day on which the transfer takes effect.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Origin | needs | number |
| Destination | needs | number |
| Amount | needs | number |
| Transfer number | returns | number |
| Value date | returns | date |

### Rules, step by step

1. If amount is missing or amount is at most 0: **Reject** with “Invalid amount” (code -20034).
2. If origin and destination are the same: **Reject** with “Origin and destination are the same” (code -20030).
3. Find the origin account by its number.
4. If the origin account does not exist: stop with a system error: a required record does not exist (code -1403).
5. Find the destination account by its number.
6. If the destination account does not exist: stop with a system error: a required record does not exist (code -1403).
7. If the origin account's status is “BLOCKED” or the destination account's status is “BLOCKED”: **Reject** with “Account blocked” (code -20031).
8. Find the origin account's customer (the customer whose number is the origin account's customer).
9. If the origin account's customer does not exist: stop with a system error: a required record does not exist (code -1403). **(never observed)**
10. Find the fee tier: the first fee tier whose segment is the origin account's customer's segment and starting amount is at most amount, by starting amount (highest first).
11. If the fee tier does not exist: stop with a system error: a required record does not exist (code -1403).
12. Set **fee** to amount × the fee tier's percentage, rounded to a whole number.
13. If fee is less than the fee tier's minimum fee: set **fee** to the fee tier's minimum fee.
14. If fee is greater than the fee tier's maximum fee: set **fee** to the fee tier's maximum fee.
15. If the origin account's customer and the destination account's customer are the same: set **fee** to 0.
16. Set **amount already sent today** to the total amount of the transfers whose origin is origin and status is “OK” and creation date is at least today (0 if there is none).
17. If amount already sent today + amount is greater than 2,000,000: **Reject** with “Daily limit exceeded” (code -20032).
18. If the origin account's balance in favor is less than amount + fee: **Reject** with “Insufficient balance” (code -20033).
19. Set **value date** to today.
20. If the time is 14:00 or later: set **value date** to today plus 1 day(s).
21. Repeat (at most 60 times):
    1. If value date falls on a weekend or the number of holidays whose date is value date is greater than 0: set **value date** to value date plus 1 day(s).
    2. Otherwise: stop repeating.
22. Update the origin account: balance in favor = its current balance in favor − amount − fee.
23. Update the destination account: balance in favor = its current balance in favor + amount.
24. Record a new audit entry: number = the new audit number; entity = “TRANSFER”; reference = the new transfer number; detail = “amount={amount} fee={fee}”; date = the current date and time.
25. If amount is at least 1,000,000: record a new audit entry: entity = “AMOUNT_ALERT”; reference = the new transfer number; detail = “origin={origin}”; date = the current date and time.
26. Record a new transfer: number = the new transfer number; origin = as given; destination = as given; amount = as given; fee = as calculated; value date = as calculated; creation date = the current date and time; status = “OK”.
27. Return transfer number = the new transfer number; value date.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| Amount is missing or amount is at most 0 | “Invalid amount” | -20034 | 27 |
| Origin and destination are the same | “Origin and destination are the same” | -20030 | 19 |
| The origin account does not exist | A required record does not exist | -1403 | 128 |
| The destination account does not exist | A required record does not exist | -1403 | 128 |
| The origin account's status is “BLOCKED” or the destination account's status is “BLOCKED” | “Account blocked” | -20031 | 31 |
| The origin account's customer does not exist | A required record does not exist | -1403 | 128 |
| The fee tier does not exist | A required record does not exist | -1403 | 128 |
| Amount already sent today + amount is greater than 2,000,000 | “Daily limit exceeded” | -20032 | 25 |
| The origin account's balance in favor is less than amount + fee | “Insufficient balance” | -20033 | 71 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 2,000,000 | amount already sent today + amount is greater than 2,000,000 | exact value not confirmed |
| 14 | the time is 14:00 or later | confirmed |
| 1,000,000 | amount is at least 1,000,000 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | number | changes balance in favor |
| Audit entries | — | adds |
| Customers | number | — |
| Holidays | date | — |
| Fee tiers | segment, starting amount | — |
| Transfers | amount, creation date, origin, status | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 21:28 | origin 138; destination 113; amount 1,500,000 | transfer number 20,000; value date 2026-01-06 | 2 audit entries added, 2 accounts changed, 1 transfer added |
| 2026-01-05 19:28 | origin 148; destination 140; amount 0 | Rejected: Invalid amount | nothing |
| 2026-01-05 08:02 | origin 116; destination 116; amount 1,000,000 | Rejected: Origin and destination are the same | nothing |
| 2026-01-07 13:59 | origin 104; destination 131; amount 820,000 | Rejected: Account blocked | nothing |
| 2026-01-09 12:47 | origin 136; destination 113; amount 820,000 | Rejected: Insufficient balance | nothing |
| 2026-01-11 07:38 | origin 105; destination 919; amount 500,000 | A required record does not exist | nothing |

### How solid this is

The rules reproduce **441 of 441** recorded executions exactly: result, messages and data changes. 164 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 21 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 19 of them.

Points the evidence does not settle, to confirm with someone who knows the business:

- The exact value 2,000,000 in “amount already sent today + amount is greater than 2,000,000” is not confirmed: a nearby value would explain the same cases.
- No case fell exactly on the limit of “creation date”, so whether the limit itself is included is not confirmed.

## 6. Reverse a transfer

Undoes a recent transfer, returning the amount and the fee. Every attempt is logged, including rejected ones.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Transfer number | needs | number |
| Reason | needs | text |

### Rules, step by step

1. Find the transfer by its number.
2. If the transfer does not exist:
    1. Record a new attempt entry: reference = transfer number; outcome = “NOT_FOUND”; detail = “id={transfer number}”; date = the current date and time. This entry is kept even if the operation is rejected.
    2. **Reject** with “Transfer does not exist” (code -20040).
3. If the transfer's status is not “OK”:
    1. Record a new attempt entry: reference = transfer number; outcome = “REJECTED”; detail = “status={the transfer's status}”; date = the current date and time. This entry is kept even if the operation is rejected.
    2. **Reject** with “Transfer not reversible” (code -20041).
4. If the days elapsed from the date of the transfer's creation date to today is greater than 7:
    1. Record a new attempt entry: reference = transfer number; outcome = “REJECTED”; detail = “window expired”; date = the current date and time. This entry is kept even if the operation is rejected.
    2. **Reject** with “Reversal window expired” (code -20042).
5. If reason is missing or the length of reason is less than 5:
    1. Record a new attempt entry: reference = transfer number; outcome = “REJECTED”; detail = “invalid reason”; date = the current date and time. This entry is kept even if the operation is rejected.
    2. **Reject** with “Invalid reason” (code -20043).
6. Update the account whose number is the transfer's origin: balance in favor = its current balance in favor + the transfer's amount + the transfer's fee.
7. Update the account whose number is the transfer's destination: balance in favor = its current balance in favor − the transfer's amount.
8. Update the transfer: status = “REVERSED”.
9. Record a new attempt entry: reference = transfer number; outcome = “OK”; detail = the first 200 characters of reason; date = the current date and time. This entry is kept even if the operation is rejected.
10. Finish.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| The transfer does not exist | “Transfer does not exist” | -20040 | 131 |
| The transfer's status is not “OK” | “Transfer not reversible” | -20041 | 24 |
| The days elapsed from the date of the transfer's creation date to today is greater than 7 | “Reversal window expired” | -20042 | 39 |
| Reason is missing or the length of reason is less than 5 | “Invalid reason” | -20043 | 31 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 7 | the days elapsed from the date of the transfer's creation date to today is greater than 7 | confirmed |
| 5 | the length of reason is less than 5 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | number | changes balance in favor |
| Attempt entries | — | adds |
| Transfers | number | changes status |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 18:18 | transfer number 16; reason (empty) | Rejected: Invalid reason | 1 attempt entry added |
| 2026-01-06 09:01 | transfer number 13; reason keying error on form | Rejected: Reversal window expired | 1 attempt entry added |
| 2026-01-07 16:12 | transfer number 20,000; reason fraud was reported | Completed | 1 attempt entry added, 2 accounts changed, 1 transfer changed |
| 2026-01-21 20:12 | transfer number 14; reason customer disputes charge | Rejected: Transfer not reversible | 1 attempt entry added |
| 2026-01-06 10:00 | transfer number 999; reason abcdef | Rejected: Transfer does not exist | 1 attempt entry added |

### How solid this is

The rules reproduce **266 of 266** recorded executions exactly: result, messages and data changes. 176 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 6 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 6 of them.

## 7. Withdraw cash at a teller

Pays out cash from an account's balance, with a cap per teller session and a charge on every third withdrawal of the session.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Account | needs | number |
| Amount | needs | number |
| Balance | returns | number |

### Rules, step by step

1. If amount is missing or amount is at most 0: **Reject** with “Invalid amount” (code -20050).
2. Set **total withdrawn** to the session's total withdrawn (starts at 0).
3. If total withdrawn + amount is greater than 500,000: **Reject** with “Session cap exceeded” (code -20051).
4. Find the account by its number.
5. If the account does not exist: stop with a system error: a required record does not exist (code -1403).
6. Set **withdrawal count** to the session's withdrawal count (starts at 0) + 1.
7. Remember for the rest of the session: withdrawal count = withdrawal count.
8. Set **charge** to 0.
9. If withdrawal count is a multiple of 3: set **charge** to 300.
10. If the account's balance in favor is less than amount + charge: **Reject** with “Insufficient balance” (code -20052).
11. Update the account: balance in favor = its current balance in favor − amount − charge.
12. Record a new withdrawal: account = as given; amount = as given; charge = as calculated; date = the current date and time.
13. Remember for the rest of the session: total withdrawn = total withdrawn + amount.
14. Return balance = the account's balance in favor − amount − charge.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| Amount is missing or amount is at most 0 | “Invalid amount” | -20050 | 49 |
| Total withdrawn + amount is greater than 500,000 | “Session cap exceeded” | -20051 | 12 |
| The account does not exist | A required record does not exist | -1403 | 89 |
| The account's balance in favor is less than amount + charge | “Insufficient balance” | -20052 | 232 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 500,000 | total withdrawn + amount is greater than 500,000 | confirmed |
| 3 | withdrawal count is a multiple of 3 | confirmed |
| 300 | charge = 300 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | number | changes balance in favor |
| Withdrawals | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 10:01 | account 138; amount 100,000 | balance 2,900,000 | 1 account changed, 1 withdrawal added |
| 2026-01-06 10:52 | account 131; amount 100,000 | Rejected: Insufficient balance | nothing |
| 2026-01-08 12:24 | account 129; amount 200,000 | Rejected: Session cap exceeded | nothing |
| 2026-01-09 15:23 | account 145; amount -1,000 | Rejected: Invalid amount | nothing |
| 2026-01-30 13:23 | account 902; amount 100,000 | A required record does not exist | nothing |
| 2026-01-15 12:00 | account 129; amount 0.005 | balance 2,999,999.995 | 1 withdrawal added |

### How solid this is

The rules reproduce **715 of 715** recorded executions exactly: result, messages and data changes. 225 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 9 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 9 of them.

## 8. Produce a customer statement

Builds a one-line summary of a customer's accounts and payments, classifies the customer and files the report.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Customer | needs | whole number |
| Payments since | needs | date |
| Summary | returns | text |
| Category | returns | text |

### Rules, step by step

1. Find the customer by its number.
2. If the customer does not exist: **Reject** with “Customer {customer filled with “0” to 6 characters} does not exist” (code -20060).
3. Set **statement text** to “{the customer's name with “ ” replaced by “_” in upper case} [{the customer's segment}] as of {the current date and time written as “DD-MON-YYYY”}”.
4. Set **total debt** to 0.
5. Group the accounts where the customer's number is customer and status is not “BLOCKED” by kind. For each group, in order of kind:
    1. Set **statement text** to “{statement text}; {the group's kind}:{the group's number of accounts}x{the group's total debt filled to 10 characters}”.
    2. Add the group's total debt to **total debt**.
6. Set **number of payments** to the number of movements where the account's customer is customer and kind is “PAYMENT” and date is at least payments since.
7. Set **amount paid** to the total amount of the movements where the account's customer is customer and kind is “PAYMENT” and date is at least payments since (0 if there is none).
8. Set **statement text** to “{statement text}; payments={number of payments} for {amount paid}”.
9. Set **category** to a value according to the customer's segment: “SMB” → “BUSINESS”; “RETAIL” → “PERSONAL”; any other → “OTHER”.
10. If number of payments is 0 and total debt is greater than 1,000,000: set **category** to “{category}-RISK”.
11. Record a new report: customer = as given; date = the current date and time; category = as calculated; text = statement text.
12. Return summary = statement text; category.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| The customer does not exist | “Customer {customer filled with “0” to 6 characters} does not exist” | -20060 | 93 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 1,000,000 | total debt is greater than 1,000,000 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Accounts | customer, status | — |
| Customers | number | — |
| Movements | amount, date, kind | — |
| Reports | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 18:00 | customer 22; payments since 2025-12-01 | Rejected: Customer 000022 does not exist | nothing |
| 2026-01-05 09:28 | customer 5; payments since 2025-12-01 | summary ELLEN_MOORE [RETAIL] as of 05-JAN-2026; CONSUMER:2x   5696000; MORTGAGE:1x  59947000; payments=0 for 0; category PERSONAL-RISK | 1 report added |

### How solid this is

The rules reproduce **287 of 287** recorded executions exactly: result, messages and data changes. 147 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 6 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 4 of them.

Points the evidence does not settle, to confirm with someone who knows the business:

- No case fell exactly on the limit of “date”, so whether the limit itself is included is not confirmed.

## 9. Register a sale

Sells a quantity of a product to a customer on credit, applying the volume discount.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Customer | needs | whole number |
| Product | needs | whole number |
| Quantity | needs | whole number |
| Total | returns | number |

### Rules, step by step

1. If quantity is missing or quantity is at most 0: **Reject** with “Invalid quantity” (code -20001).
2. Find the product by its number.
3. If the product does not exist or the product's active is not “Y”: **Reject** with “Product not available” (code -20002).
4. If the product's stock is less than quantity: **Reject** with “Insufficient stock” (code -20003).
5. Find the customer by its number.
6. If the customer does not exist: **Reject** with “Customer does not exist” (code -20004).
7. Take **discount rate** from the first discount whose starting quantity is at most quantity, by starting quantity (highest first).
8. Set **sale total** to the product's price × quantity × (1 − discount rate), rounded to a whole number.
9. If the customer's debt + sale total is greater than the customer's credit limit: **Reject** with “Credit limit exceeded” (code -20005).
10. Update the product: stock = its current stock − quantity.
11. Update the customer: debt = its current debt + sale total.
12. Record a new sale: customer = as given; product = as given; quantity = as given; total = sale total.
13. Return total = sale total.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| Quantity is missing or quantity is at most 0 | “Invalid quantity” | -20001 | 66 |
| The product does not exist or the product's active is not “Y” | “Product not available” | -20002 | 90 |
| The product's stock is less than quantity | “Insufficient stock” | -20003 | 128 |
| The customer does not exist | “Customer does not exist” | -20004 | 39 |
| The customer's debt + sale total is greater than the customer's credit limit | “Credit limit exceeded” | -20005 | 131 |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Customers | number | changes debt |
| Discounts | starting quantity | — |
| Products | number | changes stock |
| Sales | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 16:07 | customer 26; product 10; quantity 60 | Rejected: Insufficient stock | nothing |
| 2026-01-05 09:08 | customer 8; product 35; quantity 3 | Rejected: Credit limit exceeded | nothing |
| 2026-01-06 20:28 | customer 27; product 14; quantity 50 | total 741,664 | 1 customer changed, 1 product changed, 1 sale added |
| 2026-01-07 14:08 | customer 14; product 10; quantity 0 | Rejected: Invalid quantity | nothing |
| 2026-01-08 13:21 | customer 19; product 22; quantity 50 | Rejected: Product not available | nothing |
| 2026-01-15 09:04 | customer 31; product 10; quantity 5 | Rejected: Customer does not exist | nothing |

### How solid this is

The rules reproduce **635 of 635** recorded executions exactly: result, messages and data changes. 234 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 7 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 7 of them.

## 10. Move stock between warehouses

Moves units of a product from one warehouse to another, respecting the capacity of the destination.

### Information needed and returned

| Item | Direction | Type |
| --- | --- | --- |
| Origin | needs | whole number |
| Destination | needs | whole number |
| Product | needs | whole number |
| Quantity | needs | whole number |
| Origin balance | returns | whole number |

### Rules, step by step

1. If quantity is missing or quantity is at most 0: **Reject** with “Invalid quantity” (code -20001).
2. If origin and destination are the same: **Reject** with “Origin equals destination” (code -20002).
3. Find the origin stock (the stock record whose warehouse is origin and product is product).
4. If the origin stock does not exist or the origin stock's quantity is less than quantity: **Reject** with “Insufficient stock at origin” (code -20003).
5. Find the destination warehouse (the warehouse capacity whose warehouse is destination).
6. If the destination warehouse does not exist: **Reject** with “Destination warehouse does not exist” (code -20004).
7. Set **units already stored there** to the total quantity of the stock records whose warehouse is destination (0 if there is none).
8. If units already stored there + quantity is greater than the destination warehouse's maximum units: **Reject** with “Destination capacity exceeded” (code -20005).
9. Set **urgent flag** to “N”.
10. If quantity is at least 100: set **urgent flag** to “Y”.
11. Update the stock record whose warehouse is origin and product is product: quantity = its current quantity − quantity.
12. Update the stock record whose warehouse is destination and product is product: quantity = its current quantity + quantity.
13. If the number of records affected is 0: record a new stock record: warehouse = destination; product = as given; quantity = as given.
14. Record a new stock movement: origin = as given; destination = as given; product = as given; quantity = as given; urgent = urgent flag.
15. Find the updated origin stock (the stock record whose warehouse is origin and product is product).
16. Return origin balance = the updated origin stock's quantity.

### When it refuses to proceed

| Situation | Message | Code | Times seen (by code) |
| --- | --- | --- | --- |
| Quantity is missing or quantity is at most 0 | “Invalid quantity” | -20001 | 44 |
| Origin and destination are the same | “Origin equals destination” | -20002 | 61 |
| The origin stock does not exist or the origin stock's quantity is less than quantity | “Insufficient stock at origin” | -20003 | 204 |
| The destination warehouse does not exist | “Destination warehouse does not exist” | -20004 | 36 |
| Units already stored there + quantity is greater than the destination warehouse's maximum units | “Destination capacity exceeded” | -20005 | 22 |

### Fixed business values

These numbers are written into the logic; changing them means changing the system.

| Value | Where it applies | Evidence |
| --- | --- | --- |
| 100 | quantity is at least 100 | confirmed |

### Information read and changed

| Information | Looked up by / read | Effect |
| --- | --- | --- |
| Warehouse capacities | warehouse | — |
| Stock records | product, quantity, warehouse | adds; changes quantity |
| Stock movements | — | adds |

### Real examples

| When | Input | Result | Changes made |
| --- | --- | --- | --- |
| 2026-01-05 17:05 | origin 5; destination 5; product 6; quantity 1 | Rejected: Origin equals destination | nothing |
| 2026-01-05 15:33 | origin 1; destination 4; product 7; quantity 20 | Rejected: Destination capacity exceeded | nothing |
| 2026-01-05 14:28 | origin 2; destination 1; product 7; quantity 2 | origin balance 149 | 2 stock records changed, 1 stock movement added |
| 2026-01-06 14:04 | origin 1; destination 1; product 6; quantity 0 | Rejected: Invalid quantity | nothing |
| 2026-01-06 09:45 | origin 5; destination 2; product 6; quantity 1 | Rejected: Insufficient stock at origin | nothing |
| 2026-01-07 12:44 | origin 2; destination 5; product 1; quantity 20 | Rejected: Destination warehouse does not exist | nothing |

### How solid this is

The rules reproduce **433 of 433** recorded executions exactly: result, messages and data changes. 200 of those were new tests generated after the rules were written, none of which contradicted them. As a check on the evidence itself, 9 deliberate small errors were introduced into the rules, one at a time; the recorded executions exposed 9 of them.

## Appendix: which operations touch which information

Use this table to see what else may be affected before changing an operation.

| Information | Changed by | Only read by |
| --- | --- | --- |
| Accounts | Apply a payment, Charge monthly interest, Flag overdue accounts, Transfer money between accounts, Reverse a transfer, Withdraw cash at a teller | Rate a customer's risk, Produce a customer statement |
| Alerts | Flag overdue accounts | — |
| Attempt entries | Reverse a transfer | — |
| Audit entries | Transfer money between accounts | — |
| Customers | Register a sale | Rate a customer's risk, Transfer money between accounts, Produce a customer statement |
| Discounts | — | Register a sale |
| Fee tiers | — | Transfer money between accounts |
| Holidays | — | Transfer money between accounts |
| Movements | Apply a payment, Charge monthly interest, Flag overdue accounts | Produce a customer statement |
| Products | Register a sale | — |
| Rate tiers | — | Charge monthly interest |
| Reports | Produce a customer statement | — |
| Sales | Register a sale | — |
| Stock movements | Move stock between warehouses | — |
| Stock records | Move stock between warehouses | — |
| Transfers | Transfer money between accounts, Reverse a transfer | — |
| Warehouse capacities | — | Move stock between warehouses |
| Withdrawals | Withdraw cash at a teller | — |
