CREATE OR REPLACE PROCEDURE pr_resumen_cliente(
  p_cliente_id IN  PLS_INTEGER,
  p_desde      IN  DATE,
  p_resumen    OUT VARCHAR2,
  p_categoria  OUT VARCHAR2
) AS
  v_nombre   clientes.nombre%TYPE;
  v_segmento clientes.segmento%TYPE;
  v_txt      VARCHAR2(4000);
  v_pagos    NUMBER;
  v_monto    NUMBER;
  v_deuda    NUMBER := 0;
BEGIN
  BEGIN
    SELECT nombre, segmento INTO v_nombre, v_segmento FROM clientes WHERE id = p_cliente_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20060, 'Cliente ' || LPAD(p_cliente_id, 6, '0') || ' no existe');
  END;

  v_txt := UPPER(REPLACE(v_nombre, ' ', '_')) || ' [' || v_segmento || '] al ' || TO_CHAR(SYSDATE, 'DD-MON-YYYY');

  FOR r IN (SELECT c.tipo, COUNT(*) AS n, SUM(c.saldo_deuda) AS deuda, MAX(c.saldo_deuda) AS mayor
              FROM cuentas c
              JOIN clientes k ON k.id = c.cliente_id
             WHERE k.id = p_cliente_id AND c.estado <> 'BLOQUEADA'
             GROUP BY c.tipo
             ORDER BY c.tipo) LOOP
    v_txt := v_txt || '; ' || r.tipo || ':' || r.n || 'x' || LPAD(TO_CHAR(r.deuda), 10, ' ');
    v_deuda := v_deuda + r.deuda;
  END LOOP;

  SELECT COUNT(*), NVL(SUM(m.monto), 0) INTO v_pagos, v_monto
    FROM movimientos m
    JOIN cuentas c ON c.id = m.cuenta_id
   WHERE c.cliente_id = p_cliente_id AND m.tipo = 'PAGO' AND m.fecha >= p_desde;

  v_txt := v_txt || '; pagos=' || v_pagos || ' por ' || v_monto;

  SELECT DECODE(v_segmento, 'PYME', 'EMPRESA', 'PERSONA', 'NATURAL', 'OTRO') INTO p_categoria FROM dual;
  IF v_pagos = 0 AND v_deuda > 1000000 THEN
    p_categoria := p_categoria || '-RIESGO';
  END IF;

  INSERT INTO reportes (id, cliente_id, generado, categoria, texto)
  VALUES (seq_reportes.NEXTVAL, p_cliente_id, SYSDATE, p_categoria, v_txt);

  p_resumen := SUBSTR(v_txt, 1, 200);
END;
