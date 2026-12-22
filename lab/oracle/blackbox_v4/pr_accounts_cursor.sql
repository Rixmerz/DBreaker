CREATE OR REPLACE PROCEDURE pr_accounts_cursor(p_customer_id IN NUMBER, p_rc OUT SYS_REFCURSOR) AS
BEGIN
  OPEN p_rc FOR SELECT id, kind, debt_balance FROM accounts WHERE customer_id = p_customer_id ORDER BY id;
END;
