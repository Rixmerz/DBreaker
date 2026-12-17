CREATE OR REPLACE PROCEDURE pr_evaluar_mora(
  p_marcadas OUT NUMBER
) AS
  c_dias_gracia CONSTANT PLS_INTEGER := 30;
  c_cargo_mora  CONSTANT NUMBER := 5000;
  v_hoy     DATE := TRUNC(SYSDATE);
  v_fin_mes BOOLEAN := (LAST_DAY(v_hoy) = v_hoy);
  CURSOR c_ctas IS
    SELECT id, estado, saldo_deuda, fecha_ultimo_pago
      FROM cuentas
     WHERE saldo_deuda > 0
       AND estado <> 'BLOQUEADA'
     ORDER BY id;
BEGIN
  p_marcadas := 0;
  FOR r IN c_ctas LOOP
    IF r.fecha_ultimo_pago IS NULL OR r.fecha_ultimo_pago < v_hoy - c_dias_gracia THEN
      IF r.estado = 'AL_DIA' THEN
        UPDATE cuentas SET estado = 'MOROSA' WHERE id = r.id;
        INSERT INTO alertas (id, cuenta_id, motivo, fecha)
        VALUES (seq_alertas.NEXTVAL, r.id, 'Mora sobre ' || c_dias_gracia || ' dias', SYSDATE);
        p_marcadas := p_marcadas + 1;
      END IF;
      IF v_fin_mes THEN
        UPDATE cuentas SET saldo_deuda = saldo_deuda + c_cargo_mora WHERE id = r.id;
        INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
        VALUES (seq_movimientos.NEXTVAL, r.id, 'CARGO_MORA', c_cargo_mora, SYSDATE);
      END IF;
    END IF;
  END LOOP;
END;
