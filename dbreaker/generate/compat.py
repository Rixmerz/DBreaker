"""Capa de compatibilidad en PostgreSQL: semántica Oracle que el IR asume."""

COMPAT_SQL = r"""
CREATE SCHEMA IF NOT EXISTS compat;

-- SYSDATE controlable: el verificador fija dbreaker.fixed_date (igual que FIXED_DATE en Oracle).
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

-- División NUMBER de Oracle: 38 dígitos significativos (PostgreSQL da ~16 decimales).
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

-- Conversión implícita NUMBER -> VARCHAR2 de Oracle: '.5', '100', '-.25'.
CREATE OR REPLACE FUNCTION compat.to_char(x numeric) RETURNS text LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN x IS NULL THEN NULL
              WHEN x = 0 THEN '0'
              ELSE regexp_replace(trim_scale(x)::text, '^(-?)0\.', '\1.') END
$$;
CREATE OR REPLACE FUNCTION compat.to_char(x text) RETURNS text LANGUAGE sql IMMUTABLE AS $$
  SELECT x
$$;

-- SUBSTR de Oracle (1-based, 0 = 1, negativo desde el final, '' = NULL).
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

-- PRAGMA AUTONOMOUS_TRANSACTION: ejecuta y confirma en otra sesión vía dblink.
CREATE EXTENSION IF NOT EXISTS dblink;
CREATE OR REPLACE FUNCTION compat.autonomous(sql text) RETURNS void
LANGUAGE plpgsql SET search_path = public, pg_catalog AS $$
DECLARE dsn text := current_setting('dbreaker.autonomous_dsn', true);
BEGIN
  IF dsn IS NULL OR dsn = '' THEN
    RAISE EXCEPTION 'compat.autonomous: configure dbreaker.autonomous_dsn (cadena de conexión dblink)';
  END IF;
  PERFORM dblink_exec(dsn, sql);
END;
$$;

-- LEAST/GREATEST de Oracle: NULL si algún argumento es NULL (los de PostgreSQL lo ignoran).
CREATE OR REPLACE FUNCTION compat.least(VARIADIC a anycompatiblearray) RETURNS anycompatible
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN array_position(a, NULL) IS NOT NULL THEN NULL ELSE (SELECT min(x) FROM unnest(a) x) END
$$;
CREATE OR REPLACE FUNCTION compat.greatest(VARIADIC a anycompatiblearray) RETURNS anycompatible
LANGUAGE sql IMMUTABLE AS $$
  SELECT CASE WHEN array_position(a, NULL) IS NOT NULL THEN NULL ELSE (SELECT max(x) FROM unnest(a) x) END
$$;

-- RAISE_APPLICATION_ERROR: el código Oracle viaja en HINT.
CREATE OR REPLACE FUNCTION compat.raise_app_error(code numeric, msg text) RETURNS void
LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION USING MESSAGE = COALESCE(msg, ''), ERRCODE = 'P0001', HINT = 'ora:' || code::int;
END;
$$;
"""
