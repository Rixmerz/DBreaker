CREATE OR REPLACE PROCEDURE mig.fn_precio_vigente(IN p_producto integer, OUT p_precio numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $body$
#variable_conflict use_variable
DECLARE
  v_h numeric;
  v_prod mig.productos%ROWTYPE;
  v_precio numeric;
BEGIN
  v_h := extract(hour from compat.sysdate())::numeric;
  IF ((v_h < 8::numeric) OR (v_h >= 21::numeric)) THEN
    PERFORM compat.raise_app_error((-20010::numeric), ('Fuera de horario de venta')::text);
  END IF;
  BEGIN
    SELECT * INTO STRICT v_prod FROM productos t WHERE t.id = p_producto;
  EXCEPTION
    WHEN no_data_found THEN v_prod := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_prod IS NULL) OR (v_prod.activo <> 'S')) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Producto no disponible')::text);
  END IF;
  v_precio := v_prod.precio;
  IF (extract(isodow from compat.sysdate())::numeric IN (6::numeric, 7::numeric)) THEN
    v_precio := round((v_precio * 1.1::numeric), 0);
  ELSIF (trunc(extract(day from compat.sysdate()))::numeric = 1::numeric) THEN
    v_precio := round((v_precio * 0.85::numeric), 0);
  END IF;
  p_precio := v_precio;
  RETURN;
END;
$body$;
