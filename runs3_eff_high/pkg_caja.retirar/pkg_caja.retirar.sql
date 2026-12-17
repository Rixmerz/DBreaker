CREATE OR REPLACE PROCEDURE mig.pkg_caja__retirar(IN p_cuenta_id numeric, IN p_monto numeric, OUT p_saldo numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_total numeric;
  v_c mig.cuentas%ROWTYPE;
  v_n numeric;
  v_cargo numeric;
BEGIN
  IF (p_monto IS NULL) THEN
    PERFORM compat.raise_app_error((-20050::numeric), ('Monto invalido')::text);
  END IF;
  IF (p_monto <= 0::numeric) THEN
    PERFORM compat.raise_app_error((-20050::numeric), ('Monto invalido')::text);
  END IF;
  v_total := coalesce((compat.pkg_get('pkg_caja.total'))::numeric, 0::numeric);
  IF ((v_total + p_monto) > 500000::numeric) THEN
    PERFORM compat.raise_app_error((-20051::numeric), ('Tope de sesion excedido')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_c FROM cuentas t WHERE t.id = p_cuenta_id;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_n := (coalesce((compat.pkg_get('pkg_caja.contador'))::numeric, 0::numeric) + 1::numeric);
  PERFORM compat.pkg_set('pkg_caja.contador', (v_n)::text);
  v_cargo := 0::numeric;
  IF ((v_n - (trunc(compat.div(v_n, 3::numeric), 0) * 3::numeric)) = 0::numeric) THEN
    v_cargo := 300::numeric;
  END IF;
  IF (v_c.saldo_favor < (p_monto + v_cargo)) THEN
    PERFORM compat.raise_app_error((-20052::numeric), ('Saldo insuficiente')::text);
  END IF;
  UPDATE cuentas t SET saldo_favor = ((t.saldo_favor - p_monto) - v_cargo) WHERE t.id = p_cuenta_id;
  INSERT INTO retiros (id, cuenta_id, monto, cargo, fecha)
    VALUES (nextval('seq_retiros')::numeric, p_cuenta_id, p_monto, v_cargo, compat.sysdate());
  PERFORM compat.pkg_set('pkg_caja.total', ((v_total + p_monto))::text);
  p_saldo := ((v_c.saldo_favor - p_monto) - v_cargo);
  RETURN;
END;
$body$;
