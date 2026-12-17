CREATE OR REPLACE PROCEDURE mig.pr_aplicar_pago(IN p_cuenta_id numeric, IN p_monto numeric, OUT p_saldo_final numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_cta mig.cuentas%ROWTYPE;
  v_deuda numeric;
  v_favor numeric;
  v_estado text;
BEGIN
  IF ((p_monto IS NULL) OR (p_monto <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Monto invalido')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_cta FROM cuentas t WHERE t.id = p_cuenta_id;
  EXCEPTION
    WHEN no_data_found THEN v_cta := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cta IS NULL) THEN
    PERFORM compat.raise_app_error((-20001::numeric), (concat(concat('Cuenta ', compat.to_char(p_cuenta_id)), ' no existe'))::text);
  END IF;
  IF (v_cta.estado = 'BLOQUEADA') THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Cuenta bloqueada')::text);
  END IF;
  v_deuda := v_cta.saldo_deuda;
  v_favor := v_cta.saldo_favor;
  v_estado := v_cta.estado;
  IF (p_monto > v_deuda) THEN
    v_favor := (v_favor + (p_monto - v_deuda));
    v_deuda := 0::numeric;
  ELSE
    v_deuda := round((v_deuda - p_monto), 2);
  END IF;
  IF ((v_deuda = 0::numeric) AND (v_estado = 'MOROSA')) THEN
    v_estado := 'AL_DIA';
  END IF;
  UPDATE cuentas t SET saldo_deuda = v_deuda, saldo_favor = v_favor, estado = v_estado, fecha_ultimo_pago = date_trunc('day', compat.sysdate()) WHERE t.id = p_cuenta_id;
  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
    VALUES (nextval('seq_movimientos')::numeric, p_cuenta_id, 'PAGO', p_monto, compat.sysdate());
  p_saldo_final := v_deuda;
  RETURN;
END;
$body$;
