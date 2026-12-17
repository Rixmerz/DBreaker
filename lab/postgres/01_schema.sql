-- Legacy PostgreSQL lab (source engine): a small sales system.
CREATE SCHEMA IF NOT EXISTS ventas;
SET search_path = ventas;

CREATE TABLE clientes (
  id              integer       PRIMARY KEY,
  nombre          varchar(80)   NOT NULL,
  limite_credito  numeric(14,2) NOT NULL,
  deuda           numeric(14,2) NOT NULL
);

CREATE TABLE productos (
  id       integer       PRIMARY KEY,
  nombre   varchar(80)   NOT NULL,
  precio   numeric(12,2) NOT NULL,
  stock    integer       NOT NULL,
  activo   varchar(1)    NOT NULL
);

CREATE TABLE descuentos (
  cantidad_desde  integer      PRIMARY KEY,
  pct             numeric(5,4) NOT NULL
);

CREATE TABLE ventas (
  id           integer       PRIMARY KEY,
  cliente_id   integer       NOT NULL,
  producto_id  integer       NOT NULL,
  cantidad     integer       NOT NULL,
  total        numeric(14,2) NOT NULL
);

CREATE SEQUENCE seq_ventas START 1;

INSERT INTO descuentos VALUES (1, 0), (10, 0.0500), (50, 0.1200), (200, 0.1800);
INSERT INTO clientes
SELECT g, 'Cliente ' || g, (ARRAY[200000, 500000, 1000000, 3000000])[1 + g % 4], (g * 37919) % 400000
  FROM generate_series(1, 30) g;
INSERT INTO productos
SELECT g, 'Producto ' || g, round((1990 + (g * 7919) % 48000)::numeric, 2), (g * 13) % 120,
       CASE WHEN g % 11 = 0 THEN 'N' ELSE 'S' END
  FROM generate_series(1, 40) g;
