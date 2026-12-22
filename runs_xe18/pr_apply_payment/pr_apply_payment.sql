CREATE OR REPLACE PROCEDURE mig.pr_apply_payment(IN p_account_id numeric, IN p_amount numeric, OUT p_final_balance numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_acct mig.accounts%ROWTYPE;
  v_debt numeric;
  v_credit numeric;
  v_status text;
BEGIN
  IF ((p_amount IS NULL) OR (p_amount <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Invalid amount')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_acct FROM accounts accounts WHERE accounts.id = p_account_id;
  EXCEPTION
    WHEN no_data_found THEN v_acct := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_acct IS NULL) THEN
    PERFORM compat.raise_app_error((-20001::numeric), (concat(concat('Account ', compat.to_char(p_account_id)), ' does not exist'))::text);
  END IF;
  IF (v_acct.status = 'BLOCKED') THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Account blocked')::text);
  END IF;
  v_debt := v_acct.debt_balance;
  v_credit := v_acct.credit_balance;
  v_status := v_acct.status;
  IF (p_amount > v_debt) THEN
    v_credit := (v_credit + (p_amount - v_debt));
    v_debt := 0::numeric;
  ELSE
    v_debt := round((v_debt - p_amount), 2);
  END IF;
  IF ((v_debt = 0::numeric) AND (v_status = 'OVERDUE')) THEN
    v_status := 'CURRENT';
  END IF;
  UPDATE accounts t SET debt_balance = v_debt, credit_balance = v_credit, status = v_status, last_payment_date = date_trunc('day', compat.sysdate()) WHERE t.id = p_account_id;
  INSERT INTO movements (id, account_id, kind, amount, event_date)
    VALUES (nextval('seq_movements')::numeric, p_account_id, 'PAYMENT', p_amount, compat.sysdate());
  p_final_balance := v_debt;
  RETURN;
END;
$body$;
