CREATE OR REPLACE PROCEDURE mig.pr_calcular_interes(IN p_cuenta_id numeric, OUT p_interes numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_cta mig.cuentas%ROWTYPE;
  v_t mig.tbl_tasas%ROWTYPE;
  v_tasa numeric;
  v_interes numeric;
  v_iva numeric;
BEGIN
  BEGIN
    SELECT * INTO STRICT v_cta FROM cuentas t WHERE t.id = p_cuenta_id;
  EXCEPTION
    WHEN no_data_found THEN v_cta := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cta IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_cta.estado = 'BLOQUEADA') OR (v_cta.saldo_deuda = 0::numeric)) THEN
    p_interes := 0::numeric;
    RETURN;
  END IF;
  BEGIN
    SELECT * INTO STRICT v_t FROM tbl_tasas t WHERE t.tipo = v_cta.tipo AND t.monto_min <= v_cta.saldo_deuda AND t.monto_max > v_cta.saldo_deuda;
  EXCEPTION
    WHEN no_data_found THEN v_t := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_t IS NULL) THEN
    PERFORM compat.raise_app_error((-20010::numeric), (concat('Tramo no configurado para ', v_cta.tipo))::text);
  END IF;
  v_tasa := v_t.tasa_anual;
  IF (v_cta.estado = 'MOROSA') THEN
    v_tasa := round((v_tasa * 1.5::numeric), 4);
  END IF;
  v_interes := round(compat.div((v_cta.saldo_deuda * v_tasa), 12::numeric), 2);
  v_iva := round((v_interes * 0.19::numeric), 2);
  UPDATE cuentas t SET saldo_deuda = ((t.saldo_deuda + v_interes) + v_iva) WHERE t.id = p_cuenta_id;
  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
    VALUES (nextval('seq_movimientos')::numeric, p_cuenta_id, 'INTERES', v_interes, compat.sysdate());
  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
    VALUES (nextval('seq_movimientos')::numeric, p_cuenta_id, 'IVA', v_iva, compat.sysdate());
  p_interes := (v_interes + v_iva);
  RETURN;
END;
$body$;
