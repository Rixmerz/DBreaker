CREATE OR REPLACE PROCEDURE mig.pr_resumen_cliente(IN p_cliente_id integer, IN p_desde timestamp, OUT p_resumen text, OUT p_categoria text)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_k mig.clientes%ROWTYPE;
  v_txt text;
  v_total numeric;
  v_g record;
  v_npag numeric;
  v_spag numeric;
  v_cat text;
BEGIN
  BEGIN
    SELECT clientes.* INTO STRICT v_k FROM clientes clientes WHERE clientes.id = p_cliente_id;
  EXCEPTION
    WHEN no_data_found THEN v_k := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_k IS NULL) THEN
    PERFORM compat.raise_app_error((-20060::numeric), (concat(concat('Cliente ', coalesce(compat.lpad(compat.to_char(p_cliente_id), 6::numeric, '0'), '')), ' no existe'))::text);
  END IF;
  v_txt := concat(concat(concat(concat(nullif(upper(compat.replace(v_k.nombre, ' ', '_')), ''), ' ['), v_k.segmento), '] al '), nullif(to_char(compat.sysdate(), 'DD-MON-YYYY'), ''));
  v_total := 0::numeric;
  FOR v_g IN SELECT c.tipo AS tipo, count(*)::numeric AS n, sum(c.saldo_deuda) AS deuda FROM cuentas c JOIN clientes k ON k.id = c.cliente_id WHERE k.id = p_cliente_id AND c.estado <> 'BLOQUEADA' GROUP BY c.tipo ORDER BY tipo LOOP
    v_txt := concat(concat(concat(concat(concat(concat(v_txt, '; '), v_g.tipo), ':'), compat.to_char(v_g.n)), 'x'), compat.lpad(compat.to_char(v_g.deuda), 10::numeric));
    v_total := (v_total + v_g.deuda);
  END LOOP;
  v_npag := (SELECT count(*)::numeric FROM movimientos m JOIN cuentas c ON c.id = m.cuenta_id WHERE c.cliente_id = p_cliente_id AND m.tipo = 'PAGO' AND m.fecha >= p_desde);
  v_spag := coalesce((SELECT sum(m.monto) FROM movimientos m JOIN cuentas c ON c.id = m.cuenta_id WHERE c.cliente_id = p_cliente_id AND m.tipo = 'PAGO' AND m.fecha >= p_desde), 0::numeric);
  v_txt := concat(concat(concat(concat(v_txt, '; pagos='), compat.to_char(v_npag)), ' por '), compat.to_char(v_spag));
  v_cat := (CASE WHEN v_k.segmento IS NOT DISTINCT FROM 'PYME' THEN 'EMPRESA' WHEN v_k.segmento IS NOT DISTINCT FROM 'PERSONA' THEN 'NATURAL' ELSE 'OTRO' END);
  IF ((v_npag = 0::numeric) AND (v_total > 1000000::numeric)) THEN
    v_cat := concat(v_cat, '-RIESGO');
  END IF;
  INSERT INTO reportes (id, cliente_id, generado, categoria, texto)
    VALUES (nextval('seq_reportes')::numeric, p_cliente_id, compat.sysdate(), v_cat, v_txt);
  p_resumen := v_txt;
  p_categoria := v_cat;
  RETURN;
END;
$body$;
