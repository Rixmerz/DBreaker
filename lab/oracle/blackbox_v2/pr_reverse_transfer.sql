CREATE OR REPLACE PROCEDURE pr_reverse_transfer(
  p_id     IN NUMBER,
  p_reason IN VARCHAR2
) AS
  c_window_days CONSTANT PLS_INTEGER := 7;
  v_t transfers%ROWTYPE;

  PROCEDURE log_attempt(p_outcome VARCHAR2, p_detail VARCHAR2) IS
    PRAGMA AUTONOMOUS_TRANSACTION;
  BEGIN
    INSERT INTO attempt_log (id, ref_id, outcome, detail, event_date)
    VALUES (seq_attempts.NEXTVAL, p_id, p_outcome, SUBSTR(p_detail, 1, 200), SYSDATE);
    COMMIT;
  END;
BEGIN
  BEGIN
    SELECT * INTO v_t FROM transfers WHERE id = p_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      log_attempt('NOT_FOUND', 'id=' || p_id);
      RAISE_APPLICATION_ERROR(-20040, 'Transfer does not exist');
  END;

  IF v_t.status <> 'OK' THEN
    log_attempt('REJECTED', 'status=' || v_t.status);
    RAISE_APPLICATION_ERROR(-20041, 'Transfer not reversible');
  END IF;
  IF TRUNC(SYSDATE) - TRUNC(v_t.created) > c_window_days THEN
    log_attempt('REJECTED', 'window expired');
    RAISE_APPLICATION_ERROR(-20042, 'Reversal window expired');
  END IF;
  IF p_reason IS NULL OR LENGTH(p_reason) < 5 THEN
    log_attempt('REJECTED', 'invalid reason');
    RAISE_APPLICATION_ERROR(-20043, 'Invalid reason');
  END IF;

  UPDATE accounts SET credit_balance = credit_balance + v_t.amount + v_t.fee WHERE id = v_t.origin;
  UPDATE accounts SET credit_balance = credit_balance - v_t.amount WHERE id = v_t.destination;
  UPDATE transfers SET status = 'REVERSED' WHERE id = p_id;
  log_attempt('OK', p_reason);
END;
