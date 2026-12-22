CREATE OR REPLACE PROCEDURE mig.pr_evaluate_delinquency(OUT p_flagged numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_today timestamp;
  v_month_end boolean;
  v_flagged numeric;
  v_r mig.accounts%ROWTYPE;
BEGIN
  v_today := date_trunc('day', compat.sysdate());
  v_month_end := (compat.last_day(v_today) = v_today);
  v_flagged := 0::numeric;
  FOR v_r IN SELECT accounts.* FROM accounts accounts WHERE accounts.debt_balance > 0::numeric AND accounts.status <> 'BLOCKED' ORDER BY accounts.id LOOP
    IF ((v_r.last_payment_date IS NULL) OR (v_r.last_payment_date < compat.add_days(v_today, (-30::numeric)))) THEN
      IF (v_r.status = 'CURRENT') THEN
        UPDATE accounts t SET status = 'OVERDUE' WHERE t.id = v_r.id;
        INSERT INTO alerts (id, account_id, reason, event_date)
          VALUES (nextval('seq_alerts')::numeric, v_r.id, 'Past due over 30 days', compat.sysdate());
        v_flagged := (v_flagged + 1::numeric);
      END IF;
      IF v_month_end THEN
        UPDATE accounts t SET debt_balance = (t.debt_balance + 5000::numeric) WHERE t.id = v_r.id;
        INSERT INTO movements (id, account_id, kind, amount, event_date)
          VALUES (nextval('seq_movements')::numeric, v_r.id, 'LATE_FEE', 5000::numeric, compat.sysdate());
      END IF;
    END IF;
  END LOOP;
  p_flagged := v_flagged;
  RETURN;
END;
$body$;
