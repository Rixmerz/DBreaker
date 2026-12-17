CREATE OR REPLACE FUNCTION fn_categoria_riesgo(
  p_cliente_id IN NUMBER
) RETURN VARCHAR2 AS
  v_total    NUMBER := 0;
  v_morosas  PLS_INTEGER := 0;
  v_cuentas  PLS_INTEGER := 0;
  v_segmento clientes.segmento%TYPE;
BEGIN
  SELECT segmento INTO v_segmento FROM clientes WHERE id = p_cliente_id;

  FOR r IN (SELECT estado, saldo_deuda FROM cuentas WHERE cliente_id = p_cliente_id) LOOP
    v_cuentas := v_cuentas + 1;
    v_total   := v_total + r.saldo_deuda;
    IF r.estado IN ('MOROSA', 'BLOQUEADA') THEN
      v_morosas := v_morosas + 1;
    END IF;
  END LOOP;

  IF v_cuentas = 0 THEN
    RETURN 'N';
  ELSIF v_morosas >= 2 OR (v_morosas = 1 AND v_total > 2000000) THEN
    RETURN 'D';
  ELSIF v_morosas = 1 THEN
    RETURN 'C';
  ELSIF v_total > CASE v_segmento WHEN 'PYME' THEN 10000000 ELSE 3000000 END THEN
    RETURN 'B';
  ELSE
    RETURN 'A';
  END IF;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RETURN 'X';
END;
