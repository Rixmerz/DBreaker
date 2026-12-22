CREATE OR REPLACE PROCEDURE pr_audit_transfer(
  p_id IN NUMBER, p_origin IN NUMBER, p_amount IN NUMBER, p_fee IN NUMBER
) AS
BEGIN
  INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
  VALUES (seq_audit.NEXTVAL, 'TRANSFER', p_id,
          'amount=' || p_amount || ' fee=' || p_fee, SYSDATE);
  IF p_amount >= 1000000 THEN
    INSERT INTO audit_log (id, entity, entity_id, detail, event_date)
    VALUES (seq_audit.NEXTVAL, 'AMOUNT_ALERT', p_id, 'origin=' || p_origin, SYSDATE);
  END IF;
END;
