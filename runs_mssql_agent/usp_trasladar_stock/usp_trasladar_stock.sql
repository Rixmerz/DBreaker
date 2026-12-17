CREATE OR REPLACE PROCEDURE mig.usp_trasladar_stock(IN origen integer, IN destino integer, IN producto integer, IN cantidad integer, OUT saldo_origen integer)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_s mig.stock%ROWTYPE;
  v_c mig.capacidades%ROWTYPE;
  v_ocupado numeric;
  v_urg text;
  v_n numeric;
  v_s2 mig.stock%ROWTYPE;
BEGIN
  IF ((cantidad IS NULL) OR (cantidad <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20001::numeric), ('Cantidad invalida')::text);
  END IF;
  IF (origen = destino) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Origen igual a destino')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_s FROM stock t WHERE t.bodega = origen AND t.producto = producto;
  EXCEPTION
    WHEN no_data_found THEN v_s := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_s IS NULL) OR (v_s.cantidad < cantidad)) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Stock insuficiente en origen')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_c FROM capacidades t WHERE t.bodega = destino;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-20004::numeric), ('Bodega destino no existe')::text);
  END IF;
  v_ocupado := coalesce((SELECT sum(t.cantidad) FROM stock t WHERE t.bodega = destino), 0::numeric);
  IF ((v_ocupado + cantidad) > v_c.max_unidades) THEN
    PERFORM compat.raise_app_error((-20005::numeric), ('Capacidad de destino excedida')::text);
  END IF;
  v_urg := 'N';
  IF (cantidad >= 100::numeric) THEN
    v_urg := 'S';
  END IF;
  UPDATE stock t SET cantidad = (t.cantidad - cantidad) WHERE t.bodega = origen AND t.producto = producto;
  UPDATE stock t SET cantidad = (t.cantidad + cantidad) WHERE t.bodega = destino AND t.producto = producto;
  GET DIAGNOSTICS v_n = ROW_COUNT;
  IF (v_n = 0::numeric) THEN
    INSERT INTO stock (bodega, producto, cantidad)
      VALUES (destino, producto, cantidad);
  END IF;
  INSERT INTO traslados (id, origen, destino, producto, cantidad, urgente)
    VALUES (nextval('seq_traslados')::numeric, origen, destino, producto, cantidad, v_urg);
  BEGIN
    SELECT * INTO STRICT v_s2 FROM stock t WHERE t.bodega = origen AND t.producto = producto;
  EXCEPTION
    WHEN no_data_found THEN v_s2 := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  saldo_origen := v_s2.cantidad;
  RETURN;
END;
$body$;
