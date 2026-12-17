# Expediente: pr_reversar_transferencia

Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.

## Firma (USER_ARGUMENTS)
`PROCEDURE pr_reversar_transferencia(p_id IN NUMBER, p_motivo IN VARCHAR2)`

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

TABLE bitacora_intentos (
  id NUMBER(12,0) NOT NULL,
  ref_id NUMBER(12,0),
  resultado VARCHAR2(20) NOT NULL,
  detalle VARCHAR2(200),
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
Secuencias: seq_auditoria, seq_bitacora

## Corpus: 70 observaciones, 4 caminos distintos según la traza

| camino | observaciones |
| --- | --- |
| 606532753e6a | 25 |
| 79792c401572 | 20 |
| 6f508c01f469 | 14 |
| 7877834f1e16 | 11 |

## Muestra representativa

### Observación ca2c93c2 (traffic, camino 606532753e6a)
- reloj (SYSDATE): 2026-01-07 16:12:00; secuencias inician en: seq_auditoria=31000, seq_bitacora=31000
- llamada: pr_reversar_transferencia(p_id=20000, p_motivo='fraude reportado')
- estado previo `cuentas` (2 de 51 filas):
    id=113, cliente_id=4, tipo='CONSUMO', estado='MOROSA', saldo_deuda=6230990, saldo_favor=1500000, fecha_ultimo_pago=2025-10-27
    id=138, cliente_id=14, tipo='CONSUMO', estado='MOROSA', saldo_deuda=3826000, saldo_favor=1491000, fecha_ultimo_pago=2025-11-23
- estado previo `transferencias` (1 de 21 filas):
    id=20000, origen=138, destino=113, monto=1500000, comision=9000, fecha_valor=2026-01-06, creada=2026-01-05 21:28:32, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[20000] filas=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B3 + :B2 WHERE ID = :B1 binds=[1500000, 9000, 138] filas=1
    3. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B2 WHERE ID = :B1 binds=[1500000, 113] filas=1
    4. UPDATE TRANSFERENCIAS SET ESTADO = 'REVERSADA' WHERE ID = :B1 binds=[20000] filas=1
    5. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[20000, 'OK', 'fraude reportado'] filas=1
    6. COMMIT filas=0
- resultado: 
- cambios de estado: INSERT bitacora_intentos id=31000, ref_id=20000, resultado='OK', detalle='fraude reportado', fecha=2026-01-07 16:12:00; UPDATE cuentas [113] saldo_favor=0; UPDATE cuentas [138] saldo_favor=3000000; UPDATE transferencias [20000] estado='REVERSADA'

### Observación 725c9d60 (traffic, camino 606532753e6a)
- reloj (SYSDATE): 2026-02-06 11:47:00; secuencias inician en: seq_auditoria=138000, seq_bitacora=138000
- llamada: pr_reversar_transferencia(p_id=123000, p_motivo='fraude reportado')
- estado previo `cuentas` (2 de 51 filas):
    id=101, cliente_id=1, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3432000, saldo_favor=750000, fecha_ultimo_pago=2025-12-09
    id=150, cliente_id=19, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=6935000, saldo_favor=2996250, fecha_ultimo_pago=2025-11-05
- estado previo `transferencias` (1 de 58 filas):
    id=123000, origen=150, destino=101, monto=250000, comision=3750, fecha_valor=2026-02-03, creada=2026-02-02 21:19:52, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[123000] filas=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B3 + :B2 WHERE ID = :B1 binds=[250000, 3750, 150] filas=1
    3. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B2 WHERE ID = :B1 binds=[250000, 101] filas=1
    4. UPDATE TRANSFERENCIAS SET ESTADO = 'REVERSADA' WHERE ID = :B1 binds=[123000] filas=1
    5. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[123000, 'OK', 'fraude reportado'] filas=1
    6. COMMIT filas=0
- resultado: 
- cambios de estado: INSERT bitacora_intentos id=138000, ref_id=123000, resultado='OK', detalle='fraude reportado', fecha=2026-02-06 11:47:00; UPDATE cuentas [101] saldo_favor=500000; UPDATE cuentas [150] saldo_favor=3250000; UPDATE transferencias [123000] estado='REVERSADA'

### Observación 701acbd4 (traffic, camino 606532753e6a)
- reloj (SYSDATE): 2026-03-10 19:13:00; secuencias inician en: seq_auditoria=265000, seq_bitacora=265000
- llamada: pr_reversar_transferencia(p_id=263000, p_motivo='solicitud del cliente via sucursal')
- estado previo `cuentas` (3 de 51 filas):
    id=102, cliente_id=1, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=13060350, saldo_favor=2120711, fecha_ultimo_pago=2025-12-25
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=3691490, fecha_ultimo_pago=2025-12-17
    id=143, cliente_id=17, tipo='CONSUMO', estado='MOROSA', saldo_deuda=4878350, saldo_favor=99990, fecha_ultimo_pago=2025-11-27
- estado previo `transferencias` (1 de 107 filas):
    id=263000, origen=102, destino=135, monto=99990, comision=1500, fecha_valor=2026-03-10, creada=2026-03-10 10:25:21, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[263000] filas=1
    2. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR + :B3 + :B2 WHERE ID = :B1 binds=[99990, 1500, 102] filas=1
    3. UPDATE CUENTAS SET SALDO_FAVOR = SALDO_FAVOR - :B2 WHERE ID = :B1 binds=[99990, 135] filas=1
    4. UPDATE TRANSFERENCIAS SET ESTADO = 'REVERSADA' WHERE ID = :B1 binds=[263000] filas=1
    5. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[263000, 'OK', 'solicitud del cliente via sucursal'] filas=1
    6. COMMIT filas=0
- resultado: 
- cambios de estado: INSERT bitacora_intentos id=265000, ref_id=263000, resultado='OK', detalle='solicitud del cliente via sucursal', fecha=2026-03-10 19:13:00; UPDATE cuentas [102] saldo_favor=2222201; UPDATE cuentas [135] saldo_favor=3591500; UPDATE transferencias [263000] estado='REVERSADA'

### Observación f9e5cd90 (traffic, camino 79792c401572)
- reloj (SYSDATE): 2026-01-05 18:18:00; secuencias inician en: seq_auditoria=24000, seq_bitacora=24000
- llamada: pr_reversar_transferencia(p_id=16, p_motivo=NULL)
- estado previo `transferencias` (1 de 20 filas):
    id=16, origen=116, destino=148, monto=750000, comision=6000, fecha_valor=2026-01-02, creada=2026-01-01 17:25:00, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[16] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[16, 'RECHAZADO', 'motivo invalido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20043: Motivo invalido
- cambios de estado: INSERT bitacora_intentos id=24000, ref_id=16, resultado='RECHAZADO', detalle='motivo invalido', fecha=2026-01-05 18:18:00

### Observación a2c8c438 (traffic, camino 79792c401572)
- reloj (SYSDATE): 2026-02-04 09:57:00; secuencias inician en: seq_auditoria=132000, seq_bitacora=132000
- llamada: pr_reversar_transferencia(p_id=129000, p_motivo='x')
- estado previo `transferencias` (1 de 57 filas):
    id=129000, origen=138, destino=137, monto=40000, comision=600, fecha_valor=2026-02-05, creada=2026-02-04 19:34:09, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[129000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[129000, 'RECHAZADO', 'motivo invalido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20043: Motivo invalido
- cambios de estado: INSERT bitacora_intentos id=132000, ref_id=129000, resultado='RECHAZADO', detalle='motivo invalido', fecha=2026-02-04 09:57:00

### Observación 7b697c1c (traffic, camino 79792c401572)
- reloj (SYSDATE): 2026-02-22 09:10:00; secuencias inician en: seq_auditoria=201000, seq_bitacora=201000
- llamada: pr_reversar_transferencia(p_id=197000, p_motivo='dup')
- estado previo `transferencias` (1 de 83 filas):
    id=197000, origen=120, destino=108, monto=250000, comision=3750, fecha_valor=2026-02-23, creada=2026-02-21 12:14:55, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[197000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[197000, 'RECHAZADO', 'motivo invalido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20043: Motivo invalido
- cambios de estado: INSERT bitacora_intentos id=201000, ref_id=197000, resultado='RECHAZADO', detalle='motivo invalido', fecha=2026-02-22 09:10:00

### Observación 3b6f4b7c (traffic, camino 6f508c01f469)
- reloj (SYSDATE): 2026-01-06 09:01:00; secuencias inician en: seq_auditoria=27000, seq_bitacora=27000
- llamada: pr_reversar_transferencia(p_id=13, p_motivo='error de digitacion')
- estado previo `transferencias` (1 de 21 filas):
    id=13, origen=141, destino=145, monto=750000, comision=2250, fecha_valor=2025-12-26, creada=2025-12-26 11:52:00, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[13] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[13, 'RECHAZADO', 'plazo vencido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20042: Plazo de reverso vencido
- cambios de estado: INSERT bitacora_intentos id=27000, ref_id=13, resultado='RECHAZADO', detalle='plazo vencido', fecha=2026-01-06 09:01:00

### Observación e7e3224c (traffic, camino 6f508c01f469)
- reloj (SYSDATE): 2026-01-28 10:52:00; secuencias inician en: seq_auditoria=109000, seq_bitacora=109000
- llamada: pr_reversar_transferencia(p_id=47000, p_motivo='duplicada')
- estado previo `transferencias` (1 de 49 filas):
    id=47000, origen=105, destino=127, monto=15000, comision=300, fecha_valor=2026-01-12, creada=2026-01-12 09:43:30, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[47000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[47000, 'RECHAZADO', 'plazo vencido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20042: Plazo de reverso vencido
- cambios de estado: INSERT bitacora_intentos id=109000, ref_id=47000, resultado='RECHAZADO', detalle='plazo vencido', fecha=2026-01-28 10:52:00

### Observación 5aeb1622 (traffic, camino 6f508c01f469)
- reloj (SYSDATE): 2026-03-04 12:03:00; secuencias inician en: seq_auditoria=240000, seq_bitacora=240000
- llamada: pr_reversar_transferencia(p_id=117000, p_motivo=NULL)
- estado previo `transferencias` (1 de 94 filas):
    id=117000, origen=118, destino=105, monto=99990, comision=1500, fecha_valor=2026-02-02, creada=2026-01-31 10:14:34, estado='OK'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[117000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[117000, 'RECHAZADO', 'plazo vencido'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20042: Plazo de reverso vencido
- cambios de estado: INSERT bitacora_intentos id=240000, ref_id=117000, resultado='RECHAZADO', detalle='plazo vencido', fecha=2026-03-04 12:03:00

### Observación 766fab91 (traffic, camino 7877834f1e16)
- reloj (SYSDATE): 2026-01-21 20:12:00; secuencias inician en: seq_auditoria=84000, seq_bitacora=84000
- llamada: pr_reversar_transferencia(p_id=14, p_motivo='cliente desconoce cargo')
- estado previo `transferencias` (1 de 41 filas):
    id=14, origen=103, destino=121, monto=400000, comision=1200, fecha_valor=2026-01-05, creada=2026-01-04 19:20:00, estado='REVERSADA'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[14] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[14, 'RECHAZADO', 'estado=REVERSADA'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20041: Transferencia no reversable
- cambios de estado: INSERT bitacora_intentos id=84000, ref_id=14, resultado='RECHAZADO', detalle='estado=REVERSADA', fecha=2026-01-21 20:12:00

### Observación b63bafe4 (traffic, camino 7877834f1e16)
- reloj (SYSDATE): 2026-02-16 14:31:00; secuencias inician en: seq_auditoria=180000, seq_bitacora=180000
- llamada: pr_reversar_transferencia(p_id=20000, p_motivo='cliente desconoce cargo')
- estado previo `transferencias` (1 de 75 filas):
    id=20000, origen=138, destino=113, monto=1500000, comision=9000, fecha_valor=2026-01-06, creada=2026-01-05 21:28:32, estado='REVERSADA'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[20000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[20000, 'RECHAZADO', 'estado=REVERSADA'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20041: Transferencia no reversable
- cambios de estado: INSERT bitacora_intentos id=180000, ref_id=20000, resultado='RECHAZADO', detalle='estado=REVERSADA', fecha=2026-02-16 14:31:00

### Observación e8523824 (traffic, camino 7877834f1e16)
- reloj (SYSDATE): 2026-02-28 08:33:00; secuencias inician en: seq_auditoria=224000, seq_bitacora=224000
- llamada: pr_reversar_transferencia(p_id=192000, p_motivo='fraude reportado')
- estado previo `transferencias` (1 de 88 filas):
    id=192000, origen=120, destino=121, monto=1000000, comision=8000, fecha_valor=2026-02-23, creada=2026-02-20 21:57:20, estado='REVERSADA'
- SQL ejecutado (traza 10046):
    1. SELECT * FROM TRANSFERENCIAS WHERE ID = :B1 binds=[192000] filas=1
    2. INSERT INTO BITACORA_INTENTOS (ID, REF_ID, RESULTADO, DETALLE, FECHA) VALUES (SEQ_BITACORA.NEXTVAL, :B3 , :B2 , SUBSTR(:B1 , 1, 200), SYSDATE) binds=[192000, 'RECHAZADO', 'estado=REVERSADA'] filas=1
    3. COMMIT filas=0
- resultado: ERROR -20041: Transferencia no reversable
- cambios de estado: INSERT bitacora_intentos id=224000, ref_id=192000, resultado='RECHAZADO', detalle='estado=REVERSADA', fecha=2026-02-28 08:33:00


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
