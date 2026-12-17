"""PostgreSQL compatibility layer: the Oracle semantics the IR assumes."""

COMPAT_SQL = r"""
CREATE SCHEMA IF NOT EXISTS compat;

-- Controllable SYSDATE: the verifier sets dbreaker.fixed_date (like FIXED_DATE in Oracle).
CREATE OR REPLACE FUNCTION compat.sysdate() RETURNS timestamp(0) LANGUAGE sql STABLE AS $$
  SELECT COALESCE(NULLIF(current_setting('dbreaker.fixed_date', true), '')::timestamp(0),
                  localtimestamp(0))
$$;

CREATE OR REPLACE FUNCTION compat.last_day(d timestamp) RETURNS timestamp LANGUAGE sql IMMUTABLE AS $$
  SELECT ((date_trunc('month', d) + interval '1 month' - interval '1 day')::date + d::time)::timestamp
$$;

CREATE OR REPLACE FUNCTION compat.add_days(d timestamp, n numeric) RETURNS timestamp
LANGUAGE sql IMMUTABLE AS $$
  SELECT d + (n * 86400)::float8 * interval '1 second'
$$;

CREATE OR REPLACE FUNCTION compat.add_months(d timestamp, n numeric) RETURNS timestamp
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE
    WHEN d::date = (date_trunc('month', d) + interval '1 month' - interval '1 day')::date
      THEN ((date_trunc('month', d) + (trunc(n)::int + 1) * interval '1 month'
             - interval '1 day')::date + d::time)::timestamp
    ELSE d + trunc(n)::int * interval '1 month'
  END
$$;

-- Oracle NUMBER division: 38 significant digits (PostgreSQL gives ~16 decimals).
CREATE OR REPLACE FUNCTION compat.div(a numeric, b numeric) RETURNS numeric
LANGUAGE plpgsql IMMUTABLE AS $$
DECLARE q numeric;
BEGIN
  IF a IS NULL OR b IS NULL THEN RETURN NULL; END IF;
  IF b = 0 THEN
    RAISE EXCEPTION USING MESSAGE = 'divisor is equal to zero', ERRCODE = 'P0001', HINT = 'ora:-1476';
  END IF;
  q := round(a, 80) / b;
  IF q = 0 THEN RETURN 0; END IF;
  RETURN trim_scale(round(q, 37 - floor(log(abs(q)))::int));
END;
$$;

CREATE OR REPLACE FUNCTION compat.days_between(a timestamp, b timestamp) RETURNS numeric
LANGUAGE sql IMMUTABLE AS $$
  SELECT compat.div(EXTRACT(EPOCH FROM (a - b))::numeric, 86400)
$$;

-- Oracle implicit NUMBER -> VARCHAR2 conversion: '.5', '100', '-.25'.
CREATE OR REPLACE FUNCTION compat.to_char(x numeric) RETURNS text LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN x IS NULL THEN NULL
              WHEN x = 0 THEN '0'
              ELSE regexp_replace(trim_scale(x)::text, '^(-?)0\.', '\1.') END
$$;
CREATE OR REPLACE FUNCTION compat.to_char(x text) RETURNS text LANGUAGE sql IMMUTABLE AS $$
  SELECT x
$$;

-- Oracle SUBSTR (1-based, 0 = 1, negative counts from the end, '' = NULL).
CREATE OR REPLACE FUNCTION compat.substr(s text, start numeric, n numeric DEFAULT NULL) RETURNS text
LANGUAGE plpgsql IMMUTABLE AS $$
DECLARE i int; r text;
BEGIN
  IF s IS NULL OR start IS NULL THEN RETURN NULL; END IF;
  i := trunc(start)::int;
  IF i = 0 THEN i := 1; END IF;
  IF i < 0 THEN i := length(s) + i + 1; END IF;
  IF i < 1 OR i > length(s) THEN RETURN NULL; END IF;
  IF n IS NULL THEN r := substring(s from i);
  ELSIF trunc(n) < 1 THEN RETURN NULL;
  ELSE r := substring(s from i for trunc(n)::int); END IF;
  RETURN nullif(r, '');
END;
$$;

-- PRAGMA AUTONOMOUS_TRANSACTION: executes and commits in another session via dblink.
CREATE EXTENSION IF NOT EXISTS dblink;
CREATE OR REPLACE FUNCTION compat.autonomous(sql text) RETURNS void
LANGUAGE plpgsql SET search_path = public, pg_catalog AS $$
DECLARE dsn text := current_setting('dbreaker.autonomous_dsn', true);
BEGIN
  IF dsn IS NULL OR dsn = '' THEN
    RAISE EXCEPTION 'compat.autonomous: configure dbreaker.autonomous_dsn (dblink connection string)';
  END IF;
  PERFORM dblink_exec(dsn, sql);
END;
$$;

-- Oracle LEAST/GREATEST: NULL if any argument is NULL (PostgreSQL's ignore it).
CREATE OR REPLACE FUNCTION compat.least(VARIADIC a anycompatiblearray) RETURNS anycompatible
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN array_position(a, NULL) IS NOT NULL THEN NULL ELSE (SELECT min(x) FROM unnest(a) x) END
$$;
CREATE OR REPLACE FUNCTION compat.greatest(VARIADIC a anycompatiblearray) RETURNS anycompatible
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN array_position(a, NULL) IS NOT NULL THEN NULL ELSE (SELECT max(x) FROM unnest(a) x) END
$$;

-- Package state (Oracle package globals): per backend, and NOT transactional — it must
-- survive a rollback, so writes go through an autonomous dblink session.
CREATE TABLE IF NOT EXISTS compat.pkg_state (
  pid   int  NOT NULL,
  name  text NOT NULL,
  value text,
  PRIMARY KEY (pid, name)
);
CREATE OR REPLACE FUNCTION compat.pkg_get(k text) RETURNS text LANGUAGE sql VOLATILE AS $$
  SELECT value FROM compat.pkg_state WHERE pid = pg_backend_pid() AND name = k
$$;
CREATE OR REPLACE FUNCTION compat.pkg_set(k text, v text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  PERFORM compat.autonomous(format(
    'INSERT INTO compat.pkg_state (pid, name, value) VALUES (%s, %L, %L) '
    'ON CONFLICT (pid, name) DO UPDATE SET value = EXCLUDED.value', pg_backend_pid(), k, v));
END;
$$;
CREATE OR REPLACE FUNCTION compat.pkg_reset() RETURNS void LANGUAGE plpgsql AS $$
BEGIN
  PERFORM compat.autonomous(format('DELETE FROM compat.pkg_state WHERE pid = %s', pg_backend_pid()));
END;
$$;

-- RAISE_APPLICATION_ERROR: the Oracle code travels in HINT.
CREATE OR REPLACE FUNCTION compat.raise_app_error(code numeric, msg text) RETURNS void
LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION USING MESSAGE = COALESCE(msg, ''), ERRCODE = 'P0001', HINT = 'ora:' || code::int;
END;
$$;
"""
