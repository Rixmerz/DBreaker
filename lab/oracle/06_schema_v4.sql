-- Lab v4: customer statements (joins, GROUP BY, text formatting, TIMESTAMP and CLOB columns).
CREATE TABLE reportes (
  id          NUMBER(12)   PRIMARY KEY,
  cliente_id  NUMBER(10)   NOT NULL,
  generado    TIMESTAMP    NOT NULL,
  categoria   VARCHAR2(20) NOT NULL,
  texto       CLOB         NOT NULL
);
CREATE SEQUENCE seq_reportes START WITH 1 NOCACHE;
