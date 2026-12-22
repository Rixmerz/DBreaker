CREATE OR REPLACE PROCEDURE pr_apply_payment(
  p_account_id   IN  NUMBER,
  p_amount       IN  NUMBER,
  p_final_balance OUT NUMBER
) AS
  v_debt   accounts.debt_balance%TYPE;
  v_credit   accounts.credit_balance%TYPE;
  v_status  accounts.status%TYPE;
  v_excess  NUMBER;
BEGIN
  IF p_amount IS NULL OR p_amount <= 0 THEN
    RAISE_APPLICATION_ERROR(-20003, 'Invalid amount');
  END IF;

  BEGIN
    SELECT debt_balance, credit_balance, status
      INTO v_debt, v_credit, v_status
      FROM accounts
     WHERE id = p_account_id
       FOR UPDATE;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20001, 'Account ' || p_account_id || ' does not exist');
  END;

  IF v_status = 'BLOCKED' THEN
    RAISE_APPLICATION_ERROR(-20002, 'Account blocked');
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
     SET debt_balance       = v_debt,
         credit_balance       = v_credit,
         status            = v_status,
         last_payment_date = TRUNC(SYSDATE)
   WHERE id = p_account_id;

  INSERT INTO movements (id, account_id, kind, amount, event_date)
  VALUES (seq_movements.NEXTVAL, p_account_id, 'PAYMENT', p_amount, SYSDATE);

  p_final_balance := v_debt;
END;
