-- Legacy SQL Server lab (source engine): warehouse stock transfers.
CREATE TABLE dbo.capacities (
  warehouse        int NOT NULL PRIMARY KEY,
  max_units  int NOT NULL
);
CREATE TABLE dbo.stock (
  warehouse    int NOT NULL,
  product  int NOT NULL,
  quantity  int NOT NULL,
  CONSTRAINT pk_stock PRIMARY KEY (warehouse, product)
);
CREATE TABLE dbo.stock_transfers (
  id        int          NOT NULL PRIMARY KEY,
  origin    int          NOT NULL,
  destination   int          NOT NULL,
  product  int          NOT NULL,
  quantity  int          NOT NULL,
  urgent   varchar(1)   NOT NULL
);
CREATE SEQUENCE dbo.seq_stock_transfers START WITH 1;
INSERT INTO dbo.capacities VALUES (1, 5000), (2, 1200), (3, 800), (4, 300);
INSERT INTO dbo.stock (warehouse, product, quantity)
SELECT b.n, p.n, (b.n * 37 + p.n * 11) % 180
  FROM (VALUES (1), (2), (3), (4)) b(n) CROSS JOIN (VALUES (1),(2),(3),(4),(5),(6),(7),(8)) p(n)
 WHERE (b.n + p.n) % 5 <> 0;
