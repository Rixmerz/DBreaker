CREATE OR REPLACE PROCEDURE mig.pr_evaluate_delinquency(OUT p_flagged numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_today timestamp;
  v_month_end boolean;
  v_n numeric;
  v_c mig.accounts%ROWTYPE;
  v_days numeric;
BEGIN
  v_today := compat.sysdate();
  v_month_end := (date_trunc('day', v_today) = date_trunc('day', compat.last_day(v_today)));
  v_n := 0::numeric;
  FOR v_c IN SELECT accounts.* FROM accounts accounts WHERE accounts.debt_balance > 0::numeric AND accounts.status <> 'BLOCKED' ORDER BY accounts.id LOOP
    IF (v_c.last_payment_date IS NULL) THEN
      v_days := 9999::numeric;
    ELSE
      v_days := compat.days_between(date_trunc('day', v_today), v_c.last_payment_date);
    END IF;
    IF (v_days > 30::numeric) THEN
      IF (v_c.status = 'CURRENT') THEN
        UPDATE accounts t SET status = 'OVERDUE' WHERE t.id = v_c.id;
        INSERT INTO alerts (id, account_id, reason, event_date)
          VALUES (nextval('seq_alerts')::numeric, v_c.id, 'Past due over 30 days', v_today);
        v_n := (v_n + 1::numeric);
      END IF;
      IF v_month_end THEN
        UPDATE accounts t SET debt_balance = (t.debt_balance + 5000::numeric) WHERE t.id = v_c.id;
        INSERT INTO movements (id, account_id, kind, amount, event_date)
          VALUES (nextval('seq_movements')::numeric, v_c.id, 'LATE_FEE', 5000::numeric, v_today);
      END IF;
    END IF;
  END LOOP;
  p_flagged := v_n;
  RETURN;
END;
$body$;
