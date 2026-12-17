-- Lab v3: teller withdrawals with per-session package state.

CREATE TABLE retiros (
  id         NUMBER(12)   PRIMARY KEY,
  cuenta_id  NUMBER(10)   NOT NULL,
  monto      NUMBER(14,2) NOT NULL,
  cargo      NUMBER(14,2) NOT NULL,
  fecha      DATE         NOT NULL
);

CREATE SEQUENCE seq_retiros START WITH 1 NOCACHE;
