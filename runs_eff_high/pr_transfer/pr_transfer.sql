CREATE OR REPLACE PROCEDURE mig.pr_transfer(IN p_origin numeric, IN p_destination numeric, IN p_amount numeric, OUT p_id numeric, OUT p_value_date timestamp)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_co mig.accounts%ROWTYPE;
  v_cd mig.accounts%ROWTYPE;
  v_cust mig.customers%ROWTYPE;
  v_tier mig.tbl_fees%ROWTYPE;
  v_t mig.tbl_fees%ROWTYPE;
  v_fee_amt numeric;
  v_today numeric;
  v_now_ts timestamp;
  v_vd timestamp;
  v_i numeric;
  v_v_id numeric;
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
    SELECT customers.* INTO STRICT v_cust FROM customers customers WHERE customers.id = v_co.customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cust := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  v_tier := NULL;
  FOR v_t IN SELECT tbl_fees.* FROM tbl_fees tbl_fees WHERE tbl_fees.segment = v_cust.segment AND tbl_fees.amount_from <= p_amount ORDER BY tbl_fees.amount_from DESC LOOP
    v_tier := v_t;
    EXIT;
  END LOOP;
  IF (v_tier IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF (v_co.customer_id = v_cd.customer_id) THEN
    v_fee_amt := 0::numeric;
  ELSE
    v_fee_amt := compat.least(compat.greatest(round((p_amount * v_tier.pct), 0), v_tier.min_fee), v_tier.max_fee);
  END IF;
  v_today := (SELECT sum(transfers.amount) FROM transfers transfers WHERE transfers.origin = p_origin AND transfers.status = 'OK' AND transfers.created >= date_trunc('day', compat.sysdate()));
  IF ((coalesce(v_today, 0::numeric) + p_amount) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Daily limit exceeded')::text);
  END IF;
  IF (v_co.credit_balance < (p_amount + v_fee_amt)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Insufficient balance')::text);
  END IF;
  v_now_ts := compat.sysdate();
  v_vd := date_trunc('day', v_now_ts);
  IF (extract(hour from v_now_ts)::numeric >= 14::numeric) THEN
    v_vd := compat.add_days(v_vd, 1::numeric);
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
  v_v_id := nextval('seq_transfer')::numeric;
  INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
    VALUES (nextval('seq_audit')::numeric, 'TRANSFER', v_v_id, concat(concat(concat('amount=', compat.to_char(p_amount)), ' fee='), compat.to_char(v_fee_amt)), v_now_ts);
  IF (p_amount >= 1000000::numeric) THEN
    INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
      VALUES (nextval('seq_audit')::numeric, 'AMOUNT_ALERT', v_v_id, concat('origin=', compat.to_char(p_origin)), v_now_ts);
  END IF;
  INSERT INTO transfers (id, origin, destination, amount, fee, value_date, created, status)
    VALUES (v_v_id, p_origin, p_destination, p_amount, v_fee_amt, v_vd, v_now_ts, 'OK');
  p_id := v_v_id;
  p_value_date := v_vd;
  RETURN;
END;
$body$;
