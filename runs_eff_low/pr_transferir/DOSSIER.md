# Expediente: pr_transferir

Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.

## Firma (USER_ARGUMENTS)
`PROCEDURE pr_transferir(p_origen IN NUMBER, p_destino IN NUMBER, p_monto IN NUMBER, p_id OUT NUMBER, p_fecha_valor OUT DATE)`

## Dependencias (USER_DEPENDENCIES)
```sql
TABLE auditoria (
  id NUMBER(12,0) NOT NULL,
  entidad VARCHAR2(20) NOT NULL,
  entidad_id NUMBER(12,0) NOT NULL,
  detalle VARCHAR2(200) NOT NULL,
  fecha DATE NOT NULL,
  PRIMARY KEY (id)
)

TABLE clientes (
  id NUMBER(10,0) NOT NULL,
  nombre VARCHAR2(100) NOT NULL,
  segmento VARCHAR2(10) NOT NULL,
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

TABLE feriados (
  fecha DATE NOT NULL,
  nombre VARCHAR2(60) NOT NULL,
  PRIMARY KEY (fecha)
)

TABLE tbl_comisiones (
  segmento VARCHAR2(10) NOT NULL,
  monto_desde NUMBER(14,2) NOT NULL,
  pct NUMBER(6,4) NOT NULL,
  minimo NUMBER(14,2) NOT NULL,
  maximo NUMBER(14,2) NOT NULL,
  PRIMARY KEY (segmento, monto_desde)
)

TABLE transferencias (
  id NUMBER(12,0) NOT NULL,
  origen NUMBER(10,0) NOT NULL,
  destino NUMBER(10,0) NOT NULL,
  monto NUMBER(14,2) NOT NULL,
  comision NUMBER(14,2) NOT NULL,
  fecha_valor DATE NOT NULL,
  creada DATE NOT NULL,
  estado VARCHAR2(10) NOT NULL,
  PRIMARY KEY (id)
)
```
Secuencias: seq_auditoria, seq_transfer

## Corpus: 257 observaciones, 8 caminos distintos según la traza

| camino | observaciones |
| --- | --- |
| ec73d5fc7691 | 108 |
| ec76e46330f0 | 62 |
| 58015a9ad32c | 22 |
| 860b47b05c11 | 21 |
| e923a85a407c | 15 |
| 92ace18f0cd0 | 15 |
| 9922d6e1927e | 10 |
| 0af98d3e603d | 4 |

## Muestra representativa

### Observación da3d362f (traffic, camino ec73d5fc7691)
- reloj (SYSDATE): 2026-01-05 12:06:28; secuencias inician en: seq_auditoria=21000, seq_transfer=21000
- llamada: pr_transferir(p_origen=120, p_destino=110, p_monto=15000)
- estado previo `clientes` (1 de 20 filas):
    id=6, nombre='Felipe Vera', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=0, fecha_ultimo_pago=2025-11-09
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3321000, saldo_favor=3000000, fecha_ultimo_pago=2025-11-13
- estado previo `tbl_comisiones` (3 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- estado previo `transferencias` (4 de 19 filas):
    id=2, origen=107, destino=144, monto=1200000, comision=375, fecha_valor=2026-01-05, creada=2026-01-04 14:02:00, estado='OK'
    id=11, origen=114, destino=143, monto=150000, comision=375, fecha_valor=2026-01-05, creada=2026-01-04 18:10:00, estado='OK'
    id=14, origen=103, destino=121, monto=400000, comision=1200, fecha_valor=2026-01-05, creada=2026-01-04 19:20:00, estado='REVERSADA'
    id=18, origen=110, destino=141, monto=80000, comision=5000, fecha_valor=2026-01-04, creada=2026-01-04 09:24:00, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[120] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[110] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[6] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 15000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[120] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-01-05] filas=1
    7. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[15000, 300, 120] filas=1
    8. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[15000, 110] filas=1
    9. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[21000, 15000, 300] filas=1
    10. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[120, 110, 15000, 300, 2026-01-05, NULL] filas=1
- resultado: p_id=21000, p_fecha_valor=2026-01-05
- cambios de estado: INSERT auditoria id=21000, entidad='TRANSFER', entidad_id=21000, detalle='monto=15000 com=300', fecha=2026-01-05 12:06:28; UPDATE cuentas [110] saldo_favor=15000; UPDATE cuentas [120] saldo_favor=2984700; INSERT transferencias id=21000, origen=120, destino=110, monto=15000, comision=300, fecha_valor=2026-01-05, creada=2026-01-05 12:06:28, estado='OK'

### Observación 991e50f6 (traffic, camino ec73d5fc7691)
- reloj (SYSDATE): 2026-02-07 08:30:19; secuencias inician en: seq_auditoria=140000, seq_transfer=140000
- llamada: pr_transferir(p_origen=147, p_destino=108, p_monto=99990)
- estado previo `clientes` (1 de 20 filas):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=108, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1450000, saldo_favor=3614990, fecha_ultimo_pago=2026-01-04
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=2496000, fecha_ultimo_pago=2025-10-26
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- estado previo `transferencias` (11 de 58 filas):
    id=1, origen=141, destino=108, monto=25000, comision=1200, fecha_valor=2025-12-29, creada=2025-12-29 10:47:00, estado='OK'
    id=12, origen=135, destino=147, monto=80000, comision=0, fecha_valor=2026-01-01, creada=2026-01-01 12:59:00, estado='OK'
    id=40000, origen=139, destino=132, monto=99990, comision=1500, fecha_valor=2026-01-12, creada=2026-01-09 19:16:26, estado='OK'
    id=46000, origen=135, destino=124, monto=99990, comision=1200, fecha_valor=2026-01-12, creada=2026-01-11 09:04:28, estado='REVERSADA'
    id=83000, origen=148, destino=141, monto=99990, comision=1500, fecha_valor=2026-01-21, creada=2026-01-21 11:14:58, estado='OK'
    id=87000, origen=124, destino=108, monto=500000, comision=4000, fecha_valor=2026-01-23, creada=2026-01-22 18:58:52, estado='OK'
    id=89000, origen=112, destino=108, monto=99990, comision=1500, fecha_valor=2026-01-26, creada=2026-01-23 22:09:12, estado='OK'
    id=110000, origen=130, destino=108, monto=15000, comision=300, fecha_valor=2026-01-29, creada=2026-01-29 08:39:26, estado='OK'
    id=117000, origen=118, destino=105, monto=99990, comision=1500, fecha_valor=2026-02-02, creada=2026-01-31 10:14:34, estado='OK'
    id=127000, origen=147, destino=134, monto=500000, comision=4000, fecha_valor=2026-02-04, creada=2026-02-03 14:25:59, estado='OK'
    id=137000, origen=102, destino=134, monto=15000, comision=300, fecha_valor=2026-02-09, creada=2026-02-06 21:34:40, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[147] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[108] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 99990] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[147] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-07] filas=1
    7. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-08] filas=1
    8. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-09] filas=1
    9. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[99990, 1500, 147] filas=1
    10. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[99990, 108] filas=1
    11. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[140000, 99990, 1500] filas=1
    12. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[147, 108, 99990, 1500, 2026-02-09, NULL] filas=1
- resultado: p_id=140000, p_fecha_valor=2026-02-09
- cambios de estado: INSERT auditoria id=140000, entidad='TRANSFER', entidad_id=140000, detalle='monto=99990 com=1500', fecha=2026-02-07 08:30:19; UPDATE cuentas [108] saldo_favor=3714980; UPDATE cuentas [147] saldo_favor=2394510; INSERT transferencias id=140000, origen=147, destino=108, monto=99990, comision=1500, fecha_valor=2026-02-09, creada=2026-02-07 08:30:19, estado='OK'

### Observación 87540d5a (traffic, camino ec73d5fc7691)
- reloj (SYSDATE): 2026-03-05 08:39:34; secuencias inician en: seq_auditoria=244000, seq_transfer=244000
- llamada: pr_transferir(p_origen=127, p_destino=140, p_monto=499999)
- estado previo `clientes` (1 de 20 filas):
    id=10, nombre='Jorge Rios', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=695000, fecha_ultimo_pago=2025-12-27
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=40000, fecha_ultimo_pago=2025-12-12
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- estado previo `transferencias` (13 de 97 filas):
    id=7, origen=123, destino=139, monto=150000, comision=5000, fecha_valor=2026-01-03, creada=2026-01-03 09:59:00, estado='REVERSADA'
    id=15, origen=114, destino=142, monto=400000, comision=5000, fecha_valor=2025-12-28, creada=2025-12-28 12:08:00, estado='OK'
    id=18, origen=110, destino=141, monto=80000, comision=5000, fecha_valor=2026-01-04, creada=2026-01-04 09:24:00, estado='OK'
    id=25000, origen=118, destino=127, monto=40000, comision=600, fecha_valor=2026-01-06, creada=2026-01-06 09:29:41, estado='OK'
    id=41000, origen=142, destino=140, monto=499999, comision=0, fecha_valor=2026-01-12, creada=2026-01-10 14:30:35, estado='REVERSADA'
    id=44000, origen=102, destino=131, monto=499999, comision=5000, fecha_valor=2026-01-12, creada=2026-01-11 11:37:02, estado='OK'
    id=47000, origen=105, destino=127, monto=15000, comision=300, fecha_valor=2026-01-12, creada=2026-01-12 09:43:30, estado='OK'
    id=126000, origen=144, destino=118, monto=499999, comision=5000, fecha_valor=2026-02-04, creada=2026-02-03 21:36:38, estado='REVERSADA'
    id=151000, origen=118, destino=140, monto=40000, comision=600, fecha_valor=2026-02-09, creada=2026-02-09 11:05:22, estado='OK'
    id=154000, origen=134, destino=132, monto=499999, comision=0, fecha_valor=2026-02-10, creada=2026-02-10 08:34:26, estado='OK'
    id=182000, origen=145, destino=127, monto=40000, comision=600, fecha_valor=2026-02-18, creada=2026-02-17 22:56:29, estado='OK'
    id=238000, origen=148, destino=122, monto=99990, comision=1500, fecha_valor=2026-03-05, creada=2026-03-04 14:33:05, estado='OK'
    id=239000, origen=136, destino=120, monto=15000, comision=500, fecha_valor=2026-03-05, creada=2026-03-04 15:44:54, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[127] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[140] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[10] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 499999] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[127] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-03-05] filas=1
    7. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[499999, 5000, 127] filas=1
    8. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[499999, 140] filas=1
    9. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[244000, 499999, 5000] filas=1
    10. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[127, 140, 499999, 5000, 2026-03-05, NULL] filas=1
- resultado: p_id=244000, p_fecha_valor=2026-03-05
- cambios de estado: INSERT auditoria id=244000, entidad='TRANSFER', entidad_id=244000, detalle='monto=499999 com=5000', fecha=2026-03-05 08:39:34; UPDATE cuentas [127] saldo_favor=190001; UPDATE cuentas [140] saldo_favor=539999; INSERT transferencias id=244000, origen=127, destino=140, monto=499999, comision=5000, fecha_valor=2026-03-05, creada=2026-03-05 08:39:34, estado='OK'

### Observación 9875343a (traffic, camino ec76e46330f0)
- reloj (SYSDATE): 2026-01-09 12:47:40; secuencias inician en: seq_auditoria=38000, seq_transfer=38000
- llamada: pr_transferir(p_origen=136, p_destino=113, p_monto=820000)
- estado previo `clientes` (1 de 20 filas):
    id=12, nombre='Luis Pardo', segmento='PYME'
- estado previo `cuentas` (2 de 51 filas):
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=136, cliente_id=12, tipo='TARJETA', estado='AL_DIA', saldo_deuda=538990, saldo_favor=600000, fecha_ultimo_pago=2025-11-27
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PYME', monto_desde=0, pct=0.012, minimo=500, maximo=8000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[136] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[113] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[12] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PYME', 'PYME', 820000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[136] filas=1
- resultado: ERROR -20033: Saldo insuficiente
- cambios de estado: (sin cambios)

### Observación a4f88b7d (traffic, camino ec76e46330f0)
- reloj (SYSDATE): 2026-02-03 11:14:22; secuencias inician en: seq_auditoria=125000, seq_transfer=125000
- llamada: pr_transferir(p_origen=143, p_destino=147, p_monto=40000)
- estado previo `clientes` (1 de 20 filas):
    id=17, nombre='Rosa Medina', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=0, fecha_ultimo_pago=2025-11-27
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=3000000, fecha_ultimo_pago=2025-10-26
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- estado previo `transferencias` (1 de 54 filas):
    id=11, origen=114, destino=143, monto=150000, comision=375, fecha_valor=2026-01-05, creada=2026-01-04 18:10:00, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[143] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[147] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[17] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 40000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[143] filas=1
- resultado: ERROR -20033: Saldo insuficiente
- cambios de estado: (sin cambios)

### Observación 99b4193b (traffic, camino ec76e46330f0)
- reloj (SYSDATE): 2026-02-21 15:55:26; secuencias inician en: seq_auditoria=196000, seq_transfer=196000
- llamada: pr_transferir(p_origen=146, p_destino=109, p_monto=1000000)
- estado previo `clientes` (1 de 20 filas):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=715350, saldo_favor=3777910, fecha_ultimo_pago=2025-10-29
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
- estado previo `tbl_comisiones` (3 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- estado previo `transferencias` (2 de 81 filas):
    id=4, origen=146, destino=142, monto=1200000, comision=1200, fecha_valor=2026-01-03, creada=2026-01-02 17:17:00, estado='OK'
    id=9, origen=146, destino=105, monto=25000, comision=2250, fecha_valor=2025-12-28, creada=2025-12-27 21:14:00, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[146] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[109] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 1000000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[146] filas=1
- resultado: ERROR -20033: Saldo insuficiente
- cambios de estado: (sin cambios)

### Observación 08a3f8e6 (traffic, camino 58015a9ad32c)
- reloj (SYSDATE): 2026-01-07 13:59:58; secuencias inician en: seq_auditoria=28000, seq_transfer=28000
- llamada: pr_transferir(p_origen=104, p_destino=131, p_monto=820000)
- estado previo `cuentas` (2 de 51 filas):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=131, cliente_id=11, tipo='TARJETA', estado='AL_DIA', saldo_deuda=979000, saldo_favor=34990, fecha_ultimo_pago=2025-12-11
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[104] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[131] filas=1
- resultado: ERROR -20031: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación c3b93aba (traffic, camino 58015a9ad32c)
- reloj (SYSDATE): 2026-02-20 13:18:54; secuencias inician en: seq_auditoria=193000, seq_transfer=193000
- llamada: pr_transferir(p_origen=145, p_destino=104, p_monto=500000)
- estado previo `cuentas` (2 de 51 filas):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1780990, saldo_favor=555650, fecha_ultimo_pago=2025-11-23
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[145] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[104] filas=1
- resultado: ERROR -20031: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación cf3b002b (traffic, camino 58015a9ad32c)
- reloj (SYSDATE): 2026-03-12 12:21:30; secuencias inician en: seq_auditoria=270000, seq_transfer=270000
- llamada: pr_transferir(p_origen=109, p_destino=151, p_monto=820000)
- estado previo `cuentas` (2 de 51 filas):
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=715350, saldo_favor=3777910, fecha_ultimo_pago=2025-10-29
    id=151, cliente_id=20, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=1050990, saldo_favor=600000, fecha_ultimo_pago=2025-12-22
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[109] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[151] filas=1
- resultado: ERROR -20031: Cuenta bloqueada
- cambios de estado: (sin cambios)

### Observación a3fb9374 (traffic, camino 860b47b05c11)
- reloj (SYSDATE): 2026-01-12 10:16:56; secuencias inician en: seq_auditoria=49000, seq_transfer=49000
- llamada: pr_transferir(p_origen=127, p_destino=147, p_monto=2100000)
- estado previo `clientes` (1 de 20 filas):
    id=10, nombre='Jorge Rios', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=655000, fecha_ultimo_pago=2025-12-27
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=3000000, fecha_ultimo_pago=2025-10-26
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- estado previo `transferencias` (2 de 30 filas):
    id=25000, origen=118, destino=127, monto=40000, comision=600, fecha_valor=2026-01-06, creada=2026-01-06 09:29:41, estado='OK'
    id=47000, origen=105, destino=127, monto=15000, comision=300, fecha_valor=2026-01-12, creada=2026-01-12 09:43:30, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[127] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[147] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[10] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 2100000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[127] filas=1
- resultado: ERROR -20032: Limite diario excedido
- cambios de estado: (sin cambios)

### Observación f122509e (traffic, camino 860b47b05c11)
- reloj (SYSDATE): 2026-02-01 15:24:51; secuencias inician en: seq_auditoria=120000, seq_transfer=120000
- llamada: pr_transferir(p_origen=110, p_destino=124, p_monto=2100000)
- estado previo `clientes` (1 de 20 filas):
    id=2, nombre='Bruno Diaz', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=110, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7443350, saldo_favor=15000, fecha_ultimo_pago=2025-11-09
    id=124, cliente_id=9, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7053000, saldo_favor=96000, fecha_ultimo_pago=2025-12-21
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- estado previo `transferencias` (2 de 53 filas):
    id=18, origen=110, destino=141, monto=80000, comision=5000, fecha_valor=2026-01-04, creada=2026-01-04 09:24:00, estado='OK'
    id=21000, origen=120, destino=110, monto=15000, comision=300, fecha_valor=2026-01-05, creada=2026-01-05 12:06:28, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[110] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[124] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[2] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 2100000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[110] filas=1
- resultado: ERROR -20032: Limite diario excedido
- cambios de estado: (sin cambios)

### Observación e1de3b31 (traffic, camino 860b47b05c11)
- reloj (SYSDATE): 2026-03-07 12:10:21; secuencias inician en: seq_auditoria=251000, seq_transfer=251000
- llamada: pr_transferir(p_origen=140, p_destino=145, p_monto=2100000)
- estado previo `clientes` (1 de 20 filas):
    id=16, nombre='Pablo Tapia', segmento='PYME'
- estado previo `cuentas` (2 de 51 filas):
    id=140, cliente_id=16, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1586000, saldo_favor=539999, fecha_ultimo_pago=2025-12-12
    id=145, cliente_id=17, tipo='TARJETA', estado='AL_DIA', saldo_deuda=1780990, saldo_favor=655640, fecha_ultimo_pago=2025-11-23
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PYME', monto_desde=0, pct=0.012, minimo=500, maximo=8000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- estado previo `transferencias` (3 de 101 filas):
    id=41000, origen=142, destino=140, monto=499999, comision=0, fecha_valor=2026-01-12, creada=2026-01-10 14:30:35, estado='REVERSADA'
    id=151000, origen=118, destino=140, monto=40000, comision=600, fecha_valor=2026-02-09, creada=2026-02-09 11:05:22, estado='OK'
    id=244000, origen=127, destino=140, monto=499999, comision=5000, fecha_valor=2026-03-05, creada=2026-03-05 08:39:34, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[140] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[145] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[16] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PYME', 'PYME', 2100000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[140] filas=1
- resultado: ERROR -20032: Limite diario excedido
- cambios de estado: (sin cambios)

### Observación ecfc5a65 (traffic, camino e923a85a407c)
- reloj (SYSDATE): 2026-01-05 21:28:32; secuencias inician en: seq_auditoria=20000, seq_transfer=20000
- llamada: pr_transferir(p_origen=138, p_destino=113, p_monto=1500000)
- estado previo `clientes` (1 de 20 filas):
    id=14, nombre='Nicolas Paz', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=0, fecha_ultimo_pago=2025-10-27
    id=138, cliente_id=14, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3826000, saldo_favor=3000000, fecha_ultimo_pago=2025-11-23
- estado previo `tbl_comisiones` (2 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[138] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[113] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[14] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 1500000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[138] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-01-06] filas=1
    7. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[1500000, 9000, 138] filas=1
    8. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[1500000, 113] filas=1
    9. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[20000, 1500000, 9000] filas=1
    10. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'ALERTA_MONTO', :B2 , 'origen=' || :B1 , SYSDATE) binds=[20000, 138] filas=1
    11. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[138, 113, 1500000, 9000, 2026-01-06, NULL] filas=1
- resultado: p_id=20000, p_fecha_valor=2026-01-06
- cambios de estado: INSERT auditoria id=20000, entidad='TRANSFER', entidad_id=20000, detalle='monto=1500000 com=9000', fecha=2026-01-05 21:28:32; INSERT auditoria id=20001, entidad='ALERTA_MONTO', entidad_id=20000, detalle='origen=138', fecha=2026-01-05 21:28:32; UPDATE cuentas [113] saldo_favor=1500000; UPDATE cuentas [138] saldo_favor=1491000; INSERT transferencias id=20000, origen=138, destino=113, monto=1500000, comision=9000, fecha_valor=2026-01-06, creada=2026-01-05 21:28:32, estado='OK'

### Observación 0eb400ca (traffic, camino e923a85a407c)
- reloj (SYSDATE): 2026-02-20 21:57:20; secuencias inician en: seq_auditoria=192000, seq_transfer=192000
- llamada: pr_transferir(p_origen=120, p_destino=121, p_monto=1000000)
- estado previo `clientes` (1 de 20 filas):
    id=6, nombre='Felipe Vera', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=120, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3321000, saldo_favor=2690350, fecha_ultimo_pago=2025-11-13
    id=121, cliente_id=8, tipo='TARJETA', estado='AL_DIA', saldo_deuda=230990, saldo_favor=600000, fecha_ultimo_pago=2025-11-10
- estado previo `tbl_comisiones` (3 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- estado previo `transferencias` (10 de 79 filas):
    id=14, origen=103, destino=121, monto=400000, comision=1200, fecha_valor=2026-01-05, creada=2026-01-04 19:20:00, estado='REVERSADA'
    id=21000, origen=120, destino=110, monto=15000, comision=300, fecha_valor=2026-01-05, creada=2026-01-05 12:06:28, estado='OK'
    id=37000, origen=120, destino=115, monto=250000, comision=3750, fecha_valor=2026-01-09, creada=2026-01-09 12:40:09, estado='OK'
    id=59000, origen=120, destino=142, monto=15000, comision=300, fecha_valor=2026-01-16, creada=2026-01-15 15:36:22, estado='REVERSADA'
    id=67000, origen=121, destino=117, monto=15000, comision=500, fecha_valor=2026-01-19, creada=2026-01-17 16:34:50, estado='REVERSADA'
    id=111000, origen=129, destino=109, monto=1000000, comision=8000, fecha_valor=2026-01-29, creada=2026-01-29 11:07:23, estado='OK'
    id=118000, origen=123, destino=114, monto=1000000, comision=8000, fecha_valor=2026-02-02, creada=2026-01-31 18:30:30, estado='OK'
    id=144000, origen=120, destino=141, monto=1500000, comision=9000, fecha_valor=2026-02-09, creada=2026-02-08 12:58:48, estado='REVERSADA'
    id=146000, origen=114, destino=109, monto=820000, comision=8000, fecha_valor=2026-02-09, creada=2026-02-08 14:25:03, estado='OK'
    id=155000, origen=120, destino=130, monto=40000, comision=600, fecha_valor=2026-02-11, creada=2026-02-10 19:04:35, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[120] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[121] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[6] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 1000000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[120] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-21] filas=1
    7. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-22] filas=1
    8. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-02-23] filas=1
    9. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[1000000, 8000, 120] filas=1
    10. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[1000000, 121] filas=1
    11. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[192000, 1000000, 8000] filas=1
    12. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'ALERTA_MONTO', :B2 , 'origen=' || :B1 , SYSDATE) binds=[192000, 120] filas=1
    13. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[120, 121, 1000000, 8000, 2026-02-23, NULL] filas=1
- resultado: p_id=192000, p_fecha_valor=2026-02-23
- cambios de estado: INSERT auditoria id=192000, entidad='TRANSFER', entidad_id=192000, detalle='monto=1000000 com=8000', fecha=2026-02-20 21:57:20; INSERT auditoria id=192001, entidad='ALERTA_MONTO', entidad_id=192000, detalle='origen=120', fecha=2026-02-20 21:57:20; UPDATE cuentas [120] saldo_favor=1682350; UPDATE cuentas [121] saldo_favor=1600000; INSERT transferencias id=192000, origen=120, destino=121, monto=1000000, comision=8000, fecha_valor=2026-02-23, creada=2026-02-20 21:57:20, estado='OK'

### Observación c6c70965 (traffic, camino e923a85a407c)
- reloj (SYSDATE): 2026-03-22 22:24:12; secuencias inician en: seq_auditoria=308000, seq_transfer=308000
- llamada: pr_transferir(p_origen=148, p_destino=127, p_monto=1000000)
- estado previo `clientes` (1 de 20 filas):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- estado previo `cuentas` (2 de 51 filas):
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=205001, fecha_ultimo_pago=2025-12-27
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=1841119, fecha_ultimo_pago=NULL
- estado previo `tbl_comisiones` (3 de 4 filas):
    segmento='PERSONA', monto_desde=0, pct=0.015, minimo=300, maximo=5000
    segmento='PERSONA', monto_desde=500000, pct=0.008, minimo=300, maximo=9000
    segmento='PYME', monto_desde=1000000, pct=0.0045, minimo=500, maximo=15000
- estado previo `transferencias` (21 de 125 filas):
    id=16, origen=116, destino=148, monto=750000, comision=6000, fecha_valor=2026-01-02, creada=2026-01-01 17:25:00, estado='OK'
    id=25000, origen=118, destino=127, monto=40000, comision=600, fecha_valor=2026-01-06, creada=2026-01-06 09:29:41, estado='OK'
    id=47000, origen=105, destino=127, monto=15000, comision=300, fecha_valor=2026-01-12, creada=2026-01-12 09:43:30, estado='OK'
    id=83000, origen=148, destino=141, monto=99990, comision=1500, fecha_valor=2026-01-21, creada=2026-01-21 11:14:58, estado='OK'
    id=111000, origen=129, destino=109, monto=1000000, comision=8000, fecha_valor=2026-01-29, creada=2026-01-29 11:07:23, estado='OK'
    id=118000, origen=123, destino=114, monto=1000000, comision=8000, fecha_valor=2026-02-02, creada=2026-01-31 18:30:30, estado='OK'
    id=146000, origen=114, destino=109, monto=820000, comision=8000, fecha_valor=2026-02-09, creada=2026-02-08 14:25:03, estado='OK'
    id=174000, origen=148, destino=122, monto=40000, comision=600, fecha_valor=2026-02-16, creada=2026-02-15 15:10:58, estado='OK'
    id=177000, origen=148, destino=125, monto=15000, comision=300, fecha_valor=2026-02-17, creada=2026-02-16 16:48:42, estado='OK'
    id=182000, origen=145, destino=127, monto=40000, comision=600, fecha_valor=2026-02-18, creada=2026-02-17 22:56:29, estado='OK'
    id=192000, origen=120, destino=121, monto=1000000, comision=8000, fecha_valor=2026-02-23, creada=2026-02-20 21:57:20, estado='REVERSADA'
    id=235000, origen=141, destino=117, monto=820000, comision=8000, fecha_valor=2026-03-04, creada=2026-03-03 18:15:50, estado='OK'
    id=238000, origen=148, destino=122, monto=99990, comision=1500, fecha_valor=2026-03-05, creada=2026-03-04 14:33:05, estado='OK'
    id=242000, origen=117, destino=143, monto=1000000, comision=8000, fecha_valor=2026-03-06, creada=2026-03-05 18:36:19, estado='REVERSADA'
    id=244000, origen=127, destino=140, monto=499999, comision=5000, fecha_valor=2026-03-05, creada=2026-03-05 08:39:34, estado='OK'
    id=255000, origen=140, destino=127, monto=15000, comision=500, fecha_valor=2026-03-09, creada=2026-03-08 22:02:10, estado='OK'
    id=288000, origen=108, destino=148, monto=1000000, comision=8000, fecha_valor=2026-03-17, creada=2026-03-16 20:32:36, estado='OK'
    id=296000, origen=136, destino=129, monto=1000000, comision=4500, fecha_valor=2026-03-19, creada=2026-03-18 14:04:06, estado='OK'
    id=303000, origen=117, destino=123, monto=500000, comision=4000, fecha_valor=2026-03-23, creada=2026-03-21 11:17:07, estado='OK'
    id=304000, origen=114, destino=148, monto=499999, comision=6000, fecha_valor=2026-03-23, creada=2026-03-21 07:04:44, estado='OK'
    id=306000, origen=108, destino=107, monto=820000, comision=0, fecha_valor=2026-03-23, creada=2026-03-22 21:08:32, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[148] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[127] filas=1
    3. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] filas=1
    4. SELECT PCT, MINIMO, MAXIMO FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE = (SELECT MAX(MONTO_DESDE) FROM TBL_COMISIONES WHERE SEGMENTO = :B1 AND MONTO_DESDE <= :B2 ) binds=['PERSONA', 'PERSONA', 1000000] filas=1
    5. SELECT NVL(SUM(MONTO), 0) FROM TRANSFERENCIAS WHERE ORIGEN = :B1 AND ESTADO = 'OK' AND CREADA >= TRUNC(SYSDATE) binds=[148] filas=1
    6. SELECT COUNT(*) FROM FERIADOS WHERE FECHA = :B1 binds=[2026-03-23] filas=1
    7. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B3 - :B2 WHERE ID = :B1 binds=[1000000, 8000, 148] filas=1
    8. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B2 WHERE ID = :B1 binds=[1000000, 127] filas=1
    9. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'TRANSFER', :B3 , 'monto=' || :B2 || ' com=' || :B1 , SYSDATE) binds=[308000, 1000000, 8000] filas=1
    10. INSERT INTO AUDITORIA (ID, ENTIDAD, ENTIDAD_ID, DETALLE, FECHA) VALUES (SEQ_AUDITORIA.NEXTVAL, 'ALERTA_MONTO', :B2 , 'origen=' || :B1 , SYSDATE) binds=[308000, 148] filas=1
    11. INSERT INTO TRANSFERENCIAS (ID, ORIGEN, DESTINO, MONTO, COMISION, FECHA_VALOR, CREADA, ESTADO) VALUES (SEQ_TRANSFER.NEXTVAL, :B5 , :B4 , :B3 , :B2 , :B1 , SYSDATE, 'OK') RETURNING ID INTO :O0 binds=[148, 127, 1000000, 8000, 2026-03-23, NULL] filas=1
- resultado: p_id=308000, p_fecha_valor=2026-03-23
- cambios de estado: INSERT auditoria id=308000, entidad='TRANSFER', entidad_id=308000, detalle='monto=1000000 com=8000', fecha=2026-03-22 22:24:12; INSERT auditoria id=308001, entidad='ALERTA_MONTO', entidad_id=308000, detalle='origen=148', fecha=2026-03-22 22:24:12; UPDATE cuentas [127] saldo_favor=1205001; UPDATE cuentas [148] saldo_favor=833119; INSERT transferencias id=308000, origen=148, destino=127, monto=1000000, comision=8000, fecha_valor=2026-03-23, creada=2026-03-22 22:24:12, estado='OK'

### Observación 1082ec38 (traffic, camino 92ace18f0cd0)
- reloj (SYSDATE): 2026-01-05 19:28:41; secuencias inician en: seq_auditoria=22000, seq_transfer=22000
- llamada: pr_transferir(p_origen=148, p_destino=140, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20034: Monto invalido
- cambios de estado: (sin cambios)

### Observación b270e38c (traffic, camino 92ace18f0cd0)
- reloj (SYSDATE): 2026-01-27 22:41:17; secuencias inician en: seq_auditoria=105000, seq_transfer=105000
- llamada: pr_transferir(p_origen=136, p_destino=119, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20034: Monto invalido
- cambios de estado: (sin cambios)

### Observación 6b4ef525 (traffic, camino 92ace18f0cd0)
- reloj (SYSDATE): 2026-03-15 08:25:06; secuencias inician en: seq_auditoria=283000, seq_transfer=283000
- llamada: pr_transferir(p_origen=121, p_destino=135, p_monto=0)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20034: Monto invalido
- cambios de estado: (sin cambios)

### Observación 56d3f642 (traffic, camino 9922d6e1927e)
- reloj (SYSDATE): 2026-01-05 08:02:12; secuencias inician en: seq_auditoria=23000, seq_transfer=23000
- llamada: pr_transferir(p_origen=116, p_destino=116, p_monto=1000000)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20030: Origen y destino iguales
- cambios de estado: (sin cambios)

### Observación 33cf0ec5 (traffic, camino 9922d6e1927e)
- reloj (SYSDATE): 2026-01-08 19:07:25; secuencias inician en: seq_auditoria=32000, seq_transfer=32000
- llamada: pr_transferir(p_origen=127, p_destino=127, p_monto=2100000)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20030: Origen y destino iguales
- cambios de estado: (sin cambios)

### Observación ad93c5e2 (traffic, camino 9922d6e1927e)
- reloj (SYSDATE): 2026-02-07 12:58:03; secuencias inician en: seq_auditoria=141000, seq_transfer=141000
- llamada: pr_transferir(p_origen=149, p_destino=149, p_monto=1000000)
- SQL ejecutado: (ninguno)
- resultado: ERROR -20030: Origen y destino iguales
- cambios de estado: (sin cambios)

### Observación bfba5dfe (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-01-11 07:38:40; secuencias inician en: seq_auditoria=45000, seq_transfer=45000
- llamada: pr_transferir(p_origen=105, p_destino=919, p_monto=500000)
- estado previo `cuentas` (1 de 51 filas):
    id=105, cliente_id=1, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=1131000, saldo_favor=2746250, fecha_ultimo_pago=2025-11-02
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[105] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[919] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)

### Observación 7ebb15ae (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-02-04 16:51:01; secuencias inician en: seq_auditoria=130000, seq_transfer=130000
- llamada: pr_transferir(p_origen=115, p_destino=910, p_monto=2100000)
- estado previo `cuentas` (1 de 51 filas):
    id=115, cliente_id=5, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=59947000, saldo_favor=850000, fecha_ultimo_pago=2025-11-13
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[115] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[910] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)

### Observación b9b11e4c (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-03-25 14:15:37; secuencias inician en: seq_auditoria=322000, seq_transfer=322000
- llamada: pr_transferir(p_origen=127, p_destino=913, p_monto=2100000)
- estado previo `cuentas` (1 de 51 filas):
    id=127, cliente_id=10, tipo='CONSUMO', estado='MOROSA', saldo_deuda=7838000, saldo_favor=1205001, fecha_ultimo_pago=2025-12-27
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[127] filas=1
    2. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[913] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)


## Lenguaje del handler (IR)

Escribe UNA función Python `handler(db, <parámetros IN en orden>)` en un subconjunto
restringido. Literales numéricos son Decimal exactos. NULL es `None`.

Sentencias permitidas: asignación a nombre simple, `+=` `-=` `*=`, `if/elif/else`,
`for r in db.select_all(...)`, `for i in range(N)` (N literal <= 1000; para bucles acotados,
con `break`), `break`, `continue`, `pass`, `return {...}`,
y como sentencia sola: `db.insert/update/delete/autonomous_insert(...)` o `fail(...)`.
Sin imports, sin while, sin funciones auxiliares, sin listas/dicts salvo los literales
de where/values/order_by y el dict del return.

API de datos (`db`):
- `db.select_one("tabla", where={...})` -> fila o None (más de 1 fila = error -1422)
- `db.select_all("tabla", where={...}, order_by=["col", "-col_desc"])` -> lista de filas
- `db.count("tabla", where={...})`, `db.sum("tabla", "col", where={...})` (None si no hay filas)
- `db.insert("tabla", {"col": valor, ...})`
- `db.update("tabla", where={...}, values={"col": valor, "col2": db.col("col2") + x})` -> filas
- `db.delete("tabla", where={...})` -> filas
- `db.autonomous_insert("tabla", {...})` -> INSERT en transacción autónoma (PRAGMA
  AUTONOMOUS_TRANSACTION): queda confirmado aunque la llamada termine después en error
- Los efectos de triggers forman parte del comportamiento de la llamada: modélalos como
  escrituras normales dentro del handler.
- `db.nextval("secuencia")`, `db.sysdate()` (fecha-hora actual del sistema = SYSDATE)
- filas: acceso por atributo `fila.columna` (solo lectura)
- where: `{"col": v}` igualdad; sufijos `__lt __le __gt __ge __ne __in __isnull`.
  Comparar con NULL nunca es verdadero (semántica SQL).

Funciones: `fail(codigo, mensaje)` (= RAISE_APPLICATION_ERROR / error ORA; los errores
de Oracle se expresan con su código negativo, p.ej. fail(-1403, "no data found")),
`rnd(x, n)` (ROUND de Oracle, half away from zero), `trunc(x, n)`, `nvl(a, b)`,
`trunc_date(d)`, `last_day(d)`, `add_days(d, n)`, `add_months(d, n)`,
`days_between(a, b)` (a - b en días), `hour(d)` (0-23), `iso_dow(d)` (1=lunes..7=domingo),
`length(s)` (LENGTH: '' y NULL -> NULL), `substr(s, inicio, n)` (SUBSTR de Oracle), `to_char(x)` (conversión implícita de Oracle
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
