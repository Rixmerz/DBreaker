CREATE OR REPLACE FUNCTION mig.route__pr_aplicar_pago(p_cuenta_id numeric, p_monto numeric, p_clock timestamp DEFAULT localtimestamp)
RETURNS text LANGUAGE sql STABLE AS $$
  SELECT CASE WHEN coalesce(p_monto <= 0, false) THEN 'new' ELSE CASE WHEN lk_cuentas.estado IS NOT DISTINCT FROM 'BLOQUEADA' THEN 'legacy' ELSE 'legacy' END END
  FROM (SELECT 1) AS one
  LEFT JOIN mig.cuentas AS lk_cuentas ON lk_cuentas.id = p_cuenta_id
$$;
