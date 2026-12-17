-- Traducción "literal" de pr_aplicar_pago al estilo de un conversor automático
-- (como ora2pg), hecha con acceso a la fuente. Contiene trampas típicas:
--  * '||' de PostgreSQL devuelve NULL con un operando NULL (en Oracle se ignora);
--  * las variables %TYPE de Oracle redondean a la escala de la columna; aquí se
--    declararon como numeric sin escala;
--  * RAISE_APPLICATION_ERROR traducido a RAISE EXCEPTION 'ORA-2000x: ...'.
CREATE OR REPLACE PROCEDURE mig.pr_aplicar_pago(
  p_cuenta_id IN numeric, p_monto IN numeric, OUT p_saldo_final numeric)
LANGUAGE plpgsql
SET search_path = mig, compat, pg_catalog
AS $$
DECLARE
  v_deuda  numeric;
  v_favor  numeric;
  v_estado varchar(10);
  v_exceso numeric;
BEGIN
  IF p_monto IS NULL OR p_monto <= 0 THEN
    RAISE EXCEPTION 'ORA-20003: Monto invalido';
  END IF;

  SELECT saldo_deuda, saldo_favor, estado INTO v_deuda, v_favor, v_estado
    FROM cuentas WHERE id = p_cuenta_id FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION '%', 'ORA-20001: Cuenta ' || p_cuenta_id || ' no existe';
  END IF;

  IF v_estado = 'BLOQUEADA' THEN
    RAISE EXCEPTION 'ORA-20002: Cuenta bloqueada';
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
     SET saldo_deuda = v_deuda, saldo_favor = v_favor, estado = v_estado,
         fecha_ultimo_pago = date_trunc('day', compat.sysdate())
   WHERE id = p_cuenta_id;

  INSERT INTO movimientos (id, cuenta_id, tipo, monto, fecha)
  VALUES (nextval('seq_movimientos'), p_cuenta_id, 'PAGO', p_monto, compat.sysdate());

  p_saldo_final := v_deuda;
END;
$$;
