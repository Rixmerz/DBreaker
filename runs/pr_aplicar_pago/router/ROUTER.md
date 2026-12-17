# Cutover router: pr_aplicar_pago

Regions ready: 2/4. Calls go to the **new** system only when they match one of these rules; everything else stays on the **legacy** system.

- p_monto <= 0

## Evaluation on held-out observations

- held-out calls: 142
- routed to new: 9 (6%)
- routed to new but in a region that is NOT ready: 0
- calls in ready regions: 23
- state lookups used: p_cuenta_id -> cuentas.id
