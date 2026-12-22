CREATE OR REPLACE PROCEDURE mig.pr_customer_statement(IN p_customer_id integer, IN p_from timestamp, OUT p_summary text, OUT p_category text)
LANGUAGE plpgsql
SET search_path = mig, pg_catalog, compat
AS $body$
#variable_conflict use_variable
DECLARE
  v_k mig.customers%ROWTYPE;
  v_txt text;
  v_total numeric;
  v_g record;
  v_n_payments numeric;
  v_spag numeric;
  v_cat text;
BEGIN
  BEGIN
    SELECT customers.* INTO STRICT v_k FROM customers customers WHERE customers.id = p_customer_id;
  EXCEPTION
    WHEN no_data_found THEN v_k := NULL;
    WHEN too_many_rows THEN PERFORM compat.raise_app_error(-1422, 'exact fetch returned more than the requested number of rows');
  END;
  IF (v_k IS NULL) THEN
    PERFORM compat.raise_app_error((-20060::numeric), (concat(concat('Customer ', coalesce(compat.lpad(compat.to_char(p_customer_id), 6::numeric, '0'), '')), ' does not exist'))::text);
  END IF;
  v_txt := concat(concat(concat(concat(nullif(upper(compat.replace(v_k.name, ' ', '_')), ''), ' ['), v_k.segment), '] as of '), nullif(to_char(compat.sysdate(), 'DD-MON-YYYY'), ''));
  v_total := 0::numeric;
  FOR v_g IN SELECT c.kind AS kind, count(*)::numeric AS n, sum(c.debt_balance) AS debt FROM accounts c JOIN customers k ON k.id = c.customer_id WHERE k.id = p_customer_id AND c.status <> 'BLOCKED' GROUP BY c.kind ORDER BY kind LOOP
    v_txt := concat(concat(concat(concat(concat(concat(v_txt, '; '), v_g.kind), ':'), compat.to_char(v_g.n)), 'x'), compat.lpad(compat.to_char(v_g.debt), 10::numeric));
    v_total := (v_total + v_g.debt);
  END LOOP;
  v_n_payments := (SELECT count(*)::numeric FROM movements m JOIN accounts c ON c.id = m.account_id WHERE c.customer_id = p_customer_id AND m.kind = 'PAYMENT' AND m.event_date >= p_from);
  v_spag := coalesce((SELECT sum(m.amount) FROM movements m JOIN accounts c ON c.id = m.account_id WHERE c.customer_id = p_customer_id AND m.kind = 'PAYMENT' AND m.event_date >= p_from), 0::numeric);
  v_txt := concat(concat(concat(concat(v_txt, '; payments='), compat.to_char(v_n_payments)), ' for '), compat.to_char(v_spag));
  v_cat := (CASE WHEN v_k.segment IS NOT DISTINCT FROM 'SMB' THEN 'BUSINESS' WHEN v_k.segment IS NOT DISTINCT FROM 'RETAIL' THEN 'PERSONAL' ELSE 'OTHER' END);
  IF ((v_n_payments = 0::numeric) AND (v_total > 1000000::numeric)) THEN
    v_cat := concat(v_cat, '-RISK');
  END IF;
  INSERT INTO reports (id, customer_id, generated, category, body)
    VALUES (nextval('seq_reports')::numeric, p_customer_id, compat.sysdate(), v_cat, v_txt);
  p_summary := v_txt;
  p_category := v_cat;
  RETURN;
END;
$body$;
