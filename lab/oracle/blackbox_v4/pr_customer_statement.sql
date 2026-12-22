CREATE OR REPLACE PROCEDURE pr_customer_statement(
  p_customer_id IN  PLS_INTEGER,
  p_from      IN  DATE,
  p_summary    OUT VARCHAR2,
  p_category  OUT VARCHAR2
) AS
  v_name   customers.name%TYPE;
  v_segment customers.segment%TYPE;
  v_txt      VARCHAR2(4000);
  v_payments    NUMBER;
  v_amount    NUMBER;
  v_debt    NUMBER := 0;
BEGIN
  BEGIN
    SELECT name, segment INTO v_name, v_segment FROM customers WHERE id = p_customer_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20060, 'Customer ' || LPAD(p_customer_id, 6, '0') || ' does not exist');
  END;

  v_txt := UPPER(REPLACE(v_name, ' ', '_')) || ' [' || v_segment || '] as of ' || TO_CHAR(SYSDATE, 'DD-MON-YYYY');

  FOR r IN (SELECT c.kind, COUNT(*) AS n, SUM(c.debt_balance) AS debt, MAX(c.debt_balance) AS largest
              FROM accounts c
              JOIN customers k ON k.id = c.customer_id
             WHERE k.id = p_customer_id AND c.status <> 'BLOCKED'
             GROUP BY c.kind
             ORDER BY c.kind) LOOP
    v_txt := v_txt || '; ' || r.kind || ':' || r.n || 'x' || LPAD(TO_CHAR(r.debt), 10, ' ');
    v_debt := v_debt + r.debt;
  END LOOP;

  SELECT COUNT(*), NVL(SUM(m.amount), 0) INTO v_payments, v_amount
    FROM movements m
    JOIN accounts c ON c.id = m.account_id
   WHERE c.customer_id = p_customer_id AND m.kind = 'PAYMENT' AND m.event_date >= p_from;

  v_txt := v_txt || '; payments=' || v_payments || ' for ' || v_amount;

  SELECT DECODE(v_segment, 'SMB', 'BUSINESS', 'RETAIL', 'PERSONAL', 'OTHER') INTO p_category FROM dual;
  IF v_payments = 0 AND v_debt > 1000000 THEN
    p_category := p_category || '-RISK';
  END IF;

  INSERT INTO reports (id, customer_id, generated, category, body)
  VALUES (seq_reports.NEXTVAL, p_customer_id, SYSDATE, p_category, v_txt);

  p_summary := SUBSTR(v_txt, 1, 200);
END;
