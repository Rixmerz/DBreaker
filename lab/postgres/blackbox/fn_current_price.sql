CREATE OR REPLACE FUNCTION sales.fn_current_price(p_product integer, OUT p_price numeric)
LANGUAGE plpgsql AS $$
DECLARE
  v_prod sales.products%ROWTYPE;
  v_hour_of_day integer := extract(hour from now());
BEGIN
  IF v_hour_of_day < 8 OR v_hour_of_day >= 21 THEN
    RAISE EXCEPTION 'Outside sales hours' USING ERRCODE = 'VT010';
  END IF;
  SELECT * INTO v_prod FROM sales.products WHERE id = p_product;
  IF NOT FOUND OR v_prod.active <> 'Y' THEN
    RAISE EXCEPTION 'Product not available' USING ERRCODE = 'VT002';
  END IF;
  p_price := v_prod.price;
  IF extract(isodow from now()) IN (6, 7) THEN
    p_price := round(p_price * 1.10, 0);
  ELSIF extract(day from now()) = 1 THEN
    p_price := round(p_price * 0.85, 0);
  END IF;
END;
$$;
