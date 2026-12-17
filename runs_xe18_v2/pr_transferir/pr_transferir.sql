CREATE OR REPLACE PROCEDURE mig.pr_transferir(IN p_origen numeric, IN p_destino numeric, IN p_monto numeric, OUT p_id numeric, OUT p_fecha_valor timestamp)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_org mig.cuentas%ROWTYPE;
  v_dst mig.cuentas%ROWTYPE;
  v_cli mig.clientes%ROWTYPE;
  v_tramo mig.tbl_comisiones%ROWTYPE;
  v_t mig.tbl_comisiones%ROWTYPE;
  v_com numeric;
  v_hoy numeric;
  v_fv timestamp;
  v_i numeric;
  v_tid numeric;
BEGIN
  IF ((p_monto IS NULL) OR (p_monto <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20034::numeric), ('Monto invalido')::text);
  END IF;
  IF (p_origen = p_destino) THEN
    PERFORM compat.raise_app_error((-20030::numeric), ('Origen y destino iguales')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_org FROM cuentas t WHERE t.id = p_origen;
  EXCEPTION
    WHEN no_data_found THEN v_org := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_org IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_dst FROM cuentas t WHERE t.id = p_destino;
  EXCEPTION
    WHEN no_data_found THEN v_dst := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_dst IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  IF ((v_org.estado = 'BLOQUEADA') OR (v_dst.estado = 'BLOQUEADA')) THEN
    PERFORM compat.raise_app_error((-20031::numeric), ('Cuenta bloqueada')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_cli FROM clientes t WHERE t.id = v_org.cliente_id;
  EXCEPTION
    WHEN no_data_found THEN v_cli := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_cli IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_tramo := NULL;
  FOR v_t IN SELECT * FROM tbl_comisiones t WHERE t.segmento = v_cli.segmento AND t.monto_desde <= p_monto ORDER BY t.monto_desde DESC LOOP
    v_tramo := v_t;
    EXIT;
  END LOOP;
  IF (v_tramo IS NULL) THEN
    PERFORM compat.raise_app_error((-1403::numeric), ('no data found')::text);
  END IF;
  v_com := compat.least(compat.greatest(round((p_monto * v_tramo.pct), 0), v_tramo.minimo), v_tramo.maximo);
  IF (v_org.cliente_id = v_dst.cliente_id) THEN
    v_com := 0::numeric;
  END IF;
  v_hoy := coalesce((SELECT sum(t.monto) FROM transferencias t WHERE t.origen = p_origen AND t.estado = 'OK' AND t.creada >= date_trunc('day', compat.sysdate())), 0::numeric);
  IF ((v_hoy + p_monto) > 2000000::numeric) THEN
    PERFORM compat.raise_app_error((-20032::numeric), ('Limite diario excedido')::text);
  END IF;
  IF (v_org.saldo_favor < (p_monto + v_com)) THEN
    PERFORM compat.raise_app_error((-20033::numeric), ('Saldo insuficiente')::text);
  END IF;
  v_fv := date_trunc('day', compat.sysdate());
  IF (extract(hour from compat.sysdate())::numeric >= 14::numeric) THEN
    v_fv := compat.add_days(v_fv, 1::numeric);
  END IF;
  FOR v_i IN 0..399 LOOP
    IF (((SELECT count(*) FROM feriados t WHERE t.fecha = v_fv)::numeric = 0::numeric) AND (extract(isodow from v_fv)::numeric < 6::numeric)) THEN
      EXIT;
    END IF;
    v_fv := compat.add_days(v_fv, 1::numeric);
  END LOOP;
  UPDATE cuentas t SET saldo_favor = ((t.saldo_favor - p_monto) - v_com) WHERE t.id = p_origen;
  UPDATE cuentas t SET saldo_favor = (t.saldo_favor + p_monto) WHERE t.id = p_destino;
  v_tid := nextval('seq_transfer')::numeric;
  INSERT INTO transferencias (id, origen, destino, monto, comision, fecha_valor, creada, estado)
    VALUES (v_tid, p_origen, p_destino, p_monto, v_com, v_fv, compat.sysdate(), 'OK');
  INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
    VALUES (nextval('seq_auditoria')::numeric, 'TRANSFER', v_tid, concat(concat(concat('monto=', compat.to_char(round(p_monto, 2))), ' com='), compat.to_char(round(v_com, 2))), compat.sysdate());
  IF (p_monto >= 1000000::numeric) THEN
    INSERT INTO auditoria (id, entidad, entidad_id, detalle, fecha)
      VALUES (nextval('seq_auditoria')::numeric, 'ALERTA_MONTO', v_tid, concat('origen=', compat.to_char(p_origen)), compat.sysdate());
  END IF;
  p_id := v_tid;
  p_fecha_valor := v_fv;
  RETURN;
END;
$body$;
