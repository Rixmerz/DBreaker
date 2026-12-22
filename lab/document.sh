#!/usr/bin/env bash
# Regenerate docs/BUSINESS_LOGIC.{md,html} from the certified lab handlers (no database needed).
set -euo pipefail
cd "$(dirname "$0")/.."
"${PYTHON:-.venv/bin/python}" -m dbreaker document \
  runs/pr_apply_payment runs/pr_calculate_interest runs/pr_evaluate_delinquency runs/fn_risk_category \
  runs_eff_low/pr_transfer runs_eff_low/pr_reverse_transfer runs3_eff_low/pkg_teller.withdraw \
  runs_v4_agent/pr_customer_statement runs_pg_agent/fn_register_sale runs_mssql_agent/usp_transfer_stock \
  --glossary lab/glossary.json --title "Business Logic Specification: Lab Bank, Store and Warehouse"
