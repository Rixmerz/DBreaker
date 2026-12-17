CREATE OR REPLACE PROCEDURE pr_transferir(
  p_origen      IN  NUMBER,
  p_destino     IN  NUMBER,
  p_monto       IN  NUMBER,
  p_id          OUT NUMBER,
  p_fecha_valor OUT DATE
) AS
  c_limite_diario CONSTANT NUMBER := 2000000;
  c_hora_corte    CONSTANT PLS_INTEGER := 14;
  v_org   cuentas%ROWTYPE;
  v_dst   cuentas%ROWTYPE;
  v_seg   clientes.segmento%TYPE;
  v_pct   tbl_comisiones.pct%TYPE;
  v_min   tbl_comisiones.minimo%TYPE;
  v_max   tbl_comisiones.maximo%TYPE;
  v_com   NUMBER;
  v_hoy   NUMBER;
  v_fv    DATE;
  v_n     PLS_INTEGER;
BEGIN
  IF p_monto IS NULL OR p_monto <= 0 THEN
    RAISE_APPLICATION_ERROR(-20034, 'Monto invalido');
  END IF;
  IF p_origen = p_destino THEN
    RAISE_APPLICATION_ERROR(-20030, 'Origen y destino iguales');
  END IF;

  SELECT * INTO v_org FROM cuentas WHERE id = p_origen;
  SELECT * INTO v_dst FROM cuentas WHERE id = p_destino;
  IF v_org.estado = 'BLOQUEADA' OR v_dst.estado = 'BLOQUEADA' THEN
    RAISE_APPLICATION_ERROR(-20031, 'Cuenta bloqueada');
  END IF;

  SELECT segmento INTO v_seg FROM clientes WHERE id = v_org.cliente_id;
  SELECT pct, minimo, maximo INTO v_pct, v_min, v_max
    FROM tbl_comisiones
   WHERE segmento = v_seg
     AND monto_desde = (SELECT MAX(monto_desde) FROM tbl_comisiones
                         WHERE segmento = v_seg AND monto_desde <= p_monto);

  v_com := LEAST(GREATEST(ROUND(p_monto * v_pct), v_min), v_max);
  IF v_org.cliente_id = v_dst.cliente_id THEN
    v_com := 0;
  END IF;

  SELECT NVL(SUM(monto), 0) INTO v_hoy
    FROM transferencias
   WHERE origen = p_origen AND estado = 'OK' AND creada >= TRUNC(SYSDATE);
  IF v_hoy + p_monto > c_limite_diario THEN
    RAISE_APPLICATION_ERROR(-20032, 'Limite diario excedido');
  END IF;
  IF v_org.saldo_favor < p_monto + v_com THEN
    RAISE_APPLICATION_ERROR(-20033, 'Saldo insuficiente');
  END IF;

  v_fv := TRUNC(SYSDATE);
  IF TO_NUMBER(TO_CHAR(SYSDATE, 'HH24')) >= c_hora_corte THEN
    v_fv := v_fv + 1;
  END IF;
  LOOP
    SELECT COUNT(*) INTO v_n FROM feriados WHERE fecha = v_fv;
    EXIT WHEN v_n = 0 AND TO_CHAR(v_fv, 'DY', 'NLS_DATE_LANGUAGE=ENGLISH') NOT IN ('SAT', 'SUN');
    v_fv := v_fv + 1;
  END LOOP;

  UPDATE cuentas SET saldo_favor = saldo_favor - p_monto - v_com WHERE id = p_origen;
  UPDATE cuentas SET saldo_favor = saldo_favor + p_monto WHERE id = p_destino;

  INSERT INTO transferencias (id, origen, destino, monto, comision, fecha_valor, creada, estado)
  VALUES (seq_transfer.NEXTVAL, p_origen, p_destino, p_monto, v_com, v_fv, SYSDATE, 'OK')
  RETURNING id INTO p_id;

  p_fecha_valor := v_fv;
END;
