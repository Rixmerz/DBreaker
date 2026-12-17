-- Lab v2: transfers, bracketed fees, holidays, trigger-based auditing
-- and an attempt log written in an autonomous transaction.

CREATE TABLE feriados (
  fecha   DATE         PRIMARY KEY,
  nombre  VARCHAR2(60) NOT NULL
);

CREATE TABLE tbl_comisiones (
  segmento     VARCHAR2(10) NOT NULL,
  monto_desde  NUMBER(14,2) NOT NULL,
  pct          NUMBER(6,4)  NOT NULL,
  minimo       NUMBER(14,2) NOT NULL,
  maximo       NUMBER(14,2) NOT NULL,
  CONSTRAINT pk_tbl_comisiones PRIMARY KEY (segmento, monto_desde)
);

CREATE TABLE transferencias (
  id           NUMBER(12)   PRIMARY KEY,
  origen       NUMBER(10)   NOT NULL,
  destino      NUMBER(10)   NOT NULL,
  monto        NUMBER(14,2) NOT NULL,
  comision     NUMBER(14,2) NOT NULL,
  fecha_valor  DATE         NOT NULL,
  creada       DATE         NOT NULL,
  estado       VARCHAR2(10) NOT NULL
);

CREATE TABLE auditoria (
  id          NUMBER(12)    PRIMARY KEY,
  entidad     VARCHAR2(20)  NOT NULL,
  entidad_id  NUMBER(12)    NOT NULL,
  detalle     VARCHAR2(200) NOT NULL,
  fecha       DATE          NOT NULL
);

CREATE TABLE bitacora_intentos (
  id         NUMBER(12)    PRIMARY KEY,
  ref_id     NUMBER(12),
  resultado  VARCHAR2(20)  NOT NULL,
  detalle    VARCHAR2(200),
  fecha      DATE          NOT NULL
);

CREATE SEQUENCE seq_transfer   START WITH 1 NOCACHE;
CREATE SEQUENCE seq_auditoria  START WITH 1 NOCACHE;
CREATE SEQUENCE seq_bitacora   START WITH 1 NOCACHE;
