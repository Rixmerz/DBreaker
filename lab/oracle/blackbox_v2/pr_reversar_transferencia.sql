CREATE OR REPLACE PROCEDURE pr_reversar_transferencia(
  p_id     IN NUMBER,
  p_motivo IN VARCHAR2
) AS
  c_plazo_dias CONSTANT PLS_INTEGER := 7;
  v_t transferencias%ROWTYPE;

  PROCEDURE log_intento(p_resultado VARCHAR2, p_detalle VARCHAR2) IS
    PRAGMA AUTONOMOUS_TRANSACTION;
  BEGIN
    INSERT INTO bitacora_intentos (id, ref_id, resultado, detalle, fecha)
    VALUES (seq_bitacora.NEXTVAL, p_id, p_resultado, SUBSTR(p_detalle, 1, 200), SYSDATE);
    COMMIT;
  END;
BEGIN
  BEGIN
    SELECT * INTO v_t FROM transferencias WHERE id = p_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      log_intento('NO_EXISTE', 'id=' || p_id);
      RAISE_APPLICATION_ERROR(-20040, 'Transferencia no existe');
  END;

  IF v_t.estado <> 'OK' THEN
    log_intento('RECHAZADO', 'estado=' || v_t.estado);
    RAISE_APPLICATION_ERROR(-20041, 'Transferencia no reversable');
  END IF;
  IF TRUNC(SYSDATE) - TRUNC(v_t.creada) > c_plazo_dias THEN
    log_intento('RECHAZADO', 'plazo vencido');
    RAISE_APPLICATION_ERROR(-20042, 'Plazo de reverso vencido');
  END IF;
  IF p_motivo IS NULL OR LENGTH(p_motivo) < 5 THEN
    log_intento('RECHAZADO', 'motivo invalido');
    RAISE_APPLICATION_ERROR(-20043, 'Motivo invalido');
  END IF;

  UPDATE cuentas SET saldo_favor = saldo_favor + v_t.monto + v_t.comision WHERE id = v_t.origen;
  UPDATE cuentas SET saldo_favor = saldo_favor - v_t.monto WHERE id = v_t.destino;
  UPDATE transferencias SET estado = 'REVERSADA' WHERE id = p_id;
  log_intento('OK', p_motivo);
END;
