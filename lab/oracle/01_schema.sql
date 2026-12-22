-- Business schema of the lab (loan portfolio).
-- Installed in the controlled clone; the framework discovers it via the data dictionary.

CREATE TABLE customers (
  id        NUMBER(10)    PRIMARY KEY,
  name    VARCHAR2(100) NOT NULL,
  segment  VARCHAR2(10)  NOT NULL
);

CREATE TABLE accounts (
  id                 NUMBER(10)   PRIMARY KEY,
  customer_id         NUMBER(10)   NOT NULL REFERENCES customers (id),
  kind               VARCHAR2(10) NOT NULL,
  status             VARCHAR2(10) NOT NULL,
  debt_balance        NUMBER(14,2) NOT NULL,
  credit_balance        NUMBER(14,2) NOT NULL,
  last_payment_date  DATE
);

CREATE TABLE tbl_rates (
  kind        VARCHAR2(10) NOT NULL,
  amount_min   NUMBER(14,2) NOT NULL,
  amount_max   NUMBER(14,2) NOT NULL,
  annual_rate  NUMBER(6,4)  NOT NULL,
  CONSTRAINT pk_tbl_rates PRIMARY KEY (kind, amount_min)
);

CREATE TABLE movements (
  id         NUMBER(12)   PRIMARY KEY,
  account_id  NUMBER(10)   NOT NULL,
  kind       VARCHAR2(12) NOT NULL,
  amount      NUMBER(14,2) NOT NULL,
  event_date      DATE         NOT NULL
);

CREATE TABLE alerts (
  id         NUMBER(12)    PRIMARY KEY,
  account_id  NUMBER(10)    NOT NULL,
  reason     VARCHAR2(200) NOT NULL,
  event_date      DATE          NOT NULL
);

CREATE SEQUENCE seq_movements START WITH 1000 NOCACHE;
CREATE SEQUENCE seq_alerts     START WITH 1    NOCACHE;
