CREATE OR REPLACE PACKAGE BODY pkg_caja AS
  c_tope_sesion CONSTANT NUMBER := 500000;
  c_cargo       CONSTANT NUMBER := 300;
  g_total  NUMBER := 0;
  g_conteo PLS_INTEGER := 0;

  PROCEDURE retirar(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo OUT NUMBER) IS
    v_favor cuentas.saldo_favor%TYPE;
    v_cargo NUMBER := 0;
  BEGIN
    IF p_monto IS NULL OR p_monto <= 0 THEN
      RAISE_APPLICATION_ERROR(-20050, 'Monto invalido');
    END IF;
    IF g_total + p_monto > c_tope_sesion THEN
      RAISE_APPLICATION_ERROR(-20051, 'Tope de sesion excedido');
    END IF;
    SELECT saldo_favor INTO v_favor FROM cuentas WHERE id = p_cuenta_id;
    g_conteo := g_conteo + 1;
    IF MOD(g_conteo, 3) = 0 THEN
      v_cargo := c_cargo;
    END IF;
    IF v_favor < p_monto + v_cargo THEN
      RAISE_APPLICATION_ERROR(-20052, 'Saldo insuficiente');
    END IF;
    UPDATE cuentas SET saldo_favor = saldo_favor - p_monto - v_cargo WHERE id = p_cuenta_id;
    INSERT INTO retiros (id, cuenta_id, monto, cargo, fecha)
    VALUES (seq_retiros.NEXTVAL, p_cuenta_id, p_monto, v_cargo, SYSDATE);
    g_total := g_total + p_monto;
    p_saldo := v_favor - p_monto - v_cargo;
  END;

  FUNCTION retiros_sesion RETURN NUMBER IS
  BEGIN
    RETURN g_conteo;
  END;
END pkg_caja;
