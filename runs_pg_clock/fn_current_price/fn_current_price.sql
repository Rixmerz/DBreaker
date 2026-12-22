CREATE OR REPLACE PROCEDURE mig.fn_current_price(IN p_product integer, OUT p_price numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_h numeric;
  v_prod mig.products%ROWTYPE;
  v_price numeric;
BEGIN
  v_h := extract(hour from compat.sysdate())::numeric;
  IF ((v_h < 8::numeric) OR (v_h >= 21::numeric)) THEN
    PERFORM compat.raise_app_error((-20010::numeric), ('Outside sales hours')::text);
  END IF;
  BEGIN
    SELECT products.* INTO STRICT v_prod FROM products products WHERE products.id = p_product;
  EXCEPTION
    WHEN no_data_found THEN v_prod := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_prod IS NULL) OR (v_prod.active <> 'Y')) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Product not available')::text);
  END IF;
  v_price := v_prod.price;
  IF (extract(isodow from compat.sysdate())::numeric IN (6::numeric, 7::numeric)) THEN
    v_price := round((v_price * 1.1::numeric), 0);
  ELSIF (trunc(extract(day from compat.sysdate()))::numeric = 1::numeric) THEN
    v_price := round((v_price * 0.85::numeric), 0);
  END IF;
  p_price := v_price;
  RETURN;
END;
$body$;
