-- "Literal" translation of pr_apply_payment in the style of an automatic converter
-- (such as ora2pg), made with access to the source. It contains typical pitfalls:
--  * PostgreSQL's '||' returns NULL with a NULL operand (Oracle ignores it);
--  * Oracle %TYPE variables round to the column's scale; here they were
--    declared as numeric without scale;
--  * RAISE_APPLICATION_ERROR translated to RAISE EXCEPTION 'ORA-2000x: ...'.
CREATE OR REPLACE PROCEDURE mig.pr_apply_payment(
  p_account_id IN numeric, p_amount IN numeric, OUT p_final_balance numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $$
DECLARE
  v_debt  numeric;
  v_credit  numeric;
  v_status varchar(10);
  v_excess numeric;
BEGIN
  IF p_amount IS NULL OR p_amount <= 0 THEN
    RAISE EXCEPTION 'ORA-20003: Invalid amount';
  END IF;

  SELECT debt_balance, credit_balance, status INTO v_debt, v_credit, v_status
    FROM accounts WHERE id = p_account_id FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION '%', 'ORA-20001: Account ' || p_account_id || ' does not exist';
  END IF;

  IF v_status = 'BLOCKED' THEN
    RAISE EXCEPTION 'ORA-20002: Account blocked';
  END IF;

  IF p_amount > v_debt THEN
    v_excess := p_amount - v_debt;
    v_debt  := 0;
    v_credit  := v_credit + v_excess;
  ELSE
    v_debt := v_debt - p_amount;
  END IF;

  IF v_debt = 0 AND v_status = 'OVERDUE' THEN
    v_status := 'CURRENT';
  END IF;

  UPDATE accounts
     SET debt_balance = v_debt, credit_balance = v_credit, status = v_status,
         last_payment_date = date_trunc('day', compat.sysdate())
   WHERE id = p_account_id;

  INSERT INTO movements (id, account_id, kind, amount, event_date)
  VALUES (nextval('seq_movements'), p_account_id, 'PAYMENT', p_amount, compat.sysdate());

  p_final_balance := v_debt;
END;
$$;
