CREATE OR REPLACE PROCEDURE mig.pr_aplicar_pago(IN p_cuenta_id numeric, IN p_monto numeric, OUT p_saldo_final numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_c mig.cuentas%ROWTYPE;
  v_deuda numeric;
  v_favor numeric;
  v_estado text;
BEGIN
  IF ((p_monto IS NULL) OR (p_monto <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Monto invalido')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_c FROM cuentas t WHERE t.id = p_cuenta_id;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-20001::numeric), (concat(concat('Cuenta ', coalesce(compat.to_char(p_cuenta_id), '')), ' no existe'))::text);
  END IF;
  IF (v_c.estado = 'BLOQUEADA') THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Cuenta bloqueada')::text);
  END IF;
  v_deuda := round((v_c.saldo_deuda - p_monto), 2);
  v_favor := v_c.saldo_favor;
  v_estado := v_c.estado;
  IF (v_deuda <= 0::numeric) THEN
    v_favor := round((v_favor - v_deuda), 2);
    v_deuda := 0::numeric;
    IF (v_estado = 'MOROSA') THEN
      v_estado := 'AL_DIA';
    END IF;
  END IF;
  UPDATE cuentas t SET saldo_deuda = v_deuda, saldo_favor = v_favor, estado = v_estado, fecha_ultimo_pago = date_trunc('day', compat.sysdate()) WHERE t.id = p_cuenta_id;
  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
    VALUES (nextval('seq_movimientos')::numeric, p_cuenta_id, 'PAGO', p_monto, compat.sysdate());
  p_saldo_final := v_deuda;
  RETURN;
END;
$body$;
