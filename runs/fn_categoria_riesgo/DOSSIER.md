# Expediente: fn_categoria_riesgo

Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.

## Firma (USER_ARGUMENTS)
`FUNCTION fn_categoria_riesgo(p_cliente_id IN NUMBER) RETURN VARCHAR2`

## Dependencias (USER_DEPENDENCIES)
```sql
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
```
Secuencias: (ninguna)

## Corpus: 222 observaciones, 2 caminos distintos según la traza

| camino | observaciones |
| --- | --- |
| 16d518edd72d | 195 |
| 35bede616b48 | 27 |

## Muestra representativa

### Observación 2dc37b10 (traffic, camino 16d518edd72d)
- reloj (SYSDATE): 2026-01-05 09:25:09
- llamada: fn_categoria_riesgo(p_cliente_id=18)
- estado previo `clientes` (1 de 20 filas):
    id=18, nombre='Sergio Leon', segmento='PERSONA'
- estado previo `cuentas` (3 de 51 filas):
    id=146, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=5105000, saldo_favor=0, fecha_ultimo_pago=2025-11-10
    id=147, cliente_id=18, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=4444350, saldo_favor=0, fecha_ultimo_pago=2025-10-26
    id=148, cliente_id=18, tipo='TARJETA', estado='MOROSA', saldo_deuda=2167000, saldo_favor=0, fecha_ultimo_pago=NULL
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[18] filas=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[18] filas=3
- resultado: return='D'
- cambios de estado: (sin cambios)

### Observación 9587fa6b (traffic, camino 16d518edd72d)
- reloj (SYSDATE): 2026-02-02 09:40:20
- llamada: fn_categoria_riesgo(p_cliente_id=12)
- estado previo `clientes` (1 de 20 filas):
    id=12, nombre='Luis Pardo', segmento='PYME'
- estado previo `cuentas` (5 de 51 filas):
    id=132, cliente_id=12, tipo='HIPOTEC', estado='MOROSA', saldo_deuda=23809514.77, saldo_favor=0, fecha_ultimo_pago=2026-01-30
    id=133, cliente_id=12, tipo='HIPOTEC', estado='BLOQUEADA', saldo_deuda=93985000, saldo_favor=0, fecha_ultimo_pago=2025-11-15
    id=134, cliente_id=12, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1340707, saldo_favor=0, fecha_ultimo_pago=2026-01-29
    id=135, cliente_id=12, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=2000, fecha_ultimo_pago=2026-01-23
    id=136, cliente_id=12, tipo='TARJETA', estado='MOROSA', saldo_deuda=543990, saldo_favor=0, fecha_ultimo_pago=2025-11-27
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[12] filas=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[12] filas=5
- resultado: return='D'
- cambios de estado: (sin cambios)

### Observación 411d3ce4 (traffic, camino 16d518edd72d)
- reloj (SYSDATE): 2026-03-03 11:05:30
- llamada: fn_categoria_riesgo(p_cliente_id=2)
- estado previo `clientes` (1 de 20 filas):
    id=2, nombre='Bruno Diaz', segmento='PERSONA'
- estado previo `cuentas` (5 de 51 filas):
    id=106, cliente_id=2, tipo='TARJETA', estado='MOROSA', saldo_deuda=2189018.5, saldo_favor=0, fecha_ultimo_pago=2026-02-23
    id=107, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=11000, fecha_ultimo_pago=2026-03-03
    id=108, cliente_id=2, tipo='CONSUMO', estado='MOROSA', saldo_deuda=1239127, saldo_favor=0, fecha_ultimo_pago=2026-01-28
    id=109, cliente_id=2, tipo='TARJETA', estado='AL_DIA', saldo_deuda=0, saldo_favor=4000, fecha_ultimo_pago=2026-02-28
    id=110, cliente_id=2, tipo='CONSUMO', estado='AL_DIA', saldo_deuda=0, saldo_favor=0, fecha_ultimo_pago=2026-02-03
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[2] filas=1
    2. SELECT ESTADO, SALDO_DEUDA FROM CUENTAS WHERE CLIENTE_ID = :B1 binds=[2] filas=5
- resultado: return='D'
- cambios de estado: (sin cambios)

### Observación 421065dd (traffic, camino 35bede616b48)
- reloj (SYSDATE): 2026-01-06 13:39:07
- llamada: fn_categoria_riesgo(p_cliente_id=22)
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[22] filas=0
- resultado: return='X'
- cambios de estado: (sin cambios)

### Observación 4640dac4 (traffic, camino 35bede616b48)
- reloj (SYSDATE): 2026-02-05 09:29:53
- llamada: fn_categoria_riesgo(p_cliente_id=21)
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[21] filas=0
- resultado: return='X'
- cambios de estado: (sin cambios)

### Observación ff8f8faa (traffic, camino 35bede616b48)
- reloj (SYSDATE): 2026-03-09 14:04:40
- llamada: fn_categoria_riesgo(p_cliente_id=21)
- SQL ejecutado (traza 10046):
    1. SELECT SEGMENTO FROM CLIENTES WHERE ID = :B1 binds=[21] filas=0
- resultado: return='X'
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
