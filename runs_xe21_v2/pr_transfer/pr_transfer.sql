CREATE OR REPLACE PROCEDURE mig.pr_transfer(IN p_origin numeric, IN p_destination numeric, IN p_amount numeric, OUT p_id numeric, OUT p_value_date timestamp)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_org mig.accounts%ROWTYPE;
  v_dst mig.accounts%ROWTYPE;
  v_cust mig.customers%ROWTYPE;
  v_tier mig.tbl_fees%ROWTYPE;
  v_t mig.tbl_fees%ROWTYPE;
  v_fee_amt numeric;
  v_today numeric;
  v_vd timestamp;
  v_i numeric;
  v_tid numeric;
BEGIN
  IF ((p_amount IS NULL) OR (p_amount <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20034::numeric), ('Invalid amount')::text);
  END IF;
  IF (p_origin = p_destination) THEN
    PERFORM compat.raise_app_error((-20030::numeric), ('Origin and destination are the same')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_org FROM accounts accounts WHERE accounts.id = p_origin;
  EXCEPTION
    WHEN no_data_found THEN v_org := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_org IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  BEGIN
    SELECT accounts.* INTO STRICT v_dst FROM accounts accounts WHERE accounts.id = p_destination;
  EXCEPTION
    WHEN no_data_found THEN v_dst := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_dst IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_org.status = 'BLOCKED') OR (v_dst.status = 'BLOCKED')) THEN
    PERFORM compat.raise_app_error((-20031::numeric), ('Account blocked')::text);
  END IF;
  BEGIN
    SELECT customers.* INTO STRICT v_cust FROM customers customers WHERE customers.id = v_org.customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_cust := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cust IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_tier := NULL;
  FOR v_t IN SELECT tbl_fees.* FROM tbl_fees tbl_fees WHERE tbl_fees.segment = v_cust.segment AND tbl_fees.amount_from <= p_amount ORDER BY tbl_fees.amount_from DESC LOOP
    v_tier := v_t;
    EXIT;
  END LOOP;
  IF (v_tier IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_fee_amt := compat.least(compat.greatest(round((p_amount * v_tier.pct), 0), v_tier.min_fee), v_tier.max_fee);
  IF (v_org.customer_id = v_dst.customer_id) THEN
    v_fee_amt := 0::numeric;
  END IF;
  v_today := coalesce((SELECT sum(transfers.amount) FROM transfers transfers WHERE transfers.origin = p_origin AND transfers.status = 'OK' AND transfers.created >= date_trunc('day', compat.sysdate())), 0::numeric);
  IF ((v_today + p_amount) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Daily limit exceeded')::text);
  END IF;
  IF (v_org.credit_balance < (p_amount + v_fee_amt)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Insufficient balance')::text);
  END IF;
  v_vd := date_trunc('day', compat.sysdate());
  IF (extract(hour from compat.sysdate())::numeric >= 14::numeric) THEN
    v_vd := compat.add_days(v_vd, 1::numeric);
  END IF;
  FOR v_i IN 0..399 LOOP
    IF (((SELECT count(*)::numeric FROM holidays holidays WHERE holidays.event_date = v_vd) = 0::numeric) AND (extract(isodow from v_vd)::numeric < 6::numeric)) THEN
      EXIT;
    END IF;
    v_vd := compat.add_days(v_vd, 1::numeric);
  END LOOP;
  UPDATE accounts t SET credit_balance = ((t.credit_balance - p_amount) - v_fee_amt) WHERE t.id = p_origin;
  UPDATE accounts t SET credit_balance = (t.credit_balance + p_amount) WHERE t.id = p_destination;
  v_tid := nextval('seq_transfer')::numeric;
  INSERT INTO transfers (id, origin, destination, amount, fee, value_date, created, status)
    VALUES (v_tid, p_origin, p_destination, p_amount, v_fee_amt, v_vd, compat.sysdate(), 'OK');
  INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
    VALUES (nextval('seq_audit')::numeric, 'TRANSFER', v_tid, concat(concat(concat('amount=', compat.to_char(round(p_amount, 2))), ' fee='), compat.to_char(round(v_fee_amt, 2))), compat.sysdate());
  IF (round(p_amount, 2) >= 1000000::numeric) THEN
    INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
      VALUES (nextval('seq_audit')::numeric, 'AMOUNT_ALERT', v_tid, concat('origin=', compat.to_char(p_origin)), compat.sysdate());
  END IF;
  p_id := v_tid;
  p_value_date := v_vd;
  RETURN;
END;
$body$;
