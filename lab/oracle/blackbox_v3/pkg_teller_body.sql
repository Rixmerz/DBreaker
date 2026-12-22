CREATE OR REPLACE PACKAGE BODY pkg_teller AS
  c_session_cap CONSTANT NUMBER := 500000;
  c_charge       CONSTANT NUMBER := 300;
  g_total  NUMBER := 0;
  g_call_count PLS_INTEGER := 0;

  PROCEDURE withdraw(p_account_id IN NUMBER, p_amount IN NUMBER, p_balance OUT NUMBER) IS
    v_credit accounts.credit_balance%TYPE;
    v_charge NUMBER := 0;
  BEGIN
    IF p_amount IS NULL OR p_amount <= 0 THEN
      RAISE_APPLICATION_ERROR(-20050, 'Invalid amount');
    END IF;
    IF g_total + p_amount > c_session_cap THEN
      RAISE_APPLICATION_ERROR(-20051, 'Session cap exceeded');
    END IF;
    SELECT credit_balance INTO v_credit FROM accounts WHERE id = p_account_id;
    g_call_count := g_call_count + 1;
    IF MOD(g_call_count, 3) = 0 THEN
      v_charge := c_charge;
    END IF;
    IF v_credit < p_amount + v_charge THEN
      RAISE_APPLICATION_ERROR(-20052, 'Insufficient balance');
    END IF;
    UPDATE accounts SET credit_balance = credit_balance - p_amount - v_charge WHERE id = p_account_id;
    INSERT INTO withdrawals (id, account_id, amount, charge, event_date)
    VALUES (seq_withdrawals.NEXTVAL, p_account_id, p_amount, v_charge, SYSDATE);
    g_total := g_total + p_amount;
    p_balance := v_credit - p_amount - v_charge;
  END;

  FUNCTION session_withdrawals RETURN NUMBER IS
  BEGIN
    RETURN g_call_count;
  END;
END pkg_teller;
