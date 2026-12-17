CREATE OR REPLACE PACKAGE pkg_caja AS
  PROCEDURE retirar(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo OUT NUMBER);
  FUNCTION retiros_sesion RETURN NUMBER;
END pkg_caja;
