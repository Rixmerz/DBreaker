-- Lab v3: teller withdrawals with per-session package state.

CREATE TABLE withdrawals (
  id         NUMBER(12)   PRIMARY KEY,
  account_id  NUMBER(10)   NOT NULL,
  amount      NUMBER(14,2) NOT NULL,
  charge      NUMBER(14,2) NOT NULL,
  event_date      DATE         NOT NULL
);

CREATE SEQUENCE seq_withdrawals START WITH 1 NOCACHE;
