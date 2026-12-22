-- Lab v2: transfers, bracketed fees, holidays, trigger-based auditing
-- and an attempt log written in an autonomous transaction.

CREATE TABLE holidays (
  event_date   DATE         PRIMARY KEY,
  name  VARCHAR2(60) NOT NULL
);

CREATE TABLE tbl_fees (
  segment     VARCHAR2(10) NOT NULL,
  amount_from  NUMBER(14,2) NOT NULL,
  pct          NUMBER(6,4)  NOT NULL,
  min_fee       NUMBER(14,2) NOT NULL,
  max_fee       NUMBER(14,2) NOT NULL,
  CONSTRAINT pk_tbl_fees PRIMARY KEY (segment, amount_from)
);

CREATE TABLE transfers (
  id           NUMBER(12)   PRIMARY KEY,
  origin       NUMBER(10)   NOT NULL,
  destination      NUMBER(10)   NOT NULL,
  amount        NUMBER(14,2) NOT NULL,
  fee     NUMBER(14,2) NOT NULL,
  value_date  DATE         NOT NULL,
  created       DATE         NOT NULL,
  status       VARCHAR2(10) NOT NULL
);

CREATE TABLE audit_log (
  id          NUMBER(12)    PRIMARY KEY,
  entity     VARCHAR2(20)  NOT NULL,
  entity_id  NUMBER(12)    NOT NULL,
  detail     VARCHAR2(200) NOT NULL,
  event_date       DATE          NOT NULL
);

CREATE TABLE attempt_log (
  id         NUMBER(12)    PRIMARY KEY,
  ref_id     NUMBER(12),
  outcome  VARCHAR2(20)  NOT NULL,
  detail    VARCHAR2(200),
  event_date      DATE          NOT NULL
);

CREATE SEQUENCE seq_transfer   START WITH 1 NOCACHE;
CREATE SEQUENCE seq_audit  START WITH 1 NOCACHE;
CREATE SEQUENCE seq_attempts   START WITH 1 NOCACHE;
