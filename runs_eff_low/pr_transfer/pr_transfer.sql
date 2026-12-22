CREATE OR REPLACE PROCEDURE mig.pr_transfer(IN p_origin numeric, IN p_destination numeric, IN p_amount numeric, OUT p_id numeric, OUT p_value_date timestamp)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_o mig.accounts%ROWTYPE;
  v_d mig.accounts%ROWTYPE;
  v_cl mig.customers%ROWTYPE;
  v_cap mig.tbl_fees%ROWTYPE;
  v_r mig.tbl_fees%ROWTYPE;
  v_fee_amt numeric;
  v_now timestamp;
  v_today timestamp;
  v_accumulated numeric;
  v_vd timestamp;
  v_i numeric;
  v_tid numeric;
  v_aid numeric;
BEGIN
  IF ((p_amount IS NULL) OR (p_amount <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20034::numeric), ('Invalid amount')::text);
  END IF;
  IF ((NOT (p_origin IS NULL)) AND (p_origin = p_destination)) THEN
    PERFORM compat.raise_app_error((-20030::numeric), ('Origin and destination are the same')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_o FROM accounts accounts WHERE accounts.id = p_origin;
  EXCEPTION
    WHEN no_data_found THEN v_o := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_o IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_d FROM accounts accounts WHERE accounts.id = p_destination;
  EXCEPTION
    WHEN no_data_found THEN v_d := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_d IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_o.status = 'BLOCKED') OR (v_d.status = 'BLOCKED')) THEN
    PERFORM compat.raise_app_error((-20031::numeric), ('Account blocked')::text);
  END IF;
  BEGIN
    SELECT customers.* INTO STRICT v_cl FROM customers customers WHERE customers.id = v_o.customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cl := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cl IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_cap := NULL;
  FOR v_r IN SELECT tbl_fees.* FROM tbl_fees tbl_fees WHERE tbl_fees.segment = v_cl.segment AND tbl_fees.amount_from <= p_amount ORDER BY tbl_fees.amount_from DESC LOOP
    v_cap := v_r;
    EXIT;
  END LOOP;
  IF (v_cap IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_fee_amt := round((p_amount * v_cap.pct), 0);
  IF (v_fee_amt < v_cap.min_fee) THEN
    v_fee_amt := v_cap.min_fee;
  END IF;
  IF (v_fee_amt > v_cap.max_fee) THEN
    v_fee_amt := v_cap.max_fee;
  END IF;
  IF (v_o.customer_id = v_d.customer_id) THEN
    v_fee_amt := 0::numeric;
  END IF;
  v_now := compat.sysdate();
  v_today := date_trunc('day', v_now);
  v_accumulated := coalesce((SELECT sum(transfers.amount) FROM transfers transfers WHERE transfers.origin = p_origin AND transfers.status = 'OK' AND transfers.created >= v_today), 0::numeric);
  IF ((v_accumulated + p_amount) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Daily limit exceeded')::text);
  END IF;
  IF (v_o.credit_balance < (p_amount + v_fee_amt)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Insufficient balance')::text);
  END IF;
  v_vd := v_today;
  IF (extract(hour from v_now)::numeric >= 14::numeric) THEN
    v_vd := compat.add_days(v_today, 1::numeric);
  END IF;
  FOR v_i IN 0..59 LOOP
    IF ((extract(isodow from v_vd)::numeric >= 6::numeric) OR ((SELECT count(*)::numeric FROM holidays holidays WHERE holidays.event_date = v_vd) > 0::numeric)) THEN
      v_vd := compat.add_days(v_vd, 1::numeric);
    ELSE
      EXIT;
    END IF;
  END LOOP;
  UPDATE accounts t SET credit_balance = ((t.credit_balance - p_amount) - v_fee_amt) WHERE t.id = p_origin;
  UPDATE accounts t SET credit_balance = (t.credit_balance + p_amount) WHERE t.id = p_destination;
  v_tid := nextval('seq_transfer')::numeric;
  v_aid := nextval('seq_audit')::numeric;
  INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
    VALUES (v_aid, 'TRANSFER', v_tid, concat(concat(concat('amount=', compat.to_char(p_amount)), ' fee='), compat.to_char(v_fee_amt)), v_now);
  IF (p_amount >= 1000000::numeric) THEN
    INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
      VALUES (nextval('seq_audit')::numeric, 'AMOUNT_ALERT', v_tid, concat('origin=', compat.to_char(p_origin)), v_now);
  END IF;
  INSERT INTO transfers (id, origin, destination, amount, fee, value_date, created, status)
    VALUES (v_tid, p_origin, p_destination, p_amount, v_fee_amt, v_vd, v_now, 'OK');
  p_id := v_tid;
  p_value_date := v_vd;
  RETURN;
END;
$body$;
