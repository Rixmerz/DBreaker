-- Lab v4: customer statements (joins, GROUP BY, text formatting, TIMESTAMP and CLOB columns).
CREATE TABLE reports (
  id          NUMBER(12)   PRIMARY KEY,
  customer_id  NUMBER(10)   NOT NULL,
  generated    TIMESTAMP    NOT NULL,
  category   VARCHAR2(20) NOT NULL,
  body       CLOB         NOT NULL
);
CREATE SEQUENCE seq_reports START WITH 1 NOCACHE;
