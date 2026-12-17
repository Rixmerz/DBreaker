-- Legacy SQL Server lab (source engine): warehouse stock transfers.
CREATE TABLE dbo.capacidades (
  bodega        int NOT NULL PRIMARY KEY,
  max_unidades  int NOT NULL
);
CREATE TABLE dbo.stock (
  bodega    int NOT NULL,
  producto  int NOT NULL,
  cantidad  int NOT NULL,
  CONSTRAINT pk_stock PRIMARY KEY (bodega, producto)
);
CREATE TABLE dbo.traslados (
  id        int          NOT NULL PRIMARY KEY,
  origen    int          NOT NULL,
  destino   int          NOT NULL,
  producto  int          NOT NULL,
  cantidad  int          NOT NULL,
  urgente   varchar(1)   NOT NULL
);
CREATE SEQUENCE dbo.seq_traslados START WITH 1;
INSERT INTO dbo.capacidades VALUES (1, 5000), (2, 1200), (3, 800), (4, 300);
INSERT INTO dbo.stock (bodega, producto, cantidad)
SELECT b.n, p.n, (b.n * 37 + p.n * 11) % 180
  FROM (VALUES (1), (2), (3), (4)) b(n) CROSS JOIN (VALUES (1),(2),(3),(4),(5),(6),(7),(8)) p(n)
 WHERE (b.n + p.n) % 5 <> 0;
