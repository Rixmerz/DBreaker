# Dossier: pr_evaluar_mora

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE pr_evaluar_mora(p_marcadas OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE alertas (
  id NUMBER(12,0) NOT NULL,
  cuenta_id NUMBER(10,0) NOT NULL,
  motivo VARCHAR2(200) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)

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
Sequences: seq_alertas, seq_movimientos

## Corpus: 82 observations, 5 distinct paths according to the trace

| path | observations |
| --- | --- |
| 78c332e7cd8f | 65 |
| a3156fa4d901 | 10 |
| 6bedc3b1490b | 4 |
| f95cf1e0f35b | 2 |
| 5a101bbb902a | 1 |

## Representative sample

### Observation 738c62fb (traffic, path 78c332e7cd8f)
- clock (SYSDATE): 2026-01-06 23:30:00; sequences start at: seq_alertas=27000, seq_movimientos=27000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=13060350, saldo_favor=0, fecha_ultimo_pago=2025-12-25
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=102874350, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1131000, saldo_favor=0, fecha_ultimo_pago=2025-11-02
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2803000, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=2228683.13, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1450000, saldo_favor=0, fecha_ultimo_pago=2026-01-04
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-06
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=0, fecha_ultimo_pago=2025-11-09
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5392222.53, saldo_favor=0, fecha_ultimo_pago=2025-11-22
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=54552000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=59947000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3589000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=117, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2107000, saldo_favor=0, fecha_ultimo_pago=2025-11-14
    id=118, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3373000, saldo_favor=0, fecha_ultimo_pago=2025-11-18
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2962350, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=120, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3321000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=230990, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=122, cliente_id=8, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4388000, saldo_favor=6350, fecha_ultimo_pago=2025-11-12
    id=123, cliente_id=9, tipo='TARJETA', estado='MOROSA', saldo_deuda=613000, saldo_favor=0, fecha_ultimo_pago=2025-12-02
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7053000, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='MOROSA', saldo_deuda=2473990, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-01-05
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
    id=129, cliente_id=10, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=118768000, saldo_favor=0, fecha_ultimo_pago=2025-12-28
    id=130, cliente_id=10, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=7314990, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=131, cliente_id=11, tipo='TARJETA', estado='AL_DIA', saldo_deuda=979000, saldo_favor=34990, fecha_ultimo_pago=2025-12-11
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=45369000, saldo_favor=0, fecha_ultimo_pago=2025-11-12
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3580350, saldo_favor=0, fecha_ultimo_pago=2025-12-24
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-12-17
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=538990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3826000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2119990, saldo_favor=0, fecha_ultimo_pago=2025-12-14
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=0, fecha_ultimo_pago=2025-12-12
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2595350, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41444000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='MOROSA', saldo_deuda=1780990, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4444350, saldo_favor=0, fecha_ultimo_pago=2025-10-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6935000, saldo_favor=0, fecha_ultimo_pago=2025-11-05
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=42
- result: p_marcadas=0
- state changes: (no changes)

### Observation d3e60473 (traffic, path 78c332e7cd8f)
- clock (SYSDATE): 2026-02-04 23:30:00; sequences start at: seq_alertas=252000, seq_movimientos=252000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3437000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=10363475.24, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=103782201.01, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2452067.69, saldo_favor=0, fecha_ultimo_pago=2026-01-15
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
    id=131, cliente_id=11, tipo='TARJETA', estado='MOROSA', saldo_deuda=831443, saldo_favor=34990, fecha_ultimo_pago=2026-01-17
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=23809514.77, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1340707, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=543990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-04
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2747306.69, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5019434.41, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41449000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3744205.05, saldo_favor=0, fecha_ultimo_pago=2026-02-04
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1707198, saldo_favor=0, fecha_ultimo_pago=2026-02-04
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1768962, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6010350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=32
- result: p_marcadas=0
- state changes: (no changes)

### Observation 93ea4709 (traffic, path 78c332e7cd8f)
- clock (SYSDATE): 2026-03-04 23:30:00; sequences start at: seq_alertas=468000, seq_movimientos=468000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=2090935, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=29000, fecha_ultimo_pago=2026-02-25
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=83405683.01, saldo_favor=35000, fecha_ultimo_pago=2026-02-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2189018.5, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=11000, fecha_ultimo_pago=2026-03-03
    id=108, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1239127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-02-28
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-03
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-01-19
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
    id=131, cliente_id=11, tipo='TARJETA', estado='MOROSA', saldo_deuda=836443, saldo_favor=34990, fecha_ultimo_pago=2026-01-17
    id=132, cliente_id=12, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-21
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1297644, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=31000, fecha_ultimo_pago=2026-02-13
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
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1614177.46, saldo_favor=0, fecha_ultimo_pago=2026-02-16
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5236563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=20
- result: p_marcadas=0
- state changes: (no changes)

### Observation 8b3d0687 (traffic, path a3156fa4d901)
- clock (SYSDATE): 2026-01-05 23:30:00; sequences start at: seq_alertas=18000, seq_movimientos=18000
- call: pr_evaluar_mora()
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
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-01-05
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
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=43
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[103] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[103, 30] rows=1
    4. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[105] rows=1
    5. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[105, 30] rows=1
    6. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[106] rows=1
    7. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[106, 30] rows=1
    8. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[109] rows=1
    9. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[109, 30] rows=1
    10. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[112] rows=1
    11. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[112, 30] rows=1
    12. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[114] rows=1
    13. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[114, 30] rows=1
    14. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[117] rows=1
    ... (31 more executions)
- result: p_marcadas=22
- state changes: INSERT alertas id=18000, cuenta_id=103, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18001, cuenta_id=105, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18002, cuenta_id=106, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18003, cuenta_id=109, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18004, cuenta_id=112, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18005, cuenta_id=114, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18006, cuenta_id=117, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18007, cuenta_id=118, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18008, cuenta_id=120, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18009, cuenta_id=121, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18010, cuenta_id=122, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18011, cuenta_id=123, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18012, cuenta_id=125, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18013, cuenta_id=132, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18014, cuenta_id=136, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18015, cuenta_id=142, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18016, cuenta_id=144, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18017, cuenta_id=145, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18018, cuenta_id=146, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18019, cuenta_id=147, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18020, cuenta_id=149, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; INSERT alertas id=18021, cuenta_id=150, motivo='Mora sobre 30 dias', fecha=2026-01-05 23:30:00; UPDATE cuentas [103] estado='MOROSA'; UPDATE cuentas [105] estado='MOROSA'; UPDATE cuentas [106] estado='MOROSA'; UPDATE cuentas [109] estado='MOROSA'; UPDATE cuentas [112] estado='MOROSA'; UPDATE cuentas [114] estado='MOROSA'; UPDATE cuentas [117] estado='MOROSA'; UPDATE cuentas [118] estado='MOROSA'; UPDATE cuentas [120] estado='MOROSA'; UPDATE cuentas [121] estado='MOROSA'; UPDATE cuentas [122] estado='MOROSA'; UPDATE cuentas [123] estado='MOROSA'; UPDATE cuentas [125] estado='MOROSA'; UPDATE cuentas [132] estado='MOROSA'; UPDATE cuentas [136] estado='MOROSA'; UPDATE cuentas [142] estado='MOROSA'; UPDATE cuentas [144] estado='MOROSA'; UPDATE cuentas [145] estado='MOROSA'; UPDATE cuentas [146] estado='MOROSA'; UPDATE cuentas [147] estado='MOROSA'; UPDATE cuentas [149] estado='MOROSA'; UPDATE cuentas [150] estado='MOROSA'

### Observation 78b30132 (traffic, path a3156fa4d901)
- clock (SYSDATE): 2026-01-28 23:30:00; sequences start at: seq_alertas=198000, seq_movimientos=198000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=10297101.84, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=102874350, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2248623.59, saldo_favor=0, fecha_ultimo_pago=2026-01-15
    id=107, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2228683.13, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1234127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000, fecha_ultimo_pago=2026-01-27
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3369408, saldo_favor=0, fecha_ultimo_pago=2026-01-24
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-01-19
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5733435.68, saldo_favor=0, fecha_ultimo_pago=2026-01-20
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=55030761.99, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=40788435, saldo_favor=0, fecha_ultimo_pago=2026-01-16
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2563917, saldo_favor=0, fecha_ultimo_pago=2026-01-07
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-27
    id=118, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3373000, saldo_favor=0, fecha_ultimo_pago=2025-11-18
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
    id=120, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3321000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=230990, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=78350, fecha_ultimo_pago=2026-01-17
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-01-20
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7053000, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='MOROSA', saldo_deuda=2473990, saldo_favor=0, fecha_ultimo_pago=2025-11-07
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=37000, fecha_ultimo_pago=2026-01-27
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=8196441.24, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2519235, saldo_favor=0, fecha_ultimo_pago=2026-01-07
    id=129, cliente_id=10, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=119462891.78, saldo_favor=0, fecha_ultimo_pago=2025-12-28
    id=130, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7593136.21, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=131, cliente_id=11, tipo='TARJETA', estado='MOROSA', saldo_deuda=831443, saldo_favor=34990, fecha_ultimo_pago=2026-01-17
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=37070064.77, saldo_favor=0, fecha_ultimo_pago=2026-01-14
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1541371, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=538990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2667748.8, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5014434.41, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41444000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5220424.05, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2166785, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=0, fecha_ultimo_pago=NULL
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=34
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[129] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[129, 30] rows=1
- result: p_marcadas=1
- state changes: INSERT alertas id=198000, cuenta_id=129, motivo='Mora sobre 30 dias', fecha=2026-01-28 23:30:00; UPDATE cuentas [129] estado='MOROSA'

### Observation 26fe7250 (probe, path a3156fa4d901)
- clock (SYSDATE): 2026-01-09; sequences start at: seq_alertas=500000, seq_movimientos=500000
- call: pr_evaluar_mora()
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
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=43
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[103] rows=1
    5. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[103, 30] rows=1
    6. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[105] rows=1
    7. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[105, 30] rows=1
    8. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[106] rows=1
    9. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[106, 30] rows=1
    10. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[107] rows=1
    11. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[107, 30] rows=1
    12. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[109] rows=1
    13. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[109, 30] rows=1
    14. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[112] rows=1
    ... (39 more executions)
- result: p_marcadas=26
- state changes: INSERT alertas id=500000, cuenta_id=101, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500001, cuenta_id=103, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500002, cuenta_id=105, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500003, cuenta_id=106, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500004, cuenta_id=107, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500005, cuenta_id=109, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500006, cuenta_id=112, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500007, cuenta_id=114, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500008, cuenta_id=117, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500009, cuenta_id=118, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500010, cuenta_id=120, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500011, cuenta_id=121, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500012, cuenta_id=122, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500013, cuenta_id=123, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500014, cuenta_id=125, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500015, cuenta_id=128, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500016, cuenta_id=130, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500017, cuenta_id=132, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500018, cuenta_id=136, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500019, cuenta_id=142, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500020, cuenta_id=144, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500021, cuenta_id=145, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500022, cuenta_id=146, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500023, cuenta_id=147, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500024, cuenta_id=149, motivo='Mora sobre 30 dias', fecha=2026-01-09; INSERT alertas id=500025, cuenta_id=150, motivo='Mora sobre 30 dias', fecha=2026-01-09; UPDATE cuentas [101] estado='MOROSA'; UPDATE cuentas [103] estado='MOROSA'; UPDATE cuentas [105] estado='MOROSA'; UPDATE cuentas [106] estado='MOROSA'; UPDATE cuentas [107] estado='MOROSA'; UPDATE cuentas [109] estado='MOROSA'; UPDATE cuentas [112] estado='MOROSA'; UPDATE cuentas [114] estado='MOROSA'; UPDATE cuentas [117] estado='MOROSA'; UPDATE cuentas [118] estado='MOROSA'; UPDATE cuentas [120] estado='MOROSA'; UPDATE cuentas [121] estado='MOROSA'; UPDATE cuentas [122] estado='MOROSA'; UPDATE cuentas [123] estado='MOROSA'; UPDATE cuentas [125] estado='MOROSA'; UPDATE cuentas [128] estado='MOROSA'; UPDATE cuentas [130] estado='MOROSA'; UPDATE cuentas [132] estado='MOROSA'; UPDATE cuentas [136] estado='MOROSA'; UPDATE cuentas [142] estado='MOROSA'; UPDATE cuentas [144] estado='MOROSA'; UPDATE cuentas [145] estado='MOROSA'; UPDATE cuentas [146] estado='MOROSA'; UPDATE cuentas [147] estado='MOROSA'; UPDATE cuentas [149] estado='MOROSA'; UPDATE cuentas [150] estado='MOROSA'

### Observation 887f6611 (traffic, path 6bedc3b1490b)
- clock (SYSDATE): 2026-02-28 23:30:00; sequences start at: seq_alertas=441000, seq_movimientos=441000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=2090935, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=29000, fecha_ultimo_pago=2026-02-25
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=83405683.01, saldo_favor=35000, fecha_ultimo_pago=2026-02-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2189018.5, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=10000, fecha_ultimo_pago=2026-02-17
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1234127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-02-28
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-03
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-01-19
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5389472.66, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=28462199.37, saldo_favor=0, fecha_ultimo_pago=2026-02-24
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=24754213, saldo_favor=0, fecha_ultimo_pago=2026-02-20
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2370616.05, saldo_favor=0, fecha_ultimo_pago=2026-02-05
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-02-18
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-12
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=172767.16, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=80350, fecha_ultimo_pago=2026-02-14
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-01-20
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7217581.38, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-11
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=57000, fecha_ultimo_pago=2026-02-23
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5825376.24, saldo_favor=0, fecha_ultimo_pago=2026-02-28
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=13000, fecha_ultimo_pago=2026-02-14
    id=129, cliente_id=10, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=88579288.78, saldo_favor=0, fecha_ultimo_pago=2026-02-05
    id=130, cliente_id=10, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=49000, fecha_ultimo_pago=2026-02-21
    id=131, cliente_id=11, tipo='TARJETA', estado='MOROSA', saldo_deuda=831443, saldo_favor=34990, fecha_ultimo_pago=2026-01-17
    id=132, cliente_id=12, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-21
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1297644, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=31000, fecha_ultimo_pago=2026-02-13
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-04
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='MOROSA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1272849.31, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=2350, fecha_ultimo_pago=2026-02-26
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=71000, fecha_ultimo_pago=2026-02-19
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5132923.82, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41812766.79, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2312099.05, saldo_favor=0, fecha_ultimo_pago=2026-02-26
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1565862.21, saldo_favor=0, fecha_ultimo_pago=2026-02-06
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1614177.46, saldo_favor=0, fecha_ultimo_pago=2026-02-16
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=22
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[108] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[108, 30] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 108] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[108, 5000] rows=1
    6. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 124] rows=1
    7. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[124, 5000] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 131] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[131, 5000] rows=1
    10. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 139] rows=1
    11. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[139, 5000] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 140] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[140, 5000] rows=1
    14. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 143] rows=1
    ... (5 more executions)
- result: p_marcadas=1
- state changes: INSERT alertas id=441000, cuenta_id=108, motivo='Mora sobre 30 dias', fecha=2026-02-28 23:30:00; UPDATE cuentas [108] estado='MOROSA', saldo_deuda=1239127; UPDATE cuentas [124] saldo_deuda=7222581.38; UPDATE cuentas [131] saldo_deuda=836443; UPDATE cuentas [139] saldo_deuda=2045964.2; UPDATE cuentas [140] saldo_deuda=1277849.31; UPDATE cuentas [143] saldo_deuda=5137923.82; UPDATE cuentas [144] saldo_deuda=41817766.79; UPDATE cuentas [150] saldo_deuda=5236563.19; INSERT movimientos id=441000, cuenta_id=108, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441001, cuenta_id=124, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441002, cuenta_id=131, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441003, cuenta_id=139, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441004, cuenta_id=140, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441005, cuenta_id=143, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441006, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00; INSERT movimientos id=441007, cuenta_id=150, tipo='CARGO_MORA', monto=5000, fecha=2026-02-28 23:30:00

### Observation b4ec5976 (probe, path 6bedc3b1490b)
- clock (SYSDATE): 2026-12-31 12:00:00; sequences start at: seq_alertas=504000, seq_movimientos=504000
- call: pr_evaluar_mora()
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
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=43
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[105] rows=1
    ... (139 more executions)
- result: p_marcadas=33
- state changes: INSERT alertas id=504000, cuenta_id=101, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504001, cuenta_id=102, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504002, cuenta_id=103, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504003, cuenta_id=105, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504004, cuenta_id=106, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504005, cuenta_id=107, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504006, cuenta_id=108, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504007, cuenta_id=109, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504008, cuenta_id=112, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504009, cuenta_id=114, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504010, cuenta_id=117, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504011, cuenta_id=118, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504012, cuenta_id=119, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504013, cuenta_id=120, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504014, cuenta_id=121, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504015, cuenta_id=122, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504016, cuenta_id=123, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504017, cuenta_id=125, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504018, cuenta_id=128, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504019, cuenta_id=129, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504020, cuenta_id=130, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504021, cuenta_id=131, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504022, cuenta_id=132, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504023, cuenta_id=136, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504024, cuenta_id=139, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504025, cuenta_id=140, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504026, cuenta_id=142, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504027, cuenta_id=144, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504028, cuenta_id=145, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504029, cuenta_id=146, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504030, cuenta_id=147, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504031, cuenta_id=149, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; INSERT alertas id=504032, cuenta_id=150, motivo='Mora sobre 30 dias', fecha=2026-12-31 12:00:00; UPDATE cuentas [101] estado='MOROSA', saldo_deuda=3437000; UPDATE cuentas [102] estado='MOROSA', saldo_deuda=13065350; UPDATE cuentas [103] estado='MOROSA', saldo_deuda=102879350; UPDATE cuentas [105] estado='MOROSA', saldo_deuda=1136000; UPDATE cuentas [106] estado='MOROSA', saldo_deuda=2808000; UPDATE cuentas [107] estado='MOROSA', saldo_deuda=2193000; UPDATE cuentas [108] estado='MOROSA', saldo_deuda=1455000; UPDATE cuentas [109] estado='MOROSA', saldo_deuda=720350; UPDATE cuentas [110] saldo_deuda=7448350; UPDATE cuentas [112] estado='MOROSA', saldo_deuda=5278000; UPDATE cuentas [113] saldo_deuda=6235990; UPDATE cuentas [114] estado='MOROSA', saldo_deuda=54557000; UPDATE cuentas [115] saldo_deuda=59952000; UPDATE cuentas [116] saldo_deuda=3594000; UPDATE cuentas [117] estado='MOROSA', saldo_deuda=2112000; UPDATE cuentas [118] estado='MOROSA', saldo_deuda=3378000; UPDATE cuentas [119] estado='MOROSA', saldo_deuda=2967350; UPDATE cuentas [120] estado='MOROSA', saldo_deuda=3326000; UPDATE cuentas [121] estado='MOROSA', saldo_deuda=235990; UPDATE cuentas [122] estado='MOROSA', saldo_deuda=4393000; UPDATE cuentas [123] estado='MOROSA', saldo_deuda=618000; UPDATE cuentas [124] saldo_deuda=7058000; UPDATE cuentas [125] estado='MOROSA', saldo_deuda=2478990; UPDATE cuentas [127] saldo_deuda=7843000; UPDATE cuentas [128] estado='MOROSA', saldo_deuda=3142000; UPDATE cuentas [129] estado='MOROSA', saldo_deuda=118773000; UPDATE cuentas [130] estado='MOROSA', saldo_deuda=7319990; UPDATE cuentas [131] estado='MOROSA', saldo_deuda=984000; UPDATE cuentas [132] estado='MOROSA', saldo_deuda=45374000; UPDATE cuentas [134] saldo_deuda=3585350; UPDATE cuentas [136] estado='MOROSA', saldo_deuda=543990; UPDATE cuentas [138] saldo_deuda=3831000; UPDATE cuentas [139] estado='MOROSA', saldo_deuda=2124990; UPDATE cuentas [140] estado='MOROSA', saldo_deuda=1591000; UPDATE cuentas [142] estado='MOROSA', saldo_deuda=2600350; UPDATE cuentas [143] saldo_deuda=4883350; UPDATE cuentas [144] estado='MOROSA', saldo_deuda=41449000; UPDATE cuentas [145] estado='MOROSA', saldo_deuda=1785990; UPDATE cuentas [146] estado='MOROSA', saldo_deuda=5110000; UPDATE cuentas [147] estado='MOROSA', saldo_deuda=4449350; UPDATE cuentas [148] saldo_deuda=2172000; UPDATE cuentas [149] estado='MOROSA', saldo_deuda=6010350; UPDATE cuentas [150] estado='MOROSA', saldo_deuda=6940000; INSERT movimientos id=504000, cuenta_id=101, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504001, cuenta_id=102, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504002, cuenta_id=103, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504003, cuenta_id=105, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504004, cuenta_id=106, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504005, cuenta_id=107, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504006, cuenta_id=108, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504007, cuenta_id=109, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504008, cuenta_id=110, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504009, cuenta_id=112, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504010, cuenta_id=113, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504011, cuenta_id=114, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504012, cuenta_id=115, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504013, cuenta_id=116, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504014, cuenta_id=117, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504015, cuenta_id=118, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504016, cuenta_id=119, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504017, cuenta_id=120, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504018, cuenta_id=121, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504019, cuenta_id=122, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504020, cuenta_id=123, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504021, cuenta_id=124, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504022, cuenta_id=125, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504023, cuenta_id=127, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504024, cuenta_id=128, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504025, cuenta_id=129, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504026, cuenta_id=130, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504027, cuenta_id=131, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504028, cuenta_id=132, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504029, cuenta_id=134, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504030, cuenta_id=136, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504031, cuenta_id=138, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504032, cuenta_id=139, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504033, cuenta_id=140, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504034, cuenta_id=142, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504035, cuenta_id=143, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504036, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504037, cuenta_id=145, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504038, cuenta_id=146, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504039, cuenta_id=147, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504040, cuenta_id=148, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504041, cuenta_id=149, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00; INSERT movimientos id=504042, cuenta_id=150, tipo='CARGO_MORA', monto=5000, fecha=2026-12-31 12:00:00

### Observation f99f1fa3 (probe, path 6bedc3b1490b)
- clock (SYSDATE): 2026-04-30 08:00:00; sequences start at: seq_alertas=505000, seq_movimientos=505000
- call: pr_evaluar_mora()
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
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=43
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[105] rows=1
    ... (139 more executions)
- result: p_marcadas=33
- state changes: INSERT alertas id=505000, cuenta_id=101, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505001, cuenta_id=102, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505002, cuenta_id=103, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505003, cuenta_id=105, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505004, cuenta_id=106, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505005, cuenta_id=107, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505006, cuenta_id=108, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505007, cuenta_id=109, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505008, cuenta_id=112, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505009, cuenta_id=114, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505010, cuenta_id=117, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505011, cuenta_id=118, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505012, cuenta_id=119, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505013, cuenta_id=120, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505014, cuenta_id=121, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505015, cuenta_id=122, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505016, cuenta_id=123, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505017, cuenta_id=125, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505018, cuenta_id=128, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505019, cuenta_id=129, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505020, cuenta_id=130, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505021, cuenta_id=131, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505022, cuenta_id=132, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505023, cuenta_id=136, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505024, cuenta_id=139, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505025, cuenta_id=140, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505026, cuenta_id=142, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505027, cuenta_id=144, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505028, cuenta_id=145, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505029, cuenta_id=146, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505030, cuenta_id=147, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505031, cuenta_id=149, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; INSERT alertas id=505032, cuenta_id=150, motivo='Mora sobre 30 dias', fecha=2026-04-30 08:00:00; UPDATE cuentas [101] estado='MOROSA', saldo_deuda=3437000; UPDATE cuentas [102] estado='MOROSA', saldo_deuda=13065350; UPDATE cuentas [103] estado='MOROSA', saldo_deuda=102879350; UPDATE cuentas [105] estado='MOROSA', saldo_deuda=1136000; UPDATE cuentas [106] estado='MOROSA', saldo_deuda=2808000; UPDATE cuentas [107] estado='MOROSA', saldo_deuda=2193000; UPDATE cuentas [108] estado='MOROSA', saldo_deuda=1455000; UPDATE cuentas [109] estado='MOROSA', saldo_deuda=720350; UPDATE cuentas [110] saldo_deuda=7448350; UPDATE cuentas [112] estado='MOROSA', saldo_deuda=5278000; UPDATE cuentas [113] saldo_deuda=6235990; UPDATE cuentas [114] estado='MOROSA', saldo_deuda=54557000; UPDATE cuentas [115] saldo_deuda=59952000; UPDATE cuentas [116] saldo_deuda=3594000; UPDATE cuentas [117] estado='MOROSA', saldo_deuda=2112000; UPDATE cuentas [118] estado='MOROSA', saldo_deuda=3378000; UPDATE cuentas [119] estado='MOROSA', saldo_deuda=2967350; UPDATE cuentas [120] estado='MOROSA', saldo_deuda=3326000; UPDATE cuentas [121] estado='MOROSA', saldo_deuda=235990; UPDATE cuentas [122] estado='MOROSA', saldo_deuda=4393000; UPDATE cuentas [123] estado='MOROSA', saldo_deuda=618000; UPDATE cuentas [124] saldo_deuda=7058000; UPDATE cuentas [125] estado='MOROSA', saldo_deuda=2478990; UPDATE cuentas [127] saldo_deuda=7843000; UPDATE cuentas [128] estado='MOROSA', saldo_deuda=3142000; UPDATE cuentas [129] estado='MOROSA', saldo_deuda=118773000; UPDATE cuentas [130] estado='MOROSA', saldo_deuda=7319990; UPDATE cuentas [131] estado='MOROSA', saldo_deuda=984000; UPDATE cuentas [132] estado='MOROSA', saldo_deuda=45374000; UPDATE cuentas [134] saldo_deuda=3585350; UPDATE cuentas [136] estado='MOROSA', saldo_deuda=543990; UPDATE cuentas [138] saldo_deuda=3831000; UPDATE cuentas [139] estado='MOROSA', saldo_deuda=2124990; UPDATE cuentas [140] estado='MOROSA', saldo_deuda=1591000; UPDATE cuentas [142] estado='MOROSA', saldo_deuda=2600350; UPDATE cuentas [143] saldo_deuda=4883350; UPDATE cuentas [144] estado='MOROSA', saldo_deuda=41449000; UPDATE cuentas [145] estado='MOROSA', saldo_deuda=1785990; UPDATE cuentas [146] estado='MOROSA', saldo_deuda=5110000; UPDATE cuentas [147] estado='MOROSA', saldo_deuda=4449350; UPDATE cuentas [148] saldo_deuda=2172000; UPDATE cuentas [149] estado='MOROSA', saldo_deuda=6010350; UPDATE cuentas [150] estado='MOROSA', saldo_deuda=6940000; INSERT movimientos id=505000, cuenta_id=101, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505001, cuenta_id=102, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505002, cuenta_id=103, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505003, cuenta_id=105, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505004, cuenta_id=106, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505005, cuenta_id=107, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505006, cuenta_id=108, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505007, cuenta_id=109, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505008, cuenta_id=110, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505009, cuenta_id=112, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505010, cuenta_id=113, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505011, cuenta_id=114, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505012, cuenta_id=115, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505013, cuenta_id=116, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505014, cuenta_id=117, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505015, cuenta_id=118, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505016, cuenta_id=119, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505017, cuenta_id=120, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505018, cuenta_id=121, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505019, cuenta_id=122, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505020, cuenta_id=123, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505021, cuenta_id=124, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505022, cuenta_id=125, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505023, cuenta_id=127, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505024, cuenta_id=128, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505025, cuenta_id=129, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505026, cuenta_id=130, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505027, cuenta_id=131, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505028, cuenta_id=132, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505029, cuenta_id=134, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505030, cuenta_id=136, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505031, cuenta_id=138, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505032, cuenta_id=139, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505033, cuenta_id=140, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505034, cuenta_id=142, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505035, cuenta_id=143, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505036, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505037, cuenta_id=145, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505038, cuenta_id=146, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505039, cuenta_id=147, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505040, cuenta_id=148, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505041, cuenta_id=149, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00; INSERT movimientos id=505042, cuenta_id=150, tipo='CARGO_MORA', monto=5000, fecha=2026-04-30 08:00:00

### Observation 667588f6 (traffic, path f95cf1e0f35b)
- clock (SYSDATE): 2026-01-31 23:30:00; sequences start at: seq_alertas=225000, seq_movimientos=225000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3432000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=10297101.84, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=103777201.01, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2248623.59, saldo_favor=0, fecha_ultimo_pago=2026-01-15
    id=107, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2228683.13, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1234127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000, fecha_ultimo_pago=2026-01-27
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3369408, saldo_favor=0, fecha_ultimo_pago=2026-01-24
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-01-19
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5733435.68, saldo_favor=0, fecha_ultimo_pago=2026-01-20
    id=114, cliente_id=4, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=46763613.99, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=40788435, saldo_favor=0, fecha_ultimo_pago=2026-01-16
    id=116, cliente_id=5, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2409090, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-27
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
    id=120, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3321000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=230990, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=78350, fecha_ultimo_pago=2026-01-17
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-01-20
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7053000, saldo_favor=0, fecha_ultimo_pago=2025-12-21
    id=125, cliente_id=9, tipo='TARJETA', estado='MOROSA', saldo_deuda=1794122, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=37000, fecha_ultimo_pago=2026-01-27
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=8196441.24, saldo_favor=0, fecha_ultimo_pago=2025-12-27
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2519235, saldo_favor=0, fecha_ultimo_pago=2026-01-07
    id=129, cliente_id=10, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=119462891.78, saldo_favor=0, fecha_ultimo_pago=2025-12-28
    id=130, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7593136.21, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=131, cliente_id=11, tipo='TARJETA', estado='MOROSA', saldo_deuda=831443, saldo_favor=34990, fecha_ultimo_pago=2026-01-17
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=23809514.77, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1340707, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=538990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2667748.8, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5014434.41, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41444000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5220424.05, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2166785, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1768962, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6005350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=33
    2. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[101, 5000] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[103, 5000] rows=1
    6. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 107] rows=1
    7. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[107, 5000] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 120] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[120, 5000] rows=1
    10. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 121] rows=1
    11. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[121, 5000] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 124] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[124, 5000] rows=1
    14. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 127] rows=1
    ... (17 more executions)
- result: p_marcadas=0
- state changes: UPDATE cuentas [101] saldo_deuda=3437000; UPDATE cuentas [103] saldo_deuda=103782201.01; UPDATE cuentas [107] saldo_deuda=2233683.13; UPDATE cuentas [120] saldo_deuda=3326000; UPDATE cuentas [121] saldo_deuda=235990; UPDATE cuentas [124] saldo_deuda=7058000; UPDATE cuentas [127] saldo_deuda=8201441.24; UPDATE cuentas [129] saldo_deuda=119467891.78; UPDATE cuentas [130] saldo_deuda=7598136.21; UPDATE cuentas [136] saldo_deuda=543990; UPDATE cuentas [142] saldo_deuda=2672748.8; UPDATE cuentas [143] saldo_deuda=5019434.41; UPDATE cuentas [144] saldo_deuda=41449000; UPDATE cuentas [146] saldo_deuda=5225424.05; UPDATE cuentas [149] saldo_deuda=6010350; INSERT movimientos id=225000, cuenta_id=101, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225001, cuenta_id=103, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225002, cuenta_id=107, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225003, cuenta_id=120, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225004, cuenta_id=121, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225005, cuenta_id=124, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225006, cuenta_id=127, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225007, cuenta_id=129, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225008, cuenta_id=130, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225009, cuenta_id=136, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225010, cuenta_id=142, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225011, cuenta_id=143, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225012, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225013, cuenta_id=146, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00; INSERT movimientos id=225014, cuenta_id=149, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31 23:30:00

### Observation 6a495057 (traffic, path f95cf1e0f35b)
- clock (SYSDATE): 2026-03-31 23:30:00; sequences start at: seq_alertas=675000, seq_movimientos=675000
- call: pr_evaluar_mora()
- prior state `cuentas` (51 of 51 rows):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=1807779, saldo_favor=0, fecha_ultimo_pago=2026-03-18
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=70000, fecha_ultimo_pago=2026-03-27
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=84137672.13, saldo_favor=35000, fecha_ultimo_pago=2026-02-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-03-13
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2285900.27, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=12000, fecha_ultimo_pago=2026-03-31
    id=108, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1309223.58, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-02-28
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-03-05
    id=111, cliente_id=3, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=27669000, saldo_favor=0, fecha_ultimo_pago=2025-11-23
    id=112, cliente_id=3, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=46000, fecha_ultimo_pago=2026-03-14
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5635939.78, saldo_favor=0, fecha_ultimo_pago=2026-02-27
    id=114, cliente_id=4, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-03-30
    id=115, cliente_id=5, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=9110250, fecha_ultimo_pago=2026-03-18
    id=116, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=40000, fecha_ultimo_pago=2026-03-24
    id=117, cliente_id=5, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=6000, fecha_ultimo_pago=2026-03-31
    id=118, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-03-23
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=17000, fecha_ultimo_pago=2026-03-28
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-13
    id=121, cliente_id=8, tipo='TARJETA', estado='MOROSA', saldo_deuda=156717.8, saldo_favor=0, fecha_ultimo_pago=2026-03-12
    id=122, cliente_id=8, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=81350, fecha_ultimo_pago=2026-03-23
    id=123, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=53000, fecha_ultimo_pago=2026-03-12
    id=124, cliente_id=9, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=36000, fecha_ultimo_pago=2026-03-27
    id=125, cliente_id=9, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-02-11
    id=126, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=60000, fecha_ultimo_pago=2026-03-25
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5825376.24, saldo_favor=0, fecha_ultimo_pago=2026-02-28
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=15000, fecha_ultimo_pago=2026-03-28
    id=129, cliente_id=10, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=89356682.76, saldo_favor=0, fecha_ultimo_pago=2026-02-05
    id=130, cliente_id=10, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=82000, fecha_ultimo_pago=2026-03-14
    id=131, cliente_id=11, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=35990, fecha_ultimo_pago=2026-03-24
    id=132, cliente_id=12, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=44000, fecha_ultimo_pago=2026-03-18
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1157329.54, saldo_favor=0, fecha_ultimo_pago=2026-03-23
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000, fecha_ultimo_pago=2026-03-28
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=33000, fecha_ultimo_pago=2026-03-10
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=27000, fecha_ultimo_pago=2026-03-10
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='MOROSA', saldo_deuda=1809871.77, saldo_favor=0, fecha_ultimo_pago=2026-03-04
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1340022.75, saldo_favor=0, fecha_ultimo_pago=2026-03-17
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=3350, fecha_ultimo_pago=2026-03-17
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=74000, fecha_ultimo_pago=2026-03-19
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3935598.82, saldo_favor=0, fecha_ultimo_pago=2026-03-20
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=42184769.97, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=3000, fecha_ultimo_pago=2026-03-16
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2312099.05, saldo_favor=0, fecha_ultimo_pago=2026-02-26
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1088622.85, saldo_favor=0, fecha_ultimo_pago=2026-03-21
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1236149.46, saldo_favor=0, fecha_ultimo_pago=2026-03-24
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-03-27
    id=150, cliente_id=19, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=1000, fecha_ultimo_pago=2026-03-07
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- executed SQL (10046 trace):
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=16
    2. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[103, 5000] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 106] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[106, 5000] rows=1
    6. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 108] rows=1
    7. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[108, 5000] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 113] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[113, 5000] rows=1
    10. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 127] rows=1
    11. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[127, 5000] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 129] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[129, 5000] rows=1
    14. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 144] rows=1
    ... (3 more executions)
- result: p_marcadas=0
- state changes: UPDATE cuentas [103] saldo_deuda=84142672.13; UPDATE cuentas [106] saldo_deuda=2290900.27; UPDATE cuentas [108] saldo_deuda=1314223.58; UPDATE cuentas [113] saldo_deuda=5640939.78; UPDATE cuentas [127] saldo_deuda=5830376.24; UPDATE cuentas [129] saldo_deuda=89361682.76; UPDATE cuentas [144] saldo_deuda=42189769.97; UPDATE cuentas [146] saldo_deuda=2317099.05; INSERT movimientos id=675000, cuenta_id=103, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675001, cuenta_id=106, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675002, cuenta_id=108, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675003, cuenta_id=113, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675004, cuenta_id=127, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675005, cuenta_id=129, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675006, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00; INSERT movimientos id=675007, cuenta_id=146, tipo='CARGO_MORA', monto=5000, fecha=2026-03-31 23:30:00

### Observation a5f40f71 (probe, path 5a101bbb902a)
- clock (SYSDATE): 2026-01-31; sequences start at: seq_alertas=503000, seq_movimientos=503000
- call: pr_evaluar_mora()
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
    1. SELECT ID, ESTADO, SALDO_DEUDA, FECHA_ULTIMO_PAGO FROM CUENTAS WHERE SALDO_DEUDA > 0 AND ESTADO <> 'BLOQUEADA' ORDER BY ID rows=43
    2. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[101] rows=1
    3. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[101, 30] rows=1
    4. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 101] rows=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[101, 5000] rows=1
    6. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[102] rows=1
    7. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[102, 30] rows=1
    8. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 102] rows=1
    9. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[102, 5000] rows=1
    10. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[103] rows=1
    11. INSERT INTO ALERTAS (ID, CUENTA_ID, MOTIVO, FECHA) VALUES (SEQ_ALERTAS.NEXTVAL, :B2 , 'Mora sobre ' || :B1 || ' dias', SYSDATE) binds=[103, 30] rows=1
    12. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B2 WHERE ID = :B1 binds=[5000, 103] rows=1
    13. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'CARGO_MORA', :B1 , SYSDATE) binds=[103, 5000] rows=1
    14. UPDATE CUENTAS SET ESTADO = 'MOROSA' WHERE ID = :B1 binds=[105] rows=1
    ... (135 more executions)
- result: p_marcadas=32
- state changes: INSERT alertas id=503000, cuenta_id=101, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503001, cuenta_id=102, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503002, cuenta_id=103, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503003, cuenta_id=105, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503004, cuenta_id=106, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503005, cuenta_id=107, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503006, cuenta_id=109, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503007, cuenta_id=112, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503008, cuenta_id=114, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503009, cuenta_id=117, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503010, cuenta_id=118, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503011, cuenta_id=119, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503012, cuenta_id=120, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503013, cuenta_id=121, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503014, cuenta_id=122, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503015, cuenta_id=123, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503016, cuenta_id=125, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503017, cuenta_id=128, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503018, cuenta_id=129, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503019, cuenta_id=130, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503020, cuenta_id=131, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503021, cuenta_id=132, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503022, cuenta_id=136, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503023, cuenta_id=139, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503024, cuenta_id=140, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503025, cuenta_id=142, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503026, cuenta_id=144, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503027, cuenta_id=145, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503028, cuenta_id=146, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503029, cuenta_id=147, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503030, cuenta_id=149, motivo='Mora sobre 30 dias', fecha=2026-01-31; INSERT alertas id=503031, cuenta_id=150, motivo='Mora sobre 30 dias', fecha=2026-01-31; UPDATE cuentas [101] estado='MOROSA', saldo_deuda=3437000; UPDATE cuentas [102] estado='MOROSA', saldo_deuda=13065350; UPDATE cuentas [103] estado='MOROSA', saldo_deuda=102879350; UPDATE cuentas [105] estado='MOROSA', saldo_deuda=1136000; UPDATE cuentas [106] estado='MOROSA', saldo_deuda=2808000; UPDATE cuentas [107] estado='MOROSA', saldo_deuda=2193000; UPDATE cuentas [109] estado='MOROSA', saldo_deuda=720350; UPDATE cuentas [110] saldo_deuda=7448350; UPDATE cuentas [112] estado='MOROSA', saldo_deuda=5278000; UPDATE cuentas [113] saldo_deuda=6235990; UPDATE cuentas [114] estado='MOROSA', saldo_deuda=54557000; UPDATE cuentas [115] saldo_deuda=59952000; UPDATE cuentas [116] saldo_deuda=3594000; UPDATE cuentas [117] estado='MOROSA', saldo_deuda=2112000; UPDATE cuentas [118] estado='MOROSA', saldo_deuda=3378000; UPDATE cuentas [119] estado='MOROSA', saldo_deuda=2967350; UPDATE cuentas [120] estado='MOROSA', saldo_deuda=3326000; UPDATE cuentas [121] estado='MOROSA', saldo_deuda=235990; UPDATE cuentas [122] estado='MOROSA', saldo_deuda=4393000; UPDATE cuentas [123] estado='MOROSA', saldo_deuda=618000; UPDATE cuentas [124] saldo_deuda=7058000; UPDATE cuentas [125] estado='MOROSA', saldo_deuda=2478990; UPDATE cuentas [127] saldo_deuda=7843000; UPDATE cuentas [128] estado='MOROSA', saldo_deuda=3142000; UPDATE cuentas [129] estado='MOROSA', saldo_deuda=118773000; UPDATE cuentas [130] estado='MOROSA', saldo_deuda=7319990; UPDATE cuentas [131] estado='MOROSA', saldo_deuda=984000; UPDATE cuentas [132] estado='MOROSA', saldo_deuda=45374000; UPDATE cuentas [134] saldo_deuda=3585350; UPDATE cuentas [136] estado='MOROSA', saldo_deuda=543990; UPDATE cuentas [138] saldo_deuda=3831000; UPDATE cuentas [139] estado='MOROSA', saldo_deuda=2124990; UPDATE cuentas [140] estado='MOROSA', saldo_deuda=1591000; UPDATE cuentas [142] estado='MOROSA', saldo_deuda=2600350; UPDATE cuentas [143] saldo_deuda=4883350; UPDATE cuentas [144] estado='MOROSA', saldo_deuda=41449000; UPDATE cuentas [145] estado='MOROSA', saldo_deuda=1785990; UPDATE cuentas [146] estado='MOROSA', saldo_deuda=5110000; UPDATE cuentas [147] estado='MOROSA', saldo_deuda=4449350; UPDATE cuentas [148] saldo_deuda=2172000; UPDATE cuentas [149] estado='MOROSA', saldo_deuda=6010350; UPDATE cuentas [150] estado='MOROSA', saldo_deuda=6940000; INSERT movimientos id=503000, cuenta_id=101, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503001, cuenta_id=102, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503002, cuenta_id=103, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503003, cuenta_id=105, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503004, cuenta_id=106, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503005, cuenta_id=107, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503006, cuenta_id=109, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503007, cuenta_id=110, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503008, cuenta_id=112, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503009, cuenta_id=113, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503010, cuenta_id=114, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503011, cuenta_id=115, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503012, cuenta_id=116, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503013, cuenta_id=117, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503014, cuenta_id=118, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503015, cuenta_id=119, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503016, cuenta_id=120, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503017, cuenta_id=121, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503018, cuenta_id=122, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503019, cuenta_id=123, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503020, cuenta_id=124, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503021, cuenta_id=125, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503022, cuenta_id=127, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503023, cuenta_id=128, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503024, cuenta_id=129, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503025, cuenta_id=130, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503026, cuenta_id=131, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503027, cuenta_id=132, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503028, cuenta_id=134, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503029, cuenta_id=136, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503030, cuenta_id=138, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503031, cuenta_id=139, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503032, cuenta_id=140, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503033, cuenta_id=142, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503034, cuenta_id=143, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503035, cuenta_id=144, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503036, cuenta_id=145, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503037, cuenta_id=146, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503038, cuenta_id=147, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503039, cuenta_id=148, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503040, cuenta_id=149, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31; INSERT movimientos id=503041, cuenta_id=150, tipo='CARGO_MORA', monto=5000, fecha=2026-01-31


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
