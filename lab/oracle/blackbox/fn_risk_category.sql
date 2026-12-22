CREATE OR REPLACE FUNCTION fn_risk_category(
  p_customer_id IN NUMBER
) RETURN VARCHAR2 AS
  v_total    NUMBER := 0;
  v_overdue_n  PLS_INTEGER := 0;
  v_accounts  PLS_INTEGER := 0;
  v_segment customers.segment%TYPE;
BEGIN
  SELECT segment INTO v_segment FROM customers WHERE id = p_customer_id;

  FOR r IN (SELECT status, debt_balance FROM accounts WHERE customer_id = p_customer_id) LOOP
    v_accounts := v_accounts + 1;
    v_total   := v_total + r.debt_balance;
    IF r.status IN ('OVERDUE', 'BLOCKED') THEN
      v_overdue_n := v_overdue_n + 1;
    END IF;
  END LOOP;

  IF v_accounts = 0 THEN
    RETURN 'N';
  ELSIF v_overdue_n >= 2 OR (v_overdue_n = 1 AND v_total > 2000000) THEN
    RETURN 'D';
  ELSIF v_overdue_n = 1 THEN
    RETURN 'C';
  ELSIF v_total > CASE v_segment WHEN 'SMB' THEN 10000000 ELSE 3000000 END THEN
    RETURN 'B';
  ELSE
    RETURN 'A';
  END IF;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RETURN 'X';
END;
