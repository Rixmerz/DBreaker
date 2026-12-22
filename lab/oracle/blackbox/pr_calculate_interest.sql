CREATE OR REPLACE PROCEDURE pr_calculate_interest(
  p_account_id IN  NUMBER,
  p_interest   OUT NUMBER
) AS
  c_vat      CONSTANT NUMBER := 0.19;
  v_acct      accounts%ROWTYPE;
  v_rate     tbl_rates.annual_rate%TYPE;
  v_interest  NUMBER;
  v_vat      NUMBER;
BEGIN
  SELECT * INTO v_acct FROM accounts WHERE id = p_account_id;

  IF v_acct.status = 'BLOCKED' OR v_acct.debt_balance = 0 THEN
    p_interest := 0;
    RETURN;
  END IF;

  BEGIN
    SELECT annual_rate INTO v_rate
      FROM tbl_rates
     WHERE kind = v_acct.kind
       AND v_acct.debt_balance >= amount_min
       AND v_acct.debt_balance <  amount_max;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20010, 'No rate tier configured for ' || v_acct.kind);
  END;

  IF v_acct.status = 'OVERDUE' THEN
    v_rate := v_rate * 1.5;
  END IF;

  v_interest := ROUND(v_acct.debt_balance * v_rate / 12, 2);
  v_vat     := ROUND(v_interest * c_vat, 2);

  UPDATE accounts
     SET debt_balance = debt_balance + v_interest + v_vat
   WHERE id = p_account_id;

  INSERT INTO movements (id, account_id, kind, amount, event_date)
  VALUES (seq_movements.NEXTVAL, p_account_id, 'INTEREST', v_interest, SYSDATE);
  INSERT INTO movements (id, account_id, kind, amount, event_date)
  VALUES (seq_movements.NEXTVAL, p_account_id, 'VAT', v_vat, SYSDATE);

  p_interest := v_interest + v_vat;
END;
