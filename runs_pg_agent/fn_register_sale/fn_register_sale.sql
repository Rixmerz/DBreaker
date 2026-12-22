CREATE OR REPLACE PROCEDURE mig.fn_register_sale(IN p_customer integer, IN p_product integer, IN p_quantity integer, OUT p_total numeric)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_p mig.products%ROWTYPE;
  v_c mig.customers%ROWTYPE;
  v_pct numeric;
  v_d mig.discounts%ROWTYPE;
  v_total numeric;
BEGIN
  IF ((p_quantity IS NULL) OR (p_quantity <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20001::numeric), ('Invalid quantity')::text);
  END IF;
  BEGIN
    SELECT products.* INTO STRICT v_p FROM products products WHERE products.id = p_product;
  EXCEPTION
    WHEN no_data_found THEN v_p := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_p IS NULL) OR (v_p.active <> 'Y')) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Product not available')::text);
  END IF;
  IF (v_p.stock < p_quantity) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Insufficient stock')::text);
  END IF;
  BEGIN
    SELECT customers.* INTO STRICT v_c FROM customers customers WHERE customers.id = p_customer;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-20004::numeric), ('Customer does not exist')::text);
  END IF;
  v_pct := NULL;
  FOR v_d IN SELECT discounts.* FROM discounts discounts WHERE discounts.qty_from <= p_quantity ORDER BY discounts.qty_from DESC LOOP
    v_pct := v_d.pct;
    EXIT;
  END LOOP;
  v_total := round(((v_p.price * p_quantity) * (1::numeric - v_pct)), 0);
  IF ((v_c.debt + v_total) > v_c.credit_limit) THEN
    PERFORM compat.raise_app_error((-20005::numeric), ('Credit limit exceeded')::text);
  END IF;
  UPDATE products t SET stock = (t.stock - p_quantity) WHERE t.id = p_product;
  UPDATE customers t SET debt = (t.debt + v_total) WHERE t.id = p_customer;
  INSERT INTO sales (id, customer_id, product_id, quantity, total)
    VALUES (nextval('seq_sales')::numeric, p_customer, p_product, p_quantity, v_total);
  p_total := v_total;
  RETURN;
END;
$body$;
