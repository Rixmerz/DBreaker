-- Legacy PostgreSQL lab (source engine): a small sales system.
CREATE SCHEMA IF NOT EXISTS sales;
SET search_path = sales;

CREATE TABLE customers (
  id              integer       PRIMARY KEY,
  name          varchar(80)   NOT NULL,
  credit_limit  numeric(14,2) NOT NULL,
  debt           numeric(14,2) NOT NULL
);

CREATE TABLE products (
  id       integer       PRIMARY KEY,
  name   varchar(80)   NOT NULL,
  price   numeric(12,2) NOT NULL,
  stock    integer       NOT NULL,
  active   varchar(1)    NOT NULL
);

CREATE TABLE discounts (
  qty_from  integer      PRIMARY KEY,
  pct             numeric(5,4) NOT NULL
);

CREATE TABLE sales (
  id           integer       PRIMARY KEY,
  customer_id   integer       NOT NULL,
  product_id  integer       NOT NULL,
  quantity     integer       NOT NULL,
  total        numeric(14,2) NOT NULL
);

CREATE SEQUENCE seq_sales START 1;

INSERT INTO discounts VALUES (1, 0), (10, 0.0500), (50, 0.1200), (200, 0.1800);
INSERT INTO customers
SELECT g, 'Customer ' || g, (ARRAY[200000, 500000, 1000000, 3000000])[1 + g % 4], (g * 37919) % 400000
  FROM generate_series(1, 30) g;
INSERT INTO products
SELECT g, 'Product ' || g, round((1990 + (g * 7919) % 48000)::numeric, 2), (g * 13) % 120,
       CASE WHEN g % 11 = 0 THEN 'N' ELSE 'Y' END
  FROM generate_series(1, 40) g;
