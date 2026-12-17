CREATE OR REPLACE FUNCTION ventas.fn_registrar_venta(p_cliente integer, p_producto integer,
                                                     p_cantidad integer, OUT p_total numeric)
LANGUAGE plpgsql AS $$
DECLARE
  v_cli  ventas.clientes%ROWTYPE;
  v_prod ventas.productos%ROWTYPE;
  v_pct  numeric;
  v_bruto numeric;
BEGIN
  IF p_cantidad IS NULL OR p_cantidad <= 0 THEN
    RAISE EXCEPTION 'Cantidad invalida' USING ERRCODE = 'VT001';
  END IF;
  SELECT * INTO v_prod FROM ventas.productos WHERE id = p_producto;
  IF NOT FOUND OR v_prod.activo <> 'S' THEN
    RAISE EXCEPTION 'Producto no disponible' USING ERRCODE = 'VT002';
  END IF;
  IF v_prod.stock < p_cantidad THEN
    RAISE EXCEPTION 'Stock insuficiente' USING ERRCODE = 'VT003';
  END IF;
  SELECT * INTO v_cli FROM ventas.clientes WHERE id = p_cliente;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'Cliente no existe' USING ERRCODE = 'VT004';
  END IF;
  SELECT pct INTO v_pct FROM ventas.descuentos
   WHERE cantidad_desde <= p_cantidad ORDER BY cantidad_desde DESC LIMIT 1;
  v_bruto := v_prod.precio * p_cantidad;
  p_total := round(v_bruto * (1 - v_pct), 0);
  IF v_cli.deuda + p_total > v_cli.limite_credito THEN
    RAISE EXCEPTION 'Limite de credito excedido' USING ERRCODE = 'VT005';
  END IF;
  UPDATE ventas.productos SET stock = stock - p_cantidad WHERE id = p_producto;
  UPDATE ventas.clientes SET deuda = deuda + p_total WHERE id = p_cliente;
  INSERT INTO ventas.ventas (id, cliente_id, producto_id, cantidad, total)
  VALUES (nextval('ventas.seq_ventas'), p_cliente, p_producto, p_cantidad, p_total);
END;
$$;
