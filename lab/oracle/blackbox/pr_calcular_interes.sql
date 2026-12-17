CREATE OR REPLACE PROCEDURE pr_calcular_interes(
  p_cuenta_id IN  NUMBER,
  p_interes   OUT NUMBER
) AS
  c_iva      CONSTANT NUMBER := 0.19;
  v_cta      cuentas%ROWTYPE;
  v_tasa     tbl_tasas.tasa_anual%TYPE;
  v_interes  NUMBER;
  v_iva      NUMBER;
BEGIN
  SELECT * INTO v_cta FROM cuentas WHERE id = p_cuenta_id;

  IF v_cta.estado = 'BLOQUEADA' OR v_cta.saldo_deuda = 0 THEN
    p_interes := 0;
    RETURN;
  END IF;

  BEGIN
    SELECT tasa_anual INTO v_tasa
      FROM tbl_tasas
     WHERE tipo = v_cta.tipo
       AND v_cta.saldo_deuda >= monto_min
       AND v_cta.saldo_deuda <  monto_max;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20010, 'Tramo no configurado para ' || v_cta.tipo);
  END;

  IF v_cta.estado = 'MOROSA' THEN
    v_tasa := v_tasa * 1.5;
  END IF;

  v_interes := ROUND(v_cta.saldo_deuda * v_tasa / 12, 2);
  v_iva     := ROUND(v_interes * c_iva, 2);

  UPDATE cuentas
     SET saldo_deuda = saldo_deuda + v_interes + v_iva
   WHERE id = p_cuenta_id;

  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
  VALUES (seq_movimientos.NEXTVAL, p_cuenta_id, 'INTERES', v_interes, SYSDATE);
  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
  VALUES (seq_movimientos.NEXTVAL, p_cuenta_id, 'IVA', v_iva, SYSDATE);

  p_interes := v_interes + v_iva;
END;
