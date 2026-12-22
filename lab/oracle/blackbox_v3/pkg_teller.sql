CREATE OR REPLACE PACKAGE pkg_teller AS
  PROCEDURE withdraw(p_account_id IN NUMBER, p_amount IN NUMBER, p_balance OUT NUMBER);
  FUNCTION session_withdrawals RETURN NUMBER;
END pkg_teller;
