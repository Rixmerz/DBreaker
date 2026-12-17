CREATE OR REPLACE PROCEDURE pr_aplicar_pago(
  p_cuenta_id   IN  NUMBER,
  p_monto       IN  NUMBER,
  p_saldo_final OUT NUMBER
) AS
  v_deuda   cuentas.saldo_deuda%TYPE;
  v_favor   cuentas.saldo_favor%TYPE;
  v_estado  cuentas.estado%TYPE;
  v_exceso  NUMBER;
BEGIN
  IF p_monto IS NULL OR p_monto <= 0 THEN
    RAISE_APPLICATION_ERROR(-20003, 'Monto invalido');
  END IF;

  BEGIN
    SELECT saldo_deuda, saldo_favor, estado
      INTO v_deuda, v_favor, v_estado
      FROM cuentas
     WHERE id = p_cuenta_id
       FOR UPDATE;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20001, 'Cuenta ' || p_cuenta_id || ' no existe');
  END;

  IF v_estado = 'BLOQUEADA' THEN
    RAISE_APPLICATION_ERROR(-20002, 'Cuenta bloqueada');
  END IF;

  IF p_monto > v_deuda THEN
    v_exceso := p_monto - v_deuda;
    v_deuda  := 0;
    v_favor  := v_favor + v_exceso;
  ELSE
    v_deuda := v_deuda - p_monto;
  END IF;

  IF v_deuda = 0 AND v_estado = 'MOROSA' THEN
    v_estado := 'AL_DIA';
  END IF;

  UPDATE cuentas
     SET saldo_deuda       = v_deuda,
         saldo_favor       = v_favor,
         estado            = v_estado,
         fecha_ultimo_pago = TRUNC(SYSDATE)
   WHERE id = p_cuenta_id;

  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
  VALUES (seq_movimientos.NEXTVAL, p_cuenta_id, 'PAGO', p_monto, SYSDATE);

  p_saldo_final := v_deuda;
END;
