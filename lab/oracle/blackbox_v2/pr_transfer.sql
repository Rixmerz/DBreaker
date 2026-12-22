CREATE OR REPLACE PROCEDURE pr_transfer(
  p_origin      IN  NUMBER,
  p_destination     IN  NUMBER,
  p_amount       IN  NUMBER,
  p_id          OUT NUMBER,
  p_value_date OUT DATE
) AS
  c_daily_limit CONSTANT NUMBER := 2000000;
  c_cutoff_hour    CONSTANT PLS_INTEGER := 14;
  v_org   accounts%ROWTYPE;
  v_dst   accounts%ROWTYPE;
  v_seg   customers.segment%TYPE;
  v_pct   tbl_fees.pct%TYPE;
  v_min   tbl_fees.min_fee%TYPE;
  v_max   tbl_fees.max_fee%TYPE;
  v_fee_amt   NUMBER;
  v_today   NUMBER;
  v_vd    DATE;
  v_n     PLS_INTEGER;
BEGIN
  IF p_amount IS NULL OR p_amount <= 0 THEN
    RAISE_APPLICATION_ERROR(-20034, 'Invalid amount');
  END IF;
  IF p_origin = p_destination THEN
    RAISE_APPLICATION_ERROR(-20030, 'Origin and destination are the same');
  END IF;

  SELECT * INTO v_org FROM accounts WHERE id = p_origin;
  SELECT * INTO v_dst FROM accounts WHERE id = p_destination;
  IF v_org.status = 'BLOCKED' OR v_dst.status = 'BLOCKED' THEN
    RAISE_APPLICATION_ERROR(-20031, 'Account blocked');
  END IF;

  SELECT segment INTO v_seg FROM customers WHERE id = v_org.customer_id;
  SELECT pct, min_fee, max_fee INTO v_pct, v_min, v_max
    FROM tbl_fees
   WHERE segment = v_seg
     AND amount_from = (SELECT MAX(amount_from) FROM tbl_fees
                         WHERE segment = v_seg AND amount_from <= p_amount);

  v_fee_amt := LEAST(GREATEST(ROUND(p_amount * v_pct), v_min), v_max);
  IF v_org.customer_id = v_dst.customer_id THEN
    v_fee_amt := 0;
  END IF;

  SELECT NVL(SUM(amount), 0) INTO v_today
    FROM transfers
   WHERE origin = p_origin AND status = 'OK' AND created >= TRUNC(SYSDATE);
  IF v_today + p_amount > c_daily_limit THEN
    RAISE_APPLICATION_ERROR(-20032, 'Daily limit exceeded');
  END IF;
  IF v_org.credit_balance < p_amount + v_fee_amt THEN
    RAISE_APPLICATION_ERROR(-20033, 'Insufficient balance');
  END IF;

  v_vd := TRUNC(SYSDATE);
  IF TO_NUMBER(TO_CHAR(SYSDATE, 'HH24')) >= c_cutoff_hour THEN
    v_vd := v_vd + 1;
  END IF;
  LOOP
    SELECT COUNT(*) INTO v_n FROM holidays WHERE event_date = v_vd;
    EXIT WHEN v_n = 0 AND TO_CHAR(v_vd, 'DY', 'NLS_DATE_LANGUAGE=ENGLISH') NOT IN ('SAT', 'SUN');
    v_vd := v_vd + 1;
  END LOOP;

  UPDATE accounts SET credit_balance = credit_balance - p_amount - v_fee_amt WHERE id = p_origin;
  UPDATE accounts SET credit_balance = credit_balance + p_amount WHERE id = p_destination;

  INSERT INTO transfers (id, origin, destination, amount, fee, value_date, created, status)
  VALUES (seq_transfer.NEXTVAL, p_origin, p_destination, p_amount, v_fee_amt, v_vd, SYSDATE, 'OK')
  RETURNING id INTO p_id;

  p_value_date := v_vd;
END;
