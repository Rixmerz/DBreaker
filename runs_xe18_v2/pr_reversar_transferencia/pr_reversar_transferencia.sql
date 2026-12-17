CREATE OR REPLACE PROCEDURE mig.pr_reversar_transferencia(IN p_id numeric, IN p_motivo text)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_t mig.transferencias%ROWTYPE;
BEGIN
  BEGIN
    SELECT * INTO STRICT v_t FROM transferencias t WHERE t.id = p_id;
  EXCEPTION
    WHEN no_data_found THEN v_t := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_t IS NULL) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.bitacora_intentos (id, ref_id, resultado, detalle, fecha) VALUES (%L, %L, %L, %L, %L)', nextval('seq_bitacora')::numeric, p_id, 'NO_EXISTE', concat('id=', coalesce(compat.to_char(p_id), '')), compat.sysdate()));
    PERFORM compat.raise_app_error((-20040::numeric), ('Transferencia no existe')::text);
  END IF;
  IF (v_t.estado <> 'OK') THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.bitacora_intentos (id, ref_id, resultado, detalle, fecha) VALUES (%L, %L, %L, %L, %L)', nextval('seq_bitacora')::numeric, p_id, 'RECHAZADO', concat('estado=', v_t.estado), compat.sysdate()));
    PERFORM compat.raise_app_error((-20041::numeric), ('Transferencia no reversable')::text);
  END IF;
  IF (compat.days_between(date_trunc('day', compat.sysdate()), date_trunc('day', v_t.creada)) > 7::numeric) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.bitacora_intentos (id, ref_id, resultado, detalle, fecha) VALUES (%L, %L, %L, %L, %L)', nextval('seq_bitacora')::numeric, p_id, 'RECHAZADO', 'plazo vencido', compat.sysdate()));
    PERFORM compat.raise_app_error((-20042::numeric), ('Plazo de reverso vencido')::text);
  END IF;
  IF ((p_motivo IS NULL) OR (length(nullif(p_motivo, ''))::numeric < 5::numeric)) THEN
    PERFORM compat.autonomous(format('INSERT INTO mig.bitacora_intentos (id, ref_id, resultado, detalle, fecha) VALUES (%L, %L, %L, %L, %L)', nextval('seq_bitacora')::numeric, p_id, 'RECHAZADO', 'motivo invalido', compat.sysdate()));
    PERFORM compat.raise_app_error((-20043::numeric), ('Motivo invalido')::text);
  END IF;
  UPDATE cuentas t SET saldo_favor = ((t.saldo_favor + v_t.monto) + v_t.comision) WHERE t.id = v_t.origen;
  UPDATE cuentas t SET saldo_favor = (t.saldo_favor - v_t.monto) WHERE t.id = v_t.destino;
  UPDATE transferencias t SET estado = 'REVERSADA' WHERE t.id = p_id;
  PERFORM compat.autonomous(format('INSERT INTO mig.bitacora_intentos (id, ref_id, resultado, detalle, fecha) VALUES (%L, %L, %L, %L, %L)', nextval('seq_bitacora')::numeric, p_id, 'OK', compat.substr(p_motivo, 1::numeric, 200::numeric), compat.sysdate()));
  RETURN;
END;
$body$;
