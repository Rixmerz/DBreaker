CREATE OR REPLACE PROCEDURE mig.pr_transfer(IN p_origin numeric, IN p_destination numeric, IN p_amount numeric, OUT p_id numeric, OUT p_value_date timestamp)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_co mig.accounts%ROWTYPE;
  v_cd mig.accounts%ROWTYPE;
  v_cl mig.customers%ROWTYPE;
  v_tier mig.tbl_fees%ROWTYPE;
  v_r mig.tbl_fees%ROWTYPE;
  v_fee_amt numeric;
  v_today timestamp;
  v_accumulated numeric;
  v_vd timestamp;
  v_i numeric;
  v_tid numeric;
  v_m2 numeric;
BEGIN
  IF ((p_amount IS NULL) OR (p_amount <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20034::numeric), ('Invalid amount')::text);
  END IF;
  IF (p_origin = p_destination) THEN
    PERFORM compat.raise_app_error((-20030::numeric), ('Origin and destination are the same')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_co FROM accounts accounts WHERE accounts.id = p_origin;
  EXCEPTION
    WHEN no_data_found THEN v_co := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_co IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_cd FROM accounts accounts WHERE accounts.id = p_destination;
  EXCEPTION
    WHEN no_data_found THEN v_cd := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cd IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_co.status = 'BLOCKED') OR (v_cd.status = 'BLOCKED')) THEN
    PERFORM compat.raise_app_error((-20031::numeric), ('Account blocked')::text);
  END IF;
  BEGIN
    SELECT customers.* INTO STRICT v_cl FROM customers customers WHERE customers.id = v_co.customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cl := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cl IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_tier := NULL;
  FOR v_r IN SELECT tbl_fees.* FROM tbl_fees tbl_fees WHERE tbl_fees.segment = v_cl.segment AND tbl_fees.amount_from <= p_amount ORDER BY tbl_fees.amount_from DESC LOOP
    v_tier := v_r;
    EXIT;
  END LOOP;
  IF (v_tier IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_fee_amt := round((p_amount * v_tier.pct), 0);
  IF (v_fee_amt < v_tier.min_fee) THEN
    v_fee_amt := v_tier.min_fee;
  END IF;
  IF (v_fee_amt > v_tier.max_fee) THEN
    v_fee_amt := v_tier.max_fee;
  END IF;
  IF (v_co.customer_id = v_cd.customer_id) THEN
    v_fee_amt := 0::numeric;
  END IF;
  v_today := date_trunc('day', compat.sysdate());
  v_accumulated := coalesce((SELECT sum(transfers.amount) FROM transfers transfers WHERE transfers.origin = p_origin AND transfers.status = 'OK' AND transfers.created >= v_today), 0::numeric);
  IF ((v_accumulated + p_amount) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Daily limit exceeded')::text);
  END IF;
  IF (v_co.credit_balance < (p_amount + v_fee_amt)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Insufficient balance')::text);
  END IF;
  v_vd := v_today;
  IF (extract(hour from compat.sysdate())::numeric >= 14::numeric) THEN
    v_vd := compat.add_days(v_today, 1::numeric);
  END IF;
  FOR v_i IN 0..999 LOOP
    IF ((extract(isodow from v_vd)::numeric >= 6::numeric) OR ((SELECT count(*)::numeric FROM holidays holidays WHERE holidays.event_date = v_vd) > 0::numeric)) THEN
      v_vd := compat.add_days(v_vd, 1::numeric);
    ELSE
      EXIT;
    END IF;
  END LOOP;
  UPDATE accounts t SET credit_balance = ((t.credit_balance - p_amount) - v_fee_amt) WHERE t.id = p_origin;
  UPDATE accounts t SET credit_balance = (t.credit_balance + p_amount) WHERE t.id = p_destination;
  v_tid := nextval('seq_transfer')::numeric;
  v_m2 := round(p_amount, 2);
  INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
    VALUES (nextval('seq_audit')::numeric, 'TRANSFER', v_tid, concat(concat(concat('amount=', compat.to_char(v_m2)), ' fee='), compat.to_char(round(v_fee_amt, 2))), compat.sysdate());
  IF (v_m2 >= 1000000::numeric) THEN
    INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
      VALUES (nextval('seq_audit')::numeric, 'AMOUNT_ALERT', v_tid, concat('origin=', compat.to_char(p_origin)), compat.sysdate());
  END IF;
  INSERT INTO transfers (id, origin, destination, amount, fee, value_date, created, status)
    VALUES (v_tid, p_origin, p_destination, p_amount, v_fee_amt, v_vd, compat.sysdate(), 'OK');
  p_id := v_tid;
  p_value_date := v_vd;
  RETURN;
END;
$body$;
