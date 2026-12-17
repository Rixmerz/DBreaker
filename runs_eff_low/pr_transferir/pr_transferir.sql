CREATE OR REPLACE PROCEDURE mig.pr_transferir(IN p_origen numeric, IN p_destino numeric, IN p_monto numeric, OUT p_id numeric, OUT p_fecha_valor timestamp)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_o mig.cuentas%ROWTYPE;
  v_d mig.cuentas%ROWTYPE;
  v_cl mig.clientes%ROWTYPE;
  v_tope mig.tbl_comisiones%ROWTYPE;
  v_r mig.tbl_comisiones%ROWTYPE;
  v_com numeric;
  v_now timestamp;
  v_hoy timestamp;
  v_acum numeric;
  v_fv timestamp;
  v_i numeric;
  v_tid numeric;
  v_aid numeric;
BEGIN
  IF ((p_monto IS NULL) OR (p_monto <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20034::numeric), ('Monto invalido')::text);
  END IF;
  IF ((NOT (p_origen IS NULL)) AND (p_origen = p_destino)) THEN
    PERFORM compat.raise_app_error((-20030::numeric), ('Origen y destino iguales')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_o FROM cuentas t WHERE t.id = p_origen;
  EXCEPTION
    WHEN no_data_found THEN v_o := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_o IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_d FROM cuentas t WHERE t.id = p_destino;
  EXCEPTION
    WHEN no_data_found THEN v_d := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_d IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_o.estado = 'BLOQUEADA') OR (v_d.estado = 'BLOQUEADA')) THEN
    PERFORM compat.raise_app_error((-20031::numeric), ('Cuenta bloqueada')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_cl FROM clientes t WHERE t.id = v_o.cliente_id;
  EXCEPTION
    WHEN no_data_found THEN v_cl := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cl IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_tope := NULL;
  FOR v_r IN SELECT * FROM tbl_comisiones t WHERE t.segmento = v_cl.segmento AND t.monto_desde <= p_monto ORDER BY t.monto_desde DESC LOOP
    v_tope := v_r;
    EXIT;
  END LOOP;
  IF (v_tope IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_com := round((p_monto * v_tope.pct), 0);
  IF (v_com < v_tope.minimo) THEN
    v_com := v_tope.minimo;
  END IF;
  IF (v_com > v_tope.maximo) THEN
    v_com := v_tope.maximo;
  END IF;
  IF (v_o.cliente_id = v_d.cliente_id) THEN
    v_com := 0::numeric;
  END IF;
  v_now := compat.sysdate();
  v_hoy := date_trunc('day', v_now);
  v_acum := coalesce((SELECT sum(t.monto) FROM transferencias t WHERE t.origen = p_origen AND t.estado = 'OK' AND t.creada >= v_hoy), 0::numeric);
  IF ((v_acum + p_monto) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Limite diario excedido')::text);
  END IF;
  IF (v_o.saldo_favor < (p_monto + v_com)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Saldo insuficiente')::text);
  END IF;
  v_fv := v_hoy;
  IF (extract(hour from v_now)::numeric >= 14::numeric) THEN
    v_fv := compat.add_days(v_hoy, 1::numeric);
  END IF;
  FOR v_i IN 0..59 LOOP
    IF ((extract(isodow from v_fv)::numeric >= 6::numeric) OR ((SELECT count(*) FROM feriados t WHERE t.fecha = v_fv)::numeric > 0::numeric)) THEN
      v_fv := compat.add_days(v_fv, 1::numeric);
    ELSE
      EXIT;
    END IF;
  END LOOP;
  UPDATE cuentas t SET saldo_favor = ((t.saldo_favor - p_monto) - v_com) WHERE t.id = p_origen;
  UPDATE cuentas t SET saldo_favor = (t.saldo_favor + p_monto) WHERE t.id = p_destino;
  v_tid := nextval('seq_transfer')::numeric;
  v_aid := nextval('seq_auditoria')::numeric;
  INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
    VALUES (v_aid, 'TRANSFER', v_tid, concat(concat(concat('monto=', compat.to_char(p_monto)), ' com='), compat.to_char(v_com)), v_now);
  IF (p_monto >= 1000000::numeric) THEN
    INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
      VALUES (nextval('seq_auditoria')::numeric, 'ALERTA_MONTO', v_tid, concat('origen=', compat.to_char(p_origen)), v_now);
  END IF;
  INSERT INTO transferencias (id, origen, destino, monto, comision, fecha_valor, creada, estado)
    VALUES (v_tid, p_origen, p_destino, p_monto, v_com, v_fv, v_now, 'OK');
  p_id := v_tid;
  p_fecha_valor := v_fv;
  RETURN;
END;
$body$;
