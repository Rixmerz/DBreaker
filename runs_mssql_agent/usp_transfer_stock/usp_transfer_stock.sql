CREATE OR REPLACE PROCEDURE mig.usp_transfer_stock(IN origin integer, IN destination integer, IN product integer, IN quantity integer, OUT origin_balance integer)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_s mig.stock%ROWTYPE;
  v_c mig.capacities%ROWTYPE;
  v_occupied numeric;
  v_urg text;
  v_n numeric;
  v_s2 mig.stock%ROWTYPE;
BEGIN
  IF ((quantity IS NULL) OR (quantity <= 0::numeric)) THEN
    PERFORM compat.raise_app_error((-20001::numeric), ('Invalid quantity')::text);
  END IF;
  IF (origin = destination) THEN
    PERFORM compat.raise_app_error((-20002::numeric), ('Origin equals destination')::text);
  END IF;
  BEGIN
    SELECT stock.* INTO STRICT v_s FROM stock stock WHERE stock.warehouse = origin AND stock.product = product;
  EXCEPTION
    WHEN no_data_found THEN v_s := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF ((v_s IS NULL) OR (v_s.quantity < quantity)) THEN
    PERFORM compat.raise_app_error((-20003::numeric), ('Insufficient stock at origin')::text);
  END IF;
  BEGIN
    SELECT capacities.* INTO STRICT v_c FROM capacities capacities WHERE capacities.warehouse = destination;
  EXCEPTION
    WHEN no_data_found THEN v_c := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_c IS NULL) THEN
    PERFORM compat.raise_app_error((-20004::numeric), ('Destination warehouse does not exist')::text);
  END IF;
  v_occupied := coalesce((SELECT sum(stock.quantity) FROM stock stock WHERE stock.warehouse = destination), 0::numeric);
  IF ((v_occupied + quantity) > v_c.max_units) THEN
    PERFORM compat.raise_app_error((-20005::numeric), ('Destination capacity exceeded')::text);
  END IF;
  v_urg := 'N';
  IF (quantity >= 100::numeric) THEN
    v_urg := 'Y';
  END IF;
  UPDATE stock t SET quantity = (t.quantity - quantity) WHERE t.warehouse = origin AND t.product = product;
  UPDATE stock t SET quantity = (t.quantity + quantity) WHERE t.warehouse = destination AND t.product = product;
  GET DIAGNOSTICS v_n = ROW_COUNT;
  IF (v_n = 0::numeric) THEN
    INSERT INTO stock (warehouse, product, quantity)
      VALUES (destination, product, quantity);
  END IF;
  INSERT INTO stock_transfers (id, origin, destination, product, quantity, urgent)
    VALUES (nextval('seq_stock_transfers')::numeric, origin, destination, product, quantity, v_urg);
  BEGIN
    SELECT stock.* INTO STRICT v_s2 FROM stock stock WHERE stock.warehouse = origin AND stock.product = product;
  EXCEPTION
    WHEN no_data_found THEN v_s2 := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  origin_balance := v_s2.quantity;
  RETURN;
END;
$body$;
