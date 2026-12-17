CREATE OR REPLACE PROCEDURE mig.pr_evaluar_mora(OUT p_marcadas numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_hoy timestamp;
  v_fin_mes boolean;
  v_n numeric;
  v_c mig.cuentas%ROWTYPE;
  v_dias numeric;
BEGIN
  v_hoy := compat.sysdate();
  v_fin_mes := (date_trunc('day', v_hoy) = date_trunc('day', compat.last_day(v_hoy)));
  v_n := 0::numeric;
  FOR v_c IN SELECT * FROM cuentas t WHERE t.saldo_deuda > 0::numeric AND t.estado <> 'BLOQUEADA' ORDER BY t.id LOOP
    IF (v_c.fecha_ultimo_pago IS NULL) THEN
      v_dias := 9999::numeric;
    ELSE
      v_dias := compat.days_between(date_trunc('day', v_hoy), v_c.fecha_ultimo_pago);
    END IF;
    IF (v_dias > 30::numeric) THEN
      IF (v_c.estado = 'AL_DIA') THEN
        UPDATE cuentas t SET estado = 'MOROSA' WHERE t.id = v_c.id;
        INSERT INTO alertas (id, cuenta_id, motivo, fecha)
          VALUES (nextval('seq_alertas')::numeric, v_c.id, 'Mora sobre 30 dias', v_hoy);
        v_n := (v_n + 1::numeric);
      END IF;
      IF v_fin_mes THEN
        UPDATE cuentas t SET saldo_deuda = (t.saldo_deuda + 5000::numeric) WHERE t.id = v_c.id;
        INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
          VALUES (nextval('seq_movimientos')::numeric, v_c.id, 'CARGO_MORA', 5000::numeric, v_hoy);
      END IF;
    END IF;
  END LOOP;
  p_marcadas := v_n;
  RETURN;
END;
$body$;
