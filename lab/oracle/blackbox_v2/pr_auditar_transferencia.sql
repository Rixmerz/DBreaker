CREATE OR REPLACE PROCEDURE pr_auditar_transferencia(
  p_id IN NUMBER, p_origen IN NUMBER, p_monto IN NUMBER, p_comision IN NUMBER
) AS
BEGIN
  INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
  VALUES (seq_auditoria.NEXTVAL, 'TRANSFER', p_id,
          'monto=' || p_monto || ' com=' || p_comision, SYSDATE);
  IF p_monto >= 1000000 THEN
    INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
    VALUES (seq_auditoria.NEXTVAL, 'ALERTA_MONTO', p_id, 'origen=' || p_origen, SYSDATE);
  END IF;
END;
