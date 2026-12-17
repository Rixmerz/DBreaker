CREATE OR REPLACE PROCEDURE mig.pr_evaluar_mora(OUT p_marcadas numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_hoy timestamp;
  v_fin_mes boolean;
  v_marcadas numeric;
  v_r mig.cuentas%ROWTYPE;
BEGIN
  v_hoy := date_trunc('day', compat.sysdate());
  v_fin_mes := (compat.last_day(v_hoy) = v_hoy);
  v_marcadas := 0::numeric;
  FOR v_r IN SELECT * FROM cuentas t WHERE t.saldo_deuda > 0::numeric AND t.estado <> 'BLOQUEADA' ORDER BY t.id LOOP
    IF ((v_r.fecha_ultimo_pago IS NULL) OR (v_r.fecha_ultimo_pago < compat.add_days(v_hoy, (-30::numeric)))) THEN
      IF (v_r.estado = 'AL_DIA') THEN
        UPDATE cuentas t SET estado = 'MOROSA' WHERE t.id = v_r.id;
        INSERT INTO alertas (id, cuenta_id, motivo, fecha)
          VALUES (nextval('seq_alertas')::numeric, v_r.id, 'Mora sobre 30 dias', compat.sysdate());
        v_marcadas := (v_marcadas + 1::numeric);
      END IF;
      IF v_fin_mes THEN
        UPDATE cuentas t SET saldo_deuda = (t.saldo_deuda + 5000::numeric) WHERE t.id = v_r.id;
        INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
          VALUES (nextval('seq_movimientos')::numeric, v_r.id, 'CARGO_MORA', 5000::numeric, compat.sysdate());
      END IF;
    END IF;
  END LOOP;
  p_marcadas := v_marcadas;
  RETURN;
END;
$body$;
