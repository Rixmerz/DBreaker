CREATE OR REPLACE PROCEDURE mig.pr_calculate_interest(IN p_account_id numeric, OUT p_interest numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_acct mig.accounts%ROWTYPE;
  v_t mig.tbl_rates%ROWTYPE;
  v_rate numeric;
  v_interest numeric;
  v_vat numeric;
BEGIN
  BEGIN
    SELECT accounts.* INTO STRICT v_acct FROM accounts accounts WHERE accounts.id = p_account_id;
  EXCEPTION
    WHEN no_data_found THEN v_acct := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_acct IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_acct.status = 'BLOCKED') OR (v_acct.debt_balance = 0::numeric)) THEN
    p_interest := 0::numeric;
    RETURN;
  END IF;
  BEGIN
    SELECT tbl_rates.* INTO STRICT v_t FROM tbl_rates tbl_rates WHERE tbl_rates.kind = v_acct.kind AND tbl_rates.amount_min <= v_acct.debt_balance AND tbl_rates.amount_max > v_acct.debt_balance;
  EXCEPTION
    WHEN no_data_found THEN v_t := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_t IS NULL) THEN
    PERFORM compat.raise_app_error((-20010::numeric), (concat('No rate tier configured for ', v_acct.kind))::text);
  END IF;
  v_rate := v_t.annual_rate;
  IF (v_acct.status = 'OVERDUE') THEN
    v_rate := round((v_rate * 1.5::numeric), 4);
  END IF;
  v_interest := round(compat.div((v_acct.debt_balance * v_rate), 12::numeric), 2);
  v_vat := round((v_interest * 0.19::numeric), 2);
  UPDATE accounts t SET debt_balance = ((t.debt_balance + v_interest) + v_vat) WHERE t.id = p_account_id;
  INSERT INTO movements (id, account_id, kind, amount, event_date)
    VALUES (nextval('seq_movements')::numeric, p_account_id, 'INTEREST', v_interest, compat.sysdate());
  INSERT INTO movements (id, account_id, kind, amount, event_date)
    VALUES (nextval('seq_movements')::numeric, p_account_id, 'VAT', v_vat, compat.sysdate());
  p_interest := (v_interest + v_vat);
  RETURN;
END;
$body$;
