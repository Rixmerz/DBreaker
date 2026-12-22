CREATE OR REPLACE PROCEDURE mig.pr_reverse_transfer(IN p_id numeric, IN p_reason text)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_t mig.transfers%ROWTYPE;
BEGIN
  BEGIN
    SELECT transfers.* INTO STRICT v_t FROM transfers transfers WHERE transfers.id = p_id;
  EXCEPTION
    WHEN no_data_found THEN v_t := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_t IS NULL) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.attempt_log (id, ref_id, outcome, detail, event_date) VALUES (%L, %L, %L, %L, %L)', nextval('seq_attempts')::numeric, p_id, 'NOT_FOUND', concat('id=', coalesce(compat.to_char(p_id), '')), compat.sysdate()));
    PERFORM compat.raise_app_error((-20040::numeric), ('Transfer does not exist')::text);
  END IF;
  IF (v_t.status <> 'OK') THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.attempt_log (id, ref_id, outcome, detail, event_date) VALUES (%L, %L, %L, %L, %L)', nextval('seq_attempts')::numeric, p_id, 'REJECTED', concat('status=', v_t.status), compat.sysdate()));
    PERFORM compat.raise_app_error((-20041::numeric), ('Transfer not reversible')::text);
  END IF;
  IF (compat.days_between(date_trunc('day', compat.sysdate()), date_trunc('day', v_t.created)) > 7::numeric) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.attempt_log (id, ref_id, outcome, detail, event_date) VALUES (%L, %L, %L, %L, %L)', nextval('seq_attempts')::numeric, p_id, 'REJECTED', 'window expired', compat.sysdate()));
    PERFORM compat.raise_app_error((-20042::numeric), ('Reversal window expired')::text);
  END IF;
  IF ((p_reason IS NULL) OR (length(nullif(p_reason, ''))::numeric < 5::numeric)) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.attempt_log (id, ref_id, outcome, detail, event_date) VALUES (%L, %L, %L, %L, %L)', nextval('seq_attempts')::numeric, p_id, 'REJECTED', 'invalid reason', compat.sysdate()));
    PERFORM compat.raise_app_error((-20043::numeric), ('Invalid reason')::text);
  END IF;
  UPDATE accounts t SET credit_balance = ((t.credit_balance + v_t.amount) + v_t.fee) WHERE t.id = v_t.origin;
  UPDATE accounts t SET credit_balance = (t.credit_balance - v_t.amount) WHERE t.id = v_t.destination;
  UPDATE transfers t SET status = 'REVERSED' WHERE t.id = p_id;
  PERFORM compat.autonomous(format('INSERT INTO mig.attempt_log (id, ref_id, outcome, detail, event_date) VALUES (%L, %L, %L, %L, %L)', nextval('seq_attempts')::numeric, p_id, 'OK', compat.substr(p_reason, 1::numeric, 200::numeric), compat.sysdate()));
  RETURN;
END;
$body$;
