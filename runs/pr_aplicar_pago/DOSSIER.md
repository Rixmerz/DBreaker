# Dossier: pr_aplicar_pago

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_aplicar_pago(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo_final OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE cuentas (
  id NUMBER(10,0) NOT NULL,
  cliente_id NUMBER(10,0) NOT NULL,
  tipo VARCHAR2(10) NOT NULL,
  estado VARCHAR2(10) NOT NULL,
  saldo_deuda NUMBER(14,2) NOT NULL,
  saldo_favor NUMBER(14,2) NOT NULL,
  fecha_ultimo_pago DATE,
  PRIMARY KEY (id)
)

TABLE movimientos (
  id NUMBER(12,0) NOT NULL,
  cuenta_id NUMBER(10,0) NOT NULL,
  tipo VARCHAR2(12) NOT NULL,
  monto NUMBER(14,2) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_movimientos

## Corpus: 235 observations, 4 distinct paths according to the trace

| path | observations |
| --- | --- |
| 10ae09e399a4 | 179 |
| 5dc3f54e8c9f | 31 |
| a47c6bdcca27 | 13 |
| 98f2bfc0338f | 12 |

## Representative sample

### Observation 3ebe5f1a (traffic, path 10ae09e399a4)
- clock (SYSDATE): 2026-01-05 09:20:09; sequences start at: seq_movimientos=10000
- call: pr_aplicar_pago(p_cuenta_id=126, p_monto=1000)
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=13060350, saldo_favor=0, fecha_ultimo_pago=2025-12-25
    id=103, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=102874350, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1131000, saldo_favor=0, fecha_ultimo_pago=2025-11-02
    id=106, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2803000, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2188000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1450000, saldo_favor=0, fecha_ultimo_pago=2026-01-04
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=715350, saldo_favor=0, fecha_ultimo_pago=2025-10-29
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=0, fecha_ultimo_pago=2025-11-09
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5273000, saldo_favor=0, fecha_ultimo_pago=2025-11-22
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=54552000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=59947000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3589000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2107000, saldo_favor=0, fecha_ultimo_pago=2025-11-14
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3373000, saldo_favor=0, fecha_ultimo_pago=2025-11-18
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2962350, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3321000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='AL_DIA', saldo_deuda=230990, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4388000, saldo_favor=6350, fecha_ultimo_pago=2025-11-12
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=613000, saldo_favor=0, fecha_ultimo_pago=2025-12-02
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7053000, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2473990, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-03
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
    id=129, cliente_id=10, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=118768000, saldo_favor=0, fecha_ultimo_pago=2025-12-28
    id=130, cliente_id=10, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=7314990, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=131, cliente_id=11, tipo='TARJETA', estado='AL_DIA', saldo_deuda=979000, saldo_favor=34990, fecha_ultimo_pago=2025-12-11
    id=132, cliente_id=12, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=45369000, saldo_favor=0, fecha_ultimo_pago=2025-11-12
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3580350, saldo_favor=0, fecha_ultimo_pago=2025-12-24
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-12-17
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=538990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3826000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2119990, saldo_favor=0, fecha_ultimo_pago=2025-12-14
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=0, fecha_ultimo_pago=2025-12-12
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2595350, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=41444000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1780990, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=0, fecha_ultimo_pago=2025-10-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=6935000, saldo_favor=0, fecha_ultimo_pago=2025-11-05
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[126] rows=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 1000, 'AL_DIA', 126] rows=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[126, 1000] rows=1
- result: p_saldo_final=0
- state changes: UPDATE cuentas [126] saldo_favor=1000, fecha_ultimo_pago=2026-01-05; INSERT movimientos id=10000, cuenta_id=126, tipo='PAGO', monto=1000, fecha=2026-01-05 09:20:09

### Observation c38b4ab3 (traffic, path 10ae09e399a4)
- clock (SYSDATE): 2026-02-04 11:48:32; sequences start at: seq_movimientos=246000
- call: pr_aplicar_pago(p_cuenta_id=137, p_monto=1000)
- prior state `cuentas` (49 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3437000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=10297101.84, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2348143.36, saldo_favor=0, fecha_ultimo_pago=2026-01-15
    id=107, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2233683.13, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1234127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000, fecha_ultimo_pago=2026-01-27
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-03
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-01-19
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5733435.68, saldo_favor=0, fecha_ultimo_pago=2026-01-20
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=46763613.99, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=40788435, saldo_favor=0, fecha_ultimo_pago=2026-01-16
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2356376, saldo_favor=0, fecha_ultimo_pago=2026-02-02
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-27
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
    id=120, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3326000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=235990, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=79350, fecha_ultimo_pago=2026-02-02
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-01-20
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7058000, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='MOROSA', saldo_deuda=1794122, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=37000, fecha_ultimo_pago=2026-01-27
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=8201441.24, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2519235, saldo_favor=0, fecha_ultimo_pago=2026-01-07
    id=129, cliente_id=10, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=119467891.78, saldo_favor=0, fecha_ultimo_pago=2025-12-28
    id=130, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7598136.21, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=23809514.77, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1340707, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=543990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2747306.69, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5019434.41, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41449000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5225424.05, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1707198, saldo_favor=0, fecha_ultimo_pago=2026-02-04
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1768962, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6010350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[137] rows=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 1000, 'AL_DIA', 137] rows=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[137, 1000] rows=1
- result: p_saldo_final=0
- state changes: UPDATE cuentas [137] saldo_favor=1000, fecha_ultimo_pago=2026-02-04; INSERT movimientos id=246000, cuenta_id=137, tipo='PAGO', monto=1000, fecha=2026-02-04 11:48:32

### Observation 179e5b1d (traffic, path 10ae09e399a4)
- clock (SYSDATE): 2026-03-06 13:25:46; sequences start at: seq_movimientos=482000
- call: pr_aplicar_pago(p_cuenta_id=126, p_monto=1000)
- prior state `cuentas` (49 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=2090935, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=29000, fecha_ultimo_pago=2026-02-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2189018.5, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=11000, fecha_ultimo_pago=2026-03-03
    id=108, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1239127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-02-28
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-03-05
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=45000, fecha_ultimo_pago=2026-03-05
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5511328.64, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=28462199.37, saldo_favor=0, fecha_ultimo_pago=2026-02-24
    id=115, cliente_id=5, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=9109250, fecha_ultimo_pago=2026-03-03
    id=116, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=38000, fecha_ultimo_pago=2026-03-02
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-03-04
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-12
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=181247.87, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=80350, fecha_ultimo_pago=2026-02-14
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-01-20
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7222581.38, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-11
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=57000, fecha_ultimo_pago=2026-02-23
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5825376.24, saldo_favor=0, fecha_ultimo_pago=2026-02-28
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=13000, fecha_ultimo_pago=2026-02-14
    id=129, cliente_id=10, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=88579288.78, saldo_favor=0, fecha_ultimo_pago=2026-02-05
    id=130, cliente_id=10, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=49000, fecha_ultimo_pago=2026-02-21
    id=132, cliente_id=12, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-21
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1297644, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=32000, fecha_ultimo_pago=2026-03-05
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-04
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='MOROSA', saldo_deuda=1733165.2, saldo_favor=0, fecha_ultimo_pago=2026-03-04
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1277849.31, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=2350, fecha_ultimo_pago=2026-02-26
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=71000, fecha_ultimo_pago=2026-02-19
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5137923.82, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41817766.79, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2312099.05, saldo_favor=0, fecha_ultimo_pago=2026-02-26
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1609542.85, saldo_favor=0, fecha_ultimo_pago=2026-02-06
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1362803.46, saldo_favor=0, fecha_ultimo_pago=2026-03-06
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4407945.19, saldo_favor=0, fecha_ultimo_pago=2026-03-06
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[126] rows=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 58000, 'AL_DIA', 126] rows=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[126, 1000] rows=1
- result: p_saldo_final=0
- state changes: UPDATE cuentas [126] saldo_favor=58000, fecha_ultimo_pago=2026-03-06; INSERT movimientos id=482000, cuenta_id=126, tipo='PAGO', monto=1000, fecha=2026-03-06 13:25:46

### Observation a13d1886 (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-01-05 11:06:23; sequences start at: seq_movimientos=12000
- call: pr_aplicar_pago(p_cuenta_id=138, p_monto=0)
- executed SQL: (none)
- result: ERROR -20003: Monto invalido
- state changes: (no changes)

### Observation a077cb32 (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-02-03 09:19:40; sequences start at: seq_movimientos=235000
- call: pr_aplicar_pago(p_cuenta_id=115, p_monto=0)
- executed SQL: (none)
- result: ERROR -20003: Monto invalido
- state changes: (no changes)

### Observation ec87a79f (traffic, path 5dc3f54e8c9f)
- clock (SYSDATE): 2026-02-24 09:00:05; sequences start at: seq_movimientos=397000
- call: pr_aplicar_pago(p_cuenta_id=118, p_monto=-100)
- executed SQL: (none)
- result: ERROR -20003: Monto invalido
- state changes: (no changes)

### Observation bce692bc (traffic, path a47c6bdcca27)
- clock (SYSDATE): 2026-01-06 09:40:37; sequences start at: seq_movimientos=19000
- call: pr_aplicar_pago(p_cuenta_id=104, p_monto=111492)
- prior state `cuentas` (1 of 51 rows):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[104] rows=1
- result: ERROR -20002: Cuenta bloqueada
- state changes: (no changes)

### Observation 0555905e (traffic, path a47c6bdcca27)
- clock (SYSDATE): 2026-01-26 09:45:27; sequences start at: seq_movimientos=172000
- call: pr_aplicar_pago(p_cuenta_id=133, p_monto=16925294)
- prior state `cuentas` (1 of 51 rows):
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[133] rows=1
- result: ERROR -20002: Cuenta bloqueada
- state changes: (no changes)

### Observation 2f0a0d7f (traffic, path a47c6bdcca27)
- clock (SYSDATE): 2026-02-16 13:08:43; sequences start at: seq_movimientos=338000
- call: pr_aplicar_pago(p_cuenta_id=133, p_monto=30105136)
- prior state `cuentas` (1 of 51 rows):
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[133] rows=1
- result: ERROR -20002: Cuenta bloqueada
- state changes: (no changes)

### Observation 4c9c2350 (traffic, path 98f2bfc0338f)
- clock (SYSDATE): 2026-01-14 09:06:23; sequences start at: seq_movimientos=82000
- call: pr_aplicar_pago(p_cuenta_id=926, p_monto=1626000)
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[926] rows=0
- result: ERROR -20001: Cuenta 926 no existe
- state changes: (no changes)

### Observation 3dfb897c (traffic, path 98f2bfc0338f)
- clock (SYSDATE): 2026-02-19 13:15:35; sequences start at: seq_movimientos=365000
- call: pr_aplicar_pago(p_cuenta_id=952, p_monto=2352281)
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[952] rows=0
- result: ERROR -20001: Cuenta 952 no existe
- state changes: (no changes)

### Observation 580e2ce7 (traffic, path 98f2bfc0338f)
- clock (SYSDATE): 2026-03-17 13:57:20; sequences start at: seq_movimientos=563000
- call: pr_aplicar_pago(p_cuenta_id=904, p_monto=1552280.85)
- executed SQL (10046 trace):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[904] rows=0
- result: ERROR -20001: Cuenta 904 no existe
- state changes: (no changes)


## Handler language (IR)

Write ONE Python function `handler(db, <IN parameters in order>)` in a restricted
subset. Numeric literals are exact Decimals. NULL is `None`.

Allowed statements: assignment to a simple name, `+=` `-=` `*=`, `if/elif/else`,
`for r in db.select_all(...)`, `for i in range(N)` (N literal <= 1000; for bounded loops,
with `break`), `break`, `continue`, `pass`, `return {...}`,
and as a standalone statement: `db.insert/update/delete/autonomous_insert(...)` or `fail(...)`.
No imports, no while, no helper functions, no lists/dicts except the literals
for where/values/order_by and the return dict.

Data API (`db`):
- `db.select_one("table", where={...})` -> row or None (more than 1 row = error -1422)
- `db.select_all("table", where={...}, order_by=["col", "-col_desc"])` -> list of rows
- `db.count("table", where={...})`, `db.sum("table", "col", where={...})` (None if there are no rows)
- `db.insert("table", {"col": value, ...})`
- `db.update("table", where={...}, values={"col": value, "col2": db.col("col2") + x})` -> rows
- `db.delete("table", where={...})` -> rows
- `db.autonomous_insert("table", {...})` -> INSERT in an autonomous transaction (PRAGMA
  AUTONOMOUS_TRANSACTION): stays committed even if the call later ends in an error
- Trigger effects are part of the call's behavior: model them as ordinary
  writes inside the handler.
- `db.nextval("sequence")`, `db.sysdate()` (current system date-time = SYSDATE)
- rows: attribute access `row.column` (read-only)
- where: `{"col": v}` equality; suffixes `__lt __le __gt __ge __ne __in __isnull`.
  Comparing with NULL is never true (SQL semantics).

Functions: `fail(code, message)` (= RAISE_APPLICATION_ERROR / ORA error; Oracle errors
are expressed with their negative code, e.g. fail(-1403, "no data found")),
`rnd(x, n)` (Oracle ROUND, half away from zero), `trunc(x, n)`, `nvl(a, b)`,
`trunc_date(d)`, `last_day(d)`, `add_days(d, n)`, `add_months(d, n)`,
`days_between(a, b)` (a - b in days), `hour(d)` (0-23), `iso_dow(d)` (1=Monday..7=Sunday),
`length(s)` (LENGTH: '' and NULL -> NULL), `substr(s, start, n)` (Oracle SUBSTR), `to_char(x)` (Oracle implicit
number->text conversion, e.g. 0.5 -> '.5'), `abs`, `min`, `max`. Concatenate text with `+` or f-strings
(numbers inside text always with to_char).

Storage semantics: when writing to a NUMBER(p,s) column the value is rounded
to s decimals; a VARCHAR2(n) value that is too long raises -12899; NOT NULL raises -1400; a duplicate PK raises -1.
If the call ends in an error, its changes are rolled back (sequences are not).

Return: `return {"p_out": value, ...}` with the OUT parameters; for functions the key
is `"return"`. Example:

```python
def handler(db, p_id, p_monto):
    c = db.select_one("cuentas", where={"id": p_id})
    if c is None:
        fail(-20001, "No existe " + to_char(p_id))
    db.update("cuentas", where={"id": p_id}, values={"saldo": db.col("saldo") - p_monto})
    return {"p_saldo": rnd(c.saldo - p_monto, 2)}
```
