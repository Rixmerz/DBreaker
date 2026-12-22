CREATE OR REPLACE PROCEDURE pr_evaluate_delinquency(
  p_flagged OUT NUMBER
) AS
  c_grace_days CONSTANT PLS_INTEGER := 30;
  c_late_fee  CONSTANT NUMBER := 5000;
  v_today     DATE := TRUNC(SYSDATE);
  v_month_end BOOLEAN := (LAST_DAY(v_today) = v_today);
  CURSOR c_accts IS
    SELECT id, status, debt_balance, last_payment_date
      FROM accounts
     WHERE debt_balance > 0
       AND status <> 'BLOCKED'
     ORDER BY id;
BEGIN
  p_flagged := 0;
  FOR r IN c_accts LOOP
    IF r.last_payment_date IS NULL OR r.last_payment_date < v_today - c_grace_days THEN
      IF r.status = 'CURRENT' THEN
        UPDATE accounts SET status = 'OVERDUE' WHERE id = r.id;
        INSERT INTO alerts (id, account_id, reason, event_date)
        VALUES (seq_alerts.NEXTVAL, r.id, 'Past due over ' || c_grace_days || ' days', SYSDATE);
        p_flagged := p_flagged + 1;
      END IF;
      IF v_month_end THEN
        UPDATE accounts SET debt_balance = debt_balance + c_late_fee WHERE id = r.id;
        INSERT INTO movements (id, account_id, kind, amount, event_date)
        VALUES (seq_movements.NEXTVAL, r.id, 'LATE_FEE', c_late_fee, SYSDATE);
      END IF;
    END IF;
  END LOOP;
END;
