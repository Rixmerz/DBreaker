# Cutover router: pr_apply_payment

Regions ready: 2/4. Calls go to the **new** system only when they match one of these rules; everything else stays on the **legacy** system.

- p_amount <= 0

## Evaluation on held-out observations

- held-out calls: 141
- routed to new: 4 (3%)
- routed to new but in a region that is NOT ready: 0
- calls in ready regions: 16
- state lookups used: p_account_id -> accounts.id
