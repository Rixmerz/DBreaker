CREATE OR REPLACE PROCEDURE mig.pkg_teller__withdraw(IN p_account_id numeric, IN p_amount numeric, OUT p_balance numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_total numeric;
  v_c mig.accounts%ROWTYPE;
  v_n numeric;
  v_charge numeric;
BEGIN
  IF (p_amount IS NULL) THEN
    PERFORM compat.raise_app_error((-20050::numeric), ('Invalid amount')::text);
  END IF;
  IF (p_amount <= 0::numeric) THEN
    PERFORM compat.raise_app_error((-20050::numeric), ('Invalid amount')::text);
  END IF;
  v_total := coalesce((compat.pkg_get('pkg_teller.total'))::numeric, 0::numeric);
  IF ((v_total + p_amount) > 500000::numeric) THEN
    PERFORM compat.raise_app_error((-20051::numeric), ('Session cap exceeded')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_c FROM accounts accounts WHERE accounts.id = p_account_id;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_n := (coalesce((compat.pkg_get('pkg_teller.counter'))::numeric, 0::numeric) + 1::numeric);
  PERFORM compat.pkg_set('pkg_teller.counter', (v_n)::text);
  v_charge := 0::numeric;
  IF ((v_n - (trunc(compat.div(v_n, 3::numeric), 0) * 3::numeric)) = 0::numeric) THEN
    v_charge := 300::numeric;
  END IF;
  IF (v_c.credit_balance < (p_amount + v_charge)) THEN
    PERFORM compat.raise_app_error((-20052::numeric), ('Insufficient balance')::text);
  END IF;
  UPDATE accounts t SET credit_balance = ((t.credit_balance - p_amount) - v_charge) WHERE t.id = p_account_id;
  INSERT INTO withdrawals (id, account_id, amount, charge, event_date)
    VALUES (nextval('seq_withdrawals')::numeric, p_account_id, p_amount, v_charge, compat.sysdate());
  PERFORM compat.pkg_set('pkg_teller.total', ((v_total + p_amount))::text);
  p_balance := ((v_c.credit_balance - p_amount) - v_charge);
  RETURN;
END;
$body$;
