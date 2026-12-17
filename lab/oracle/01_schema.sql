-- Esquema de negocio del laboratorio (cartera de créditos).
-- Se instala en el clon controlado; el framework lo descubre por diccionario.

CREATE TABLE clientes (
  id        NUMBER(10)    PRIMARY KEY,
  nombre    VARCHAR2(100) NOT NULL,
  segmento  VARCHAR2(10)  NOT NULL
);

CREATE TABLE cuentas (
  id                 NUMBER(10)   PRIMARY KEY,
  cliente_id         NUMBER(10)   NOT NULL REFERENCES clientes (id),
  tipo               VARCHAR2(10) NOT NULL,
  estado             VARCHAR2(10) NOT NULL,
  saldo_deuda        NUMBER(14,2) NOT NULL,
  saldo_favor        NUMBER(14,2) NOT NULL,
  fecha_ultimo_pago  DATE
);

CREATE TABLE tbl_tasas (
  tipo        VARCHAR2(10) NOT NULL,
  monto_min   NUMBER(14,2) NOT NULL,
  monto_max   NUMBER(14,2) NOT NULL,
  tasa_anual  NUMBER(6,4)  NOT NULL,
  CONSTRAINT pk_tbl_tasas PRIMARY KEY (tipo, monto_min)
);

CREATE TABLE movimientos (
  id         NUMBER(12)   PRIMARY KEY,
  cuenta_id  NUMBER(10)   NOT NULL,
  tipo       VARCHAR2(12) NOT NULL,
  monto      NUMBER(14,2) NOT NULL,
  fecha      DATE         NOT NULL
);

CREATE TABLE alertas (
  id         NUMBER(12)    PRIMARY KEY,
  cuenta_id  NUMBER(10)    NOT NULL,
  motivo     VARCHAR2(200) NOT NULL,
  fecha      DATE          NOT NULL
);

CREATE SEQUENCE seq_movimientos START WITH 1000 NOCACHE;
CREATE SEQUENCE seq_alertas     START WITH 1    NOCACHE;
