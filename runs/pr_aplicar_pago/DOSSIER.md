# Expediente: pr_aplicar_pago

Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.

## Firma (USER_ARGUMENTS)
`PROCEDURE pr_aplicar_pago(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo_final OUT NUMBER)`

## Dependencias (USER_DEPENDENCIES)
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
Secuencias: seq_movimientos

## Corpus: 222 observaciones, 4 caminos distintos según la traza

| camino | observaciones |
| --- | --- |
| 10ae09e399a4 | 169 |
| 5dc3f54e8c9f | 29 |
| a47c6bdcca27 | 13 |
| 98f2bfc0338f | 11 |

## Muestra representativa

### Observación 3ebe5f1a (traffic, camino 10ae09e399a4)
- reloj (SYSDATE): 2026-01-05 09:20:09; secuencias inician en: seq_movimientos=10000
- llamada: pr_aplicar_pago(p_cuenta_id=126, p_monto=1000)
- estado previo `cuentas` (51 de 51 filas):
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
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[126] filas=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[0, 1000, 'AL_DIA', 126] filas=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[126, 1000] filas=1
- resultado: p_saldo_final=0
- cambios de estado: UPDATE cuentas [126] saldo_favor=1000, fecha_ultimo_pago=2026-01-05; INSERT movimientos id=10000, cuenta_id=126, tipo='PAGO', monto=1000, fecha=2026-01-05 09:20:09

### Observación dfa49d81 (traffic, camino 10ae09e399a4)
- reloj (SYSDATE): 2026-02-02 13:41:12; secuencias inician en: seq_movimientos=230000
- llamada: pr_aplicar_pago(p_cuenta_id=116, p_monto=52714)
- estado previo `cuentas` (51 de 51 filas):
    id=101, cliente_id=1, tipo='TARJETA', estado='MOROSA', saldo_deuda=3437000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=10297101.84, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=103, cliente_id=1, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=103782201.01, saldo_favor=35000, fecha_ultimo_pago=2025-11-25
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2248623.59, saldo_favor=0, fecha_ultimo_pago=2026-01-15
    id=107, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2233683.13, saldo_favor=0, fecha_ultimo_pago=2025-12-09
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
    id=137, cliente_id=13, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2025-11-01
    id=138, cliente_id=14, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=19000, fecha_ultimo_pago=2026-01-12
    id=139, cliente_id=14, tipo='TARJETA', estado='AL_DIA', saldo_deuda=2040964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1218903, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=1350, fecha_ultimo_pago=2025-11-27
    id=142, cliente_id=16, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2672748.8, saldo_favor=0, fecha_ultimo_pago=NULL
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5019434.41, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41449000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5225424.05, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2166785, saldo_favor=0, fecha_ultimo_pago=2026-01-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1768962, saldo_favor=0, fecha_ultimo_pago=2026-01-31
    id=149, cliente_id=19, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=6010350, saldo_favor=0, fecha_ultimo_pago=2025-10-30
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5231563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[116] filas=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[2356376, 0, 'MOROSA', 116] filas=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[116, 52714] filas=1
- resultado: p_saldo_final=2356376
- cambios de estado: UPDATE cuentas [116] saldo_deuda=2356376, fecha_ultimo_pago=2026-02-02; INSERT movimientos id=230000, cuenta_id=116, tipo='PAGO', monto=52714, fecha=2026-02-02 13:41:12

### Observación 6291817e (traffic, camino 10ae09e399a4)
- reloj (SYSDATE): 2026-03-04 11:06:40; secuencias inician en: seq_movimientos=462000
- llamada: pr_aplicar_pago(p_cuenta_id=139, p_monto=312799)
- estado previo `cuentas` (51 de 51 filas):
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
    id=139, cliente_id=14, tipo='TARJETA', estado='MOROSA', saldo_deuda=2045964.2, saldo_favor=0, fecha_ultimo_pago=2026-01-08
    id=140, cliente_id=16, tipo='TARJETA', estado='MOROSA', saldo_deuda=1277849.31, saldo_favor=0, fecha_ultimo_pago=2026-01-22
    id=141, cliente_id=16, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=2350, fecha_ultimo_pago=2026-02-26
    id=142, cliente_id=16, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=71000, fecha_ultimo_pago=2026-02-19
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5137923.82, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=144, cliente_id=17, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=41817766.79, saldo_favor=0, fecha_ultimo_pago=2025-11-13
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-15
    id=146, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=2312099.05, saldo_favor=0, fecha_ultimo_pago=2026-02-26
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1565862.21, saldo_favor=0, fecha_ultimo_pago=2026-02-06
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=1614177.46, saldo_favor=0, fecha_ultimo_pago=2026-02-16
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
    id=150, cliente_id=19, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5236563.19, saldo_favor=0, fecha_ultimo_pago=2026-01-13
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=0, fecha_ultimo_pago=2025-12-22
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[139] filas=1
    2. UPDATE CUENTAS SET SALDO_DEUDA = :B4 , SALDO_FAVOR = :B3 , ESTADO = :B2 , FECHA_ULTIMO_PAGO = TRUNC(SYSDATE) WHERE ID = :B1 binds=[1733165.2, 0, 'MOROSA', 139] filas=1
    3. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'PAGO', :B1 , SYSDATE) binds=[139, 312799] filas=1
- resultado: p_saldo_final=1733165.2
- cambios de estado: UPDATE cuentas [139] saldo_deuda=1733165.2, fecha_ultimo_pago=2026-03-04; INSERT movimientos id=462000, cuenta_id=139, tipo='PAGO', monto=312799, fecha=2026-03-04 11:06:40

### Observación a13d1886 (traffic, camino 5dc3f54e8c9f)
- reloj (SYSDATE): 2026-01-05 11:06:23; secuencias inician en: seq_movimientos=12000
- llamada: pr_aplicar_pago(p_cuenta_id=138, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20003: Monto invalido
- cambios de estado: (sin cambios)

### Observación 35f592aa (traffic, camino 5dc3f54e8c9f)
- reloj (SYSDATE): 2026-01-31 13:38:15; secuencias inician en: seq_movimientos=221000
- llamada: pr_aplicar_pago(p_cuenta_id=145, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20003: Monto invalido
- cambios de estado: (sin cambios)

### Observación 5032ea08 (traffic, camino 5dc3f54e8c9f)
- reloj (SYSDATE): 2026-02-20 11:31:02; secuencias inician en: seq_movimientos=372000
- llamada: pr_aplicar_pago(p_cuenta_id=145, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20003: Monto invalido
- cambios de estado: (sin cambios)

### Observación bce692bc (traffic, camino a47c6bdcca27)
- reloj (SYSDATE): 2026-01-06 09:40:37; secuencias inician en: seq_movimientos=19000
- llamada: pr_aplicar_pago(p_cuenta_id=104, p_monto=111492)
- estado previo `cuentas` (1 de 51 filas):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[104] filas=1
- resultado: ERROR -20002: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación 0555905e (traffic, camino a47c6bdcca27)
- reloj (SYSDATE): 2026-01-26 09:45:27; secuencias inician en: seq_movimientos=172000
- llamada: pr_aplicar_pago(p_cuenta_id=133, p_monto=16925294)
- estado previo `cuentas` (1 de 51 filas):
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[133] filas=1
- resultado: ERROR -20002: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación 2f0a0d7f (traffic, camino a47c6bdcca27)
- reloj (SYSDATE): 2026-02-16 13:08:43; secuencias inician en: seq_movimientos=338000
- llamada: pr_aplicar_pago(p_cuenta_id=133, p_monto=30105136)
- estado previo `cuentas` (1 de 51 filas):
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[133] filas=1
- resultado: ERROR -20002: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación 4c9c2350 (traffic, camino 98f2bfc0338f)
- reloj (SYSDATE): 2026-01-14 09:06:23; secuencias inician en: seq_movimientos=82000
- llamada: pr_aplicar_pago(p_cuenta_id=926, p_monto=1626000)
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[926] filas=0
- resultado: ERROR -20001: Cuenta 926 no existe
- cambios de estado: (sin cambios)

### Observación 6bb04a79 (traffic, camino 98f2bfc0338f)
- reloj (SYSDATE): 2026-02-19 09:14:50; secuencias inician en: seq_movimientos=361000
- llamada: pr_aplicar_pago(p_cuenta_id=968, p_monto=2060964.2)
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[968] filas=0
- resultado: ERROR -20001: Cuenta 968 no existe
- cambios de estado: (sin cambios)

### Observación 1c1a151d (traffic, camino 98f2bfc0338f)
- reloj (SYSDATE): 2026-03-12 11:32:32; secuencias inician en: seq_movimientos=525000
- llamada: pr_aplicar_pago(p_cuenta_id=981, p_monto=5146923.82)
- SQL ejecutado (traza 10046):
    1. SELECT SALDO_DEUDA, SALDO_FAVOR, ESTADO FROM CUENTAS WHERE ID = :B1 FOR UPDATE binds=[981] filas=0
- resultado: ERROR -20001: Cuenta 981 no existe
- cambios de estado: (sin cambios)


## Lenguaje del handler (IR)

Escribe UNA función Python `handler(db, <parámetros IN en orden>)` en un subconjunto
restringido. Literales numéricos son Decimal exactos. NULL es `None`.

Sentencias permitidas: asignación a nombre simple, `+=` `-=` `*=`, `if/elif/else`,
`for r in db.select_all(...)`, `break`, `continue`, `pass`, `return {...}`,
y como sentencia sola: `db.insert/update/delete(...)` o `fail(...)`.
Sin imports, sin while, sin funciones auxiliares, sin listas/dicts salvo los literales
de where/values/order_by y el dict del return.

API de datos (`db`):
- `db.select_one("tabla", where={...})` -> fila o None (más de 1 fila = error -1422)
- `db.select_all("tabla", where={...}, order_by=["col", "-col_desc"])` -> lista de filas
- `db.count("tabla", where={...})`, `db.sum("tabla", "col", where={...})` (None si no hay filas)
- `db.insert("tabla", {"col": valor, ...})`
- `db.update("tabla", where={...}, values={"col": valor, "col2": db.col("col2") + x})` -> filas
- `db.delete("tabla", where={...})` -> filas
- `db.nextval("secuencia")`, `db.sysdate()` (fecha-hora actual del sistema = SYSDATE)
- filas: acceso por atributo `fila.columna` (solo lectura)
- where: `{"col": v}` igualdad; sufijos `__lt __le __gt __ge __ne __in __isnull`.
  Comparar con NULL nunca es verdadero (semántica SQL).

Funciones: `fail(codigo, mensaje)` (= RAISE_APPLICATION_ERROR / error ORA; los errores
de Oracle se expresan con su código negativo, p.ej. fail(-1403, "no data found")),
`rnd(x, n)` (ROUND de Oracle, half away from zero), `trunc(x, n)`, `nvl(a, b)`,
`trunc_date(d)`, `last_day(d)`, `add_days(d, n)`, `add_months(d, n)`,
`days_between(a, b)` (a - b en días), `to_char(x)` (conversión implícita de Oracle
número->texto, p.ej. 0.5 -> '.5'), `abs`, `min`, `max`. Concatenar texto con `+` o f-strings
(números dentro de texto siempre con to_char).

Semántica de almacenamiento: al escribir en una columna NUMBER(p,s) el valor se redondea
a s decimales; VARCHAR2(n) más largo da error -12899; NOT NULL da -1400; PK duplicada da -1.
Si la llamada termina en error, sus cambios se deshacen (las secuencias no).

Retorno: `return {"p_out": valor, ...}` con los parámetros OUT; en funciones la clave
es `"return"`. Ejemplo:

```python
def handler(db, p_id, p_monto):
    c = db.select_one("cuentas", where={"id": p_id})
    if c is None:
        fail(-20001, "No existe " + to_char(p_id))
    db.update("cuentas", where={"id": p_id}, values={"saldo": db.col("saldo") - p_monto})
    return {"p_saldo": rnd(c.saldo - p_monto, 2)}
```
