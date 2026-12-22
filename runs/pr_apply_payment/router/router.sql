CREATE OR REPLACE FUNCTION mig.route__pr_apply_payment(p_account_id numeric, p_amount numeric, p_clock timestamp DEFAULT localtimestamp)
RETURNS text LANGUAGE sql STABLE AS $$
  SELECT CASE WHEN coalesce(p_amount <= 0, false) THEN 'new' ELSE CASE WHEN lk_accounts.status IS NOT DISTINCT FROM 'BLOCKED' THEN 'legacy' ELSE 'legacy' END END
  FROM (SELECT 1) AS one
  LEFT JOIN mig.accounts AS lk_accounts ON lk_accounts.id = p_account_id
$$;
