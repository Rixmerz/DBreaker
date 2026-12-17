# Expediente: pr_calcular_interes

Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.

## Firma (USER_ARGUMENTS)
`PROCEDURE pr_calcular_interes(p_cuenta_id IN NUMBER, p_interes OUT NUMBER)`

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

TABLE tbl_tasas (
  tipo VARCHAR2(10) NOT NULL,
  monto_min NUMBER(14,2) NOT NULL,
  monto_max NUMBER(14,2) NOT NULL,
  tasa_anual NUMBER(6,4) NOT NULL,
  PRIMARY KEY (tipo, monto_min)
)
```
Secuencias: seq_movimientos

## Corpus: 148 observaciones, 4 caminos distintos según la traza

| camino | observaciones |
| --- | --- |
| bf8cf2656320 | 70 |
| c660cae218c2 | 65 |
| 0af98d3e603d | 8 |
| 399d8c181c1e | 5 |

## Muestra representativa

### Observación 9902990c (traffic, camino bf8cf2656320)
- reloj (SYSDATE): 2026-01-05 18:40:00; secuencias inician en: seq_movimientos=17000
- llamada: pr_calcular_interes(p_cuenta_id=104)
- estado previo `cuentas` (1 de 51 filas):
    id=104, cliente_id=1, tipo='CONSUMO', estado='BLOQUEADA', saldo_deuda=653000, saldo_favor=0, fecha_ultimo_pago=2025-12-09
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[104] filas=1
- resultado: p_interes=0
- cambios de estado: (sin cambios)

### Observación 2ca91763 (traffic, camino bf8cf2656320)
- reloj (SYSDATE): 2026-02-12 18:03:00; secuencias inician en: seq_movimientos=314000
- llamada: pr_calcular_interes(p_cuenta_id=149)
- estado previo `cuentas` (1 de 51 filas):
    id=149, cliente_id=19, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-11
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[149] filas=1
- resultado: p_interes=0
- cambios de estado: (sin cambios)

### Observación db5a700f (traffic, camino bf8cf2656320)
- reloj (SYSDATE): 2026-03-07 18:59:00; secuencias inician en: seq_movimientos=493000
- llamada: pr_calcular_interes(p_cuenta_id=119)
- estado previo `cuentas` (1 de 51 filas):
    id=119, cliente_id=6, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=16000, fecha_ultimo_pago=2026-01-10
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[119] filas=1
- resultado: p_interes=0
- cambios de estado: (sin cambios)

### Observación e41b039c (traffic, camino c660cae218c2)
- reloj (SYSDATE): 2026-01-06 18:40:00; secuencias inician en: seq_movimientos=25000
- llamada: pr_calcular_interes(p_cuenta_id=112)
- estado previo `cuentas` (1 de 51 filas):
    id=112, cliente_id=3, tipo='CONSUMO', estado='MOROSA', saldo_deuda=5273000, saldo_favor=0, fecha_ultimo_pago=2025-11-22
- estado previo `tbl_tasas` (3 de 7 filas):
    tipo='CONSUMO', monto_min=0, monto_max=1000000, tasa_anual=0.245
    tipo='CONSUMO', monto_min=1000000, monto_max=5000000, tasa_anual=0.1875
    tipo='CONSUMO', monto_min=5000000, monto_max=50000000, tasa_anual=0.152
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[112] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['CONSUMO', 5273000, 5273000] filas=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[100187, 19035.53, 112] filas=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[112, 100187] filas=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[112, 19035.53] filas=1
- resultado: p_interes=119222.53
- cambios de estado: UPDATE cuentas [112] saldo_deuda=5392222.53; INSERT movimientos id=25000, cuenta_id=112, tipo='INTERES', monto=100187, fecha=2026-01-06 18:40:00; INSERT movimientos id=25001, cuenta_id=112, tipo='IVA', monto=19035.53, fecha=2026-01-06 18:40:00

### Observación 156c0d8d (traffic, camino c660cae218c2)
- reloj (SYSDATE): 2026-01-23 18:25:00; secuencias inician en: seq_movimientos=160000
- llamada: pr_calcular_interes(p_cuenta_id=129)
- estado previo `cuentas` (1 de 51 filas):
    id=129, cliente_id=10, tipo='HIPOTEC', estado='AL_DIA', saldo_deuda=118768000, saldo_favor=0, fecha_ultimo_pago=2025-12-28
- estado previo `tbl_tasas` (2 de 7 filas):
    tipo='HIPOTEC', monto_min=0, monto_max=20000000, tasa_anual=0.065
    tipo='HIPOTEC', monto_min=20000000, monto_max=200000000, tasa_anual=0.059
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[129] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['HIPOTEC', 118768000, 118768000] filas=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[583942.67, 110949.11, 129] filas=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[129, 583942.67] filas=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[129, 110949.11] filas=1
- resultado: p_interes=694891.78
- cambios de estado: UPDATE cuentas [129] saldo_deuda=119462891.78; INSERT movimientos id=160000, cuenta_id=129, tipo='INTERES', monto=583942.67, fecha=2026-01-23 18:25:00; INSERT movimientos id=160001, cuenta_id=129, tipo='IVA', monto=110949.11, fecha=2026-01-23 18:25:00

### Observación d99d355a (traffic, camino c660cae218c2)
- reloj (SYSDATE): 2026-02-23 18:21:00; secuencias inician en: seq_movimientos=394000
- llamada: pr_calcular_interes(p_cuenta_id=147)
- estado previo `cuentas` (1 de 51 filas):
    id=147, cliente_id=18, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1523367, saldo_favor=0, fecha_ultimo_pago=2026-02-06
- estado previo `tbl_tasas` (3 de 7 filas):
    tipo='CONSUMO', monto_min=0, monto_max=1000000, tasa_anual=0.245
    tipo='CONSUMO', monto_min=1000000, monto_max=5000000, tasa_anual=0.1875
    tipo='CONSUMO', monto_min=5000000, monto_max=50000000, tasa_anual=0.152
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[147] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['CONSUMO', 1523367, 1523367] filas=1
    3. UPDATE CUENTAS SET SALDO_DEUDA = SALDO_DEUDA + :B3 + :B2 WHERE ID = :B1 binds=[35710.26, 6784.95, 147] filas=1
    4. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'INTERES', :B1 , SYSDATE) binds=[147, 35710.26] filas=1
    5. INSERT INTO MOVIMIENTOS (ID, CUENTA_ID, TIPO, MONTO, FECHA) VALUES (SEQ_MOVIMIENTOS.NEXTVAL, :B2 , 'IVA', :B1 , SYSDATE) binds=[147, 6784.95] filas=1
- resultado: p_interes=42495.21
- cambios de estado: UPDATE cuentas [147] saldo_deuda=1565862.21; INSERT movimientos id=394000, cuenta_id=147, tipo='INTERES', monto=35710.26, fecha=2026-02-23 18:21:00; INSERT movimientos id=394001, cuenta_id=147, tipo='IVA', monto=6784.95, fecha=2026-02-23 18:21:00

### Observación 1877dba2 (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-01-22 18:28:00; secuencias inician en: seq_movimientos=152000
- llamada: pr_calcular_interes(p_cuenta_id=908)
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[908] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)

### Observación 533499ab (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-02-19 18:56:00; secuencias inician en: seq_movimientos=367000
- llamada: pr_calcular_interes(p_cuenta_id=963)
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[963] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)

### Observación 35960f1a (traffic, camino 0af98d3e603d)
- reloj (SYSDATE): 2026-02-27 18:34:00; secuencias inician en: seq_movimientos=430000
- llamada: pr_calcular_interes(p_cuenta_id=970)
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[970] filas=0
- resultado: ERROR -1403: no data found
- cambios de estado: (sin cambios)

### Observación 40412b06 (traffic, camino 399d8c181c1e)
- reloj (SYSDATE): 2026-01-05 18:07:00; secuencias inician en: seq_movimientos=16000
- llamada: pr_calcular_interes(p_cuenta_id=128)
- estado previo `cuentas` (1 de 51 filas):
    id=128, cliente_id=10, tipo='TARJETA', estado='AL_DIA', saldo_deuda=3137000, saldo_favor=0, fecha_ultimo_pago=2025-12-08
- estado previo `tbl_tasas` (2 de 7 filas):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[128] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3137000, 3137000] filas=0
- resultado: ERROR -20010: Tramo no configurado para TARJETA
- cambios de estado: (sin cambios)

### Observación 9c26ba08 (traffic, camino 399d8c181c1e)
- reloj (SYSDATE): 2026-01-14 18:47:00; secuencias inician en: seq_movimientos=88000
- llamada: pr_calcular_interes(p_cuenta_id=120)
- estado previo `cuentas` (1 de 51 filas):
    id=120, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3321000, saldo_favor=0, fecha_ultimo_pago=2025-11-13
- estado previo `tbl_tasas` (2 de 7 filas):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[120] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3321000, 3321000] filas=0
- resultado: ERROR -20010: Tramo no configurado para TARJETA
- cambios de estado: (sin cambios)

### Observación 61c48082 (traffic, camino 399d8c181c1e)
- reloj (SYSDATE): 2026-01-28 18:15:00; secuencias inician en: seq_movimientos=197000
- llamada: pr_calcular_interes(p_cuenta_id=118)
- estado previo `cuentas` (1 de 51 filas):
    id=118, cliente_id=6, tipo='TARJETA', estado='MOROSA', saldo_deuda=3373000, saldo_favor=0, fecha_ultimo_pago=2025-11-18
- estado previo `tbl_tasas` (2 de 7 filas):
    tipo='TARJETA', monto_min=0, monto_max=500000, tasa_anual=0.33
    tipo='TARJETA', monto_min=500000, monto_max=3000000, tasa_anual=0.2975
- SQL ejecutado (traza 10046):
    1. SELECT * FROM CUENTAS WHERE ID = :B1 binds=[118] filas=1
    2. SELECT TASA_ANUAL FROM TBL_TASAS WHERE TIPO = :B2 AND :B1 >= MONTO_MIN AND :B1 < MONTO_MAX binds=['TARJETA', 3373000, 3373000] filas=0
- resultado: ERROR -20010: Tramo no configurado para TARJETA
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
