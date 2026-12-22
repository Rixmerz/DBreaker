CREATE OR REPLACE FUNCTION mig.fn_risk_category(IN p_customer_id numeric)
RETURNS text
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_cl mig.customers%ROWTYPE;
  v_n numeric;
  v_prob numeric;
  v_tot numeric;
  v_r mig.accounts%ROWTYPE;
BEGIN
  BEGIN
    SELECT customers.* INTO STRICT v_cl FROM customers customers WHERE customers.id = p_customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cl := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cl IS NULL) THEN
    RETURN 'X';
  END IF;
  v_n := 0::numeric;
  v_prob := 0::numeric;
  v_tot := 0::numeric;
  FOR v_r IN SELECT accounts.* FROM accounts accounts WHERE accounts.customer_id = p_customer_id LOOP
    v_n := (v_n + 1::numeric);
    v_tot := (v_tot + v_r.debt_balance);
    IF ((v_r.status = 'OVERDUE') OR (v_r.status = 'BLOCKED')) THEN
      v_prob := (v_prob + 1::numeric);
    END IF;
  END LOOP;
  IF (v_n = 0::numeric) THEN
    RETURN 'N';
  END IF;
  IF (v_prob = 0::numeric) THEN
    IF (v_cl.segment = 'SMB') THEN
      IF (v_tot > 10000000::numeric) THEN
        RETURN 'B';
      END IF;
    ELSIF (v_tot > 3000000::numeric) THEN
      RETURN 'B';
    END IF;
    RETURN 'A';
  END IF;
  IF ((v_prob >= 2::numeric) OR (v_tot > 2000000::numeric)) THEN
    RETURN 'D';
  END IF;
  RETURN 'C';
  PERFORM compat.raise_app_error(-6503, 'PL/SQL: Function returned without value');
END;
$body$;
