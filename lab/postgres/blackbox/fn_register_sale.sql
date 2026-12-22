CREATE OR REPLACE FUNCTION sales.fn_register_sale(p_customer integer, p_product integer,
                                                     p_quantity integer, OUT p_total numeric)
LANGUAGE plpgsql AS $$
DECLARE
  v_cust  sales.customers%ROWTYPE;
  v_prod sales.products%ROWTYPE;
  v_pct  numeric;
  v_gross numeric;
BEGIN
  IF p_quantity IS NULL OR p_quantity <= 0 THEN
    RAISE EXCEPTION 'Invalid quantity' USING ERRCODE = 'VT001';
  END IF;
  SELECT * INTO v_prod FROM sales.products WHERE id = p_product;
  IF NOT FOUND OR v_prod.active <> 'Y' THEN
    RAISE EXCEPTION 'Product not available' USING ERRCODE = 'VT002';
  END IF;
  IF v_prod.stock < p_quantity THEN
    RAISE EXCEPTION 'Insufficient stock' USING ERRCODE = 'VT003';
  END IF;
  SELECT * INTO v_cust FROM sales.customers WHERE id = p_customer;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'Customer does not exist' USING ERRCODE = 'VT004';
  END IF;
  SELECT pct INTO v_pct FROM sales.discounts
   WHERE qty_from <= p_quantity ORDER BY qty_from DESC LIMIT 1;
  v_gross := v_prod.price * p_quantity;
  p_total := round(v_gross * (1 - v_pct), 0);
  IF v_cust.debt + p_total > v_cust.credit_limit THEN
    RAISE EXCEPTION 'Credit limit exceeded' USING ERRCODE = 'VT005';
  END IF;
  UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product;
  UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer;
  INSERT INTO sales.sales (id, customer_id, product_id, quantity, total)
  VALUES (nextval('sales.seq_sales'), p_customer, p_product, p_quantity, p_total);
END;
$$;
