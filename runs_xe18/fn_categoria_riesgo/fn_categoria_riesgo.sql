CREATE OR REPLACE FUNCTION mig.fn_categoria_riesgo(IN p_cliente_id numeric)
RETURNS text
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_cli mig.clientes%ROWTYPE;
  v_total numeric;
  v_morosas numeric;
  v_n numeric;
  v_r mig.cuentas%ROWTYPE;
  v_limite numeric;
BEGIN
  BEGIN
    SELECT * INTO STRICT v_cli FROM clientes t WHERE t.id = p_cliente_id;
  EXCEPTION
    WHEN no_data_found THEN v_cli := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cli IS NULL) THEN
    RETURN 'X';
  END IF;
  v_total := 0::numeric;
  v_morosas := 0::numeric;
  v_n := 0::numeric;
  FOR v_r IN SELECT * FROM cuentas t WHERE t.cliente_id = p_cliente_id LOOP
    v_n := (v_n + 1::numeric);
    v_total := (v_total + v_r.saldo_deuda);
    IF (v_r.estado IN ('MOROSA', 'BLOQUEADA')) THEN
      v_morosas := (v_morosas + 1::numeric);
    END IF;
  END LOOP;
  IF (v_n = 0::numeric) THEN
    RETURN 'N';
  END IF;
  IF ((v_morosas >= 2::numeric) OR ((v_morosas = 1::numeric) AND (v_total > 2000000::numeric))) THEN
    RETURN 'D';
  END IF;
  IF (v_morosas = 1::numeric) THEN
    RETURN 'C';
  END IF;
  v_limite := (CASE WHEN (v_cli.segmento = 'PYME') THEN 10000000::numeric ELSE 3000000::numeric END);
  IF (v_total > v_limite) THEN
    RETURN 'B';
  END IF;
  RETURN 'A';
  PERFORM compat.raise_app_error(-6503, 'PL/SQL: Function returned without value');
END;
$body$;
