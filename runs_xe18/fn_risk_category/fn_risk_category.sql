CREATE OR REPLACE FUNCTION mig.fn_risk_category(IN p_customer_id numeric)
RETURNS text
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_cust mig.customers%ROWTYPE;
  v_total numeric;
  v_overdue_n numeric;
  v_n numeric;
  v_r mig.accounts%ROWTYPE;
  v_limit_amt numeric;
BEGIN
  BEGIN
    SELECT customers.* INTO STRICT v_cust FROM customers customers WHERE customers.id = p_customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cust := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cust IS NULL) THEN
    RETURN 'X';
  END IF;
  v_total := 0::numeric;
  v_overdue_n := 0::numeric;
  v_n := 0::numeric;
  FOR v_r IN SELECT accounts.* FROM accounts accounts WHERE accounts.customer_id = p_customer_id LOOP
    v_n := (v_n + 1::numeric);
    v_total := (v_total + v_r.debt_balance);
    IF (v_r.status IN ('OVERDUE', 'BLOCKED')) THEN
      v_overdue_n := (v_overdue_n + 1::numeric);
    END IF;
  END LOOP;
  IF (v_n = 0::numeric) THEN
    RETURN 'N';
  END IF;
  IF ((v_overdue_n >= 2::numeric) OR ((v_overdue_n = 1::numeric) AND (v_total > 2000000::numeric))) THEN
    RETURN 'D';
  END IF;
  IF (v_overdue_n = 1::numeric) THEN
    RETURN 'C';
  END IF;
  v_limit_amt := (CASE WHEN (v_cust.segment = 'SMB') THEN 10000000::numeric ELSE 3000000::numeric END);
  IF (v_total > v_limit_amt) THEN
    RETURN 'B';
  END IF;
  RETURN 'A';
  PERFORM compat.raise_app_error(-6503, 'PL/SQL: Function returned without value');
END;
$body$;
