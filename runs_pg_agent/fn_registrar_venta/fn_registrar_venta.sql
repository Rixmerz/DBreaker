CREATE OR REPLACE PROCEDURE mig.fn_registrar_venta(IN p_cliente integer, IN p_producto integer, IN p_cantidad integer, OUT p_total numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_p mig.productos%ROWTYPE;
  v_c mig.clientes%ROWTYPE;
  v_pct numeric;
  v_d mig.descuentos%ROWTYPE;
  v_total numeric;
BEGIN
  IF ((p_cantidad IS NULL) OR (p_cantidad <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20001::numeric), ('Cantidad invalida')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_p FROM productos t WHERE t.id = p_producto;
  EXCEPTION
    WHEN no_data_found THEN v_p := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_p IS NULL) OR (v_p.activo <> 'S')) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Producto no disponible')::text);
  END IF;
  IF (v_p.stock < p_cantidad) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Stock insuficiente')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_c FROM clientes t WHERE t.id = p_cliente;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-20004::numeric), ('Cliente no existe')::text);
  END IF;
  v_pct := NULL;
  FOR v_d IN SELECT * FROM descuentos t WHERE t.cantidad_desde <= p_cantidad ORDER BY t.cantidad_desde DESC LOOP
    v_pct := v_d.pct;
    EXIT;
  END LOOP;
  v_total := round(((v_p.precio * p_cantidad) * (1::numeric - v_pct)), 0);
  IF ((v_c.deuda + v_total) > v_c.limite_credito) THEN
    PERFORM compat.raise_app_error((-20005::numeric), ('Limite de credito excedido')::text);
  END IF;
  UPDATE productos t SET stock = (t.stock - p_cantidad) WHERE t.id = p_producto;
  UPDATE clientes t SET deuda = (t.deuda + v_total) WHERE t.id = p_cliente;
  INSERT INTO ventas (id, cliente_id, producto_id, cantidad, total)
    VALUES (nextval('seq_ventas')::numeric, p_cliente, p_producto, p_cantidad, v_total);
  p_total := v_total;
  RETURN;
END;
$body$;
