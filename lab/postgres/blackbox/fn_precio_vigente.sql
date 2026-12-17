CREATE OR REPLACE FUNCTION ventas.fn_precio_vigente(p_producto integer, OUT p_precio numeric)
LANGUAGE plpgsql AS $$
DECLARE
  v_prod ventas.productos%ROWTYPE;
  v_hora integer := extract(hour from now());
BEGIN
  IF v_hora < 8 OR v_hora >= 21 THEN
    RAISE EXCEPTION 'Fuera de horario de venta' USING ERRCODE = 'VT010';
  END IF;
  SELECT * INTO v_prod FROM ventas.productos WHERE id = p_producto;
  IF NOT FOUND OR v_prod.activo <> 'S' THEN
    RAISE EXCEPTION 'Producto no disponible' USING ERRCODE = 'VT002';
  END IF;
  p_precio := v_prod.precio;
  IF extract(isodow from now()) IN (6, 7) THEN
    p_precio := round(p_precio * 1.10, 0);
  ELSIF extract(day from now()) = 1 THEN
    p_precio := round(p_precio * 0.85, 0);
  END IF;
END;
$$;
