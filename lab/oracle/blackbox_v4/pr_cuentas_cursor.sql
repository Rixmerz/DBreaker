CREATE OR REPLACE PROCEDURE pr_cuentas_cursor(p_cliente_id IN NUMBER, p_rc OUT SYS_REFCURSOR) AS
BEGIN
  OPEN p_rc FOR SELECT id, tipo, saldo_deuda FROM cuentas WHERE cliente_id = p_cliente_id ORDER BY id;
END;
