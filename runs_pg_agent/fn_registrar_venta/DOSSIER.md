# Dossier: fn_registrar_venta

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE fn_registrar_venta(p_cliente IN INTEGER, p_producto IN INTEGER, p_cantidad IN INTEGER, p_total OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE clientes (
  id NUMBER(10,0) NOT NULL,
  nombre VARCHAR2(80) NOT NULL,
  limite_credito NUMBER(14,2) NOT NULL,
  deuda NUMBER(14,2) NOT NULL,
  PRIMARY KEY (id)
)

TABLE descuentos (
  cantidad_desde NUMBER(10,0) NOT NULL,
  pct NUMBER(5,4) NOT NULL,
  PRIMARY KEY (cantidad_desde)
)

TABLE productos (
  id NUMBER(10,0) NOT NULL,
  nombre VARCHAR2(80) NOT NULL,
  precio NUMBER(12,2) NOT NULL,
  stock NUMBER(10,0) NOT NULL,
  activo VARCHAR2(1) NOT NULL,
  PRIMARY KEY (id)
)

TABLE ventas (
  id NUMBER(10,0) NOT NULL,
  cliente_id NUMBER(10,0) NOT NULL,
  producto_id NUMBER(10,0) NOT NULL,
  cantidad NUMBER(10,0) NOT NULL,
  total NUMBER(14,2) NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_ventas

## Corpus: 386 observations, 6 distinct paths according to the trace

| path | observations |
| --- | --- |
| bea623579970 | 112 |
| f73b77a726a5 | 95 |
| faef75ccf401 | 89 |
| f554f7c10750 | 44 |
| 1ede57f57024 | 33 |
| 9a533d61b2f8 | 13 |

## Representative sample

### Observation e3361d47 (traffic, path bea623579970)
- clock (SYSDATE): 2026-01-06 20:28:00; sequences start at: seq_ventas=44000
- call: fn_registrar_venta(p_cliente=27, p_producto=14, p_cantidad=50)
- prior state `clientes` (30 of 30 rows):
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=37919.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=75838.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=113757.00
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=227514.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=265433.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=341271.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=379190.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=92947.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=130866.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=168785.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=282542.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=320461.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=396299.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=34218.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=72137.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=147975.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=185894.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=223813.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=299651.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=337570.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=1, nombre='Producto 1', precio=9909.00, stock=13, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=39, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=52, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=65, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=104, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=12, nombre='Producto 12', precio=49018.00, stock=36, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=62, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=75, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=88, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=101, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=114, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=20, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=33, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=72, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=85, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=98, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=17, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=30, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=43, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=95, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=108, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[14] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[27] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[50] rows=1
    4. UPDATE ventas.productos SET stock = stock - p_cantidad WHERE id = p_producto binds=[14] rows=0
    5. UPDATE ventas.clientes SET deuda = deuda + p_total WHERE id = p_cliente binds=[27] rows=0
    6. INSERT INTO ventas.ventas (id, cliente_id, producto_id, cantidad, total) rows=0
- result: p_total=741664
- state changes: UPDATE clientes [27] deuda=965477.00; UPDATE productos [14] stock=12; INSERT ventas id=44000, cliente_id=27, producto_id=14, cantidad=50, total=741664.00

### Observation 4b773a4f (traffic, path bea623579970)
- clock (SYSDATE): 2026-01-27 15:36:00; sequences start at: seq_ventas=146000
- call: fn_registrar_venta(p_cliente=3, p_producto=2, p_cantidad=12)
- prior state `clientes` (30 of 30 rows):
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=113757.00
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=290646.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=665898.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=389317.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=773960.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=87464.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=720031.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=444831.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=275074.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=1086922.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=559366.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=600711.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=449488.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1528118.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=605583.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=2197507.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=281987.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=92, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=89, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=8, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=14, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=93, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=86, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=29, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=47, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=85, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=22, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=78, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=47, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=39, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[3] rows=1
    4. UPDATE ventas.productos SET stock = stock - p_cantidad WHERE id = p_producto binds=[2] rows=0
    5. UPDATE ventas.clientes SET deuda = deuda + p_total WHERE id = p_cliente binds=[1] rows=0
    6. INSERT INTO ventas.ventas (id, cliente_id, producto_id, cantidad, total) rows=0
- result: p_total=203239
- state changes: UPDATE clientes [3] deuda=316996.00; UPDATE productos [2] stock=14; INSERT ventas id=146000, cliente_id=3, producto_id=2, cantidad=12, total=203239.00

### Observation 227ec9e1 (traffic, path bea623579970)
- clock (SYSDATE): 2026-02-19 11:24:00; sequences start at: seq_ventas=246000
- call: fn_registrar_venta(p_cliente=7, p_producto=25, p_cantidad=1)
- prior state `clientes` (30 of 30 rows):
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=87464.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=695625.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=945219.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=424001.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=140806.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=453768.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=409480.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=2686238.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=861162.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=1220636.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=464025.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=820023.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=362088.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=235257.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=1857935.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=2655099.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=1664573.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1585587.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=328181.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=975567.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=1071840.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=53, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=16, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=2, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=67, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=30, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=0, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=2, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=110, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=13, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=46, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=44, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=57, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[3] rows=1
    4. UPDATE ventas.productos SET stock = stock - p_cantidad WHERE id = p_producto binds=[2] rows=0
    5. UPDATE ventas.clientes SET deuda = deuda + p_total WHERE id = p_cliente binds=[1] rows=0
    6. INSERT INTO ventas.ventas (id, cliente_id, producto_id, cantidad, total) rows=0
- result: p_total=7965
- state changes: UPDATE clientes [7] deuda=2694203.00; UPDATE productos [25] stock=22; INSERT ventas id=246000, cliente_id=7, producto_id=25, cantidad=1, total=7965.00

### Observation 698d435b (traffic, path f73b77a726a5)
- clock (SYSDATE): 2026-01-05 16:07:00; sequences start at: seq_ventas=40000
- call: fn_registrar_venta(p_cliente=26, p_producto=10, p_cantidad=60)
- prior state `productos` (40 of 40 rows):
    id=1, nombre='Producto 1', precio=9909.00, stock=13, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=39, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=52, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=65, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=104, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=12, nombre='Producto 12', precio=49018.00, stock=36, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=62, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=75, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=88, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=101, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=114, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=20, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=33, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=72, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=85, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=98, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=17, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=30, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=43, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=95, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=108, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[10] rows=1
- result: ERROR -20003: Stock insuficiente
- state changes: (no changes)

### Observation c85f773d (traffic, path f73b77a726a5)
- clock (SYSDATE): 2026-02-07 15:45:00; sequences start at: seq_ventas=193000
- call: fn_registrar_venta(p_cliente=31, p_producto=28, p_cantidad=50)
- prior state `productos` (40 of 40 rows):
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=89, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=14, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=29, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=47, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=22, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=47, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=73, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=77, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=2, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=85, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=38, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=91, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
- result: ERROR -20003: Stock insuficiente
- state changes: (no changes)

### Observation 4b16114d (traffic, path f73b77a726a5)
- clock (SYSDATE): 2026-03-03 16:08:00; sequences start at: seq_ventas=305000
- call: fn_registrar_venta(p_cliente=28, p_producto=30, p_cantidad=12)
- prior state `productos` (40 of 40 rows):
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=2, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=67, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=0, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=2, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=13, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=46, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=44, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=22, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=29, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=37, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=103, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=52, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=116, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=7, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
- result: ERROR -20003: Stock insuficiente
- state changes: (no changes)

### Observation 328ad1e5 (traffic, path faef75ccf401)
- clock (SYSDATE): 2026-01-05 09:08:00; sequences start at: seq_ventas=41000
- call: fn_registrar_venta(p_cliente=8, p_producto=35, p_cantidad=3)
- prior state `clientes` (30 of 30 rows):
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=37919.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=75838.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=113757.00
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=227514.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=265433.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=341271.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=379190.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=92947.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=130866.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=168785.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=282542.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=320461.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=396299.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=34218.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=72137.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=147975.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=185894.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=223813.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=299651.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=337570.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=1, nombre='Producto 1', precio=9909.00, stock=13, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=39, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=52, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=65, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=104, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=12, nombre='Producto 12', precio=49018.00, stock=36, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=62, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=75, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=88, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=101, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=114, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=20, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=33, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=72, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=85, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=98, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=17, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=30, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=43, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=95, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=108, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[35] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[8] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[3] rows=1
- result: ERROR -20005: Limite de credito excedido
- state changes: (no changes)

### Observation ba1cb826 (traffic, path faef75ccf401)
- clock (SYSDATE): 2026-01-24 10:01:00; sequences start at: seq_ventas=131000
- call: fn_registrar_venta(p_cliente=4, p_producto=23, p_cantidad=50)
- prior state `clientes` (30 of 30 rows):
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=113757.00
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=344853.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=290646.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=665898.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=389317.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=197085.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=773960.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=87464.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=720031.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=444831.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=275074.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=461445.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=1086922.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=559366.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1070670.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=521291.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=1644242.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=85, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=92, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=89, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=71, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=8, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=14, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=113, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=93, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=86, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=29, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=47, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=20, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=85, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=22, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[3] rows=1
- result: ERROR -20005: Limite de credito excedido
- state changes: (no changes)

### Observation 970de9b6 (traffic, path faef75ccf401)
- clock (SYSDATE): 2026-03-02 10:07:00; sequences start at: seq_ventas=301000
- call: fn_registrar_venta(p_cliente=1, p_producto=17, p_cantidad=60)
- prior state `clientes` (30 of 30 rows):
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=695625.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=140806.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=453768.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=1220636.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=464025.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=362088.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=1857935.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=2655099.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1585587.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=328181.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=975567.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=1071840.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=2694203.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=274412.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=2605149.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=980177.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=135070.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=961103.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=434741.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=828960.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=495497.00
- prior state `descuentos` (4 of 4 rows):
    cantidad_desde=1, pct=0.0000
    cantidad_desde=10, pct=0.0500
    cantidad_desde=50, pct=0.1200
    cantidad_desde=200, pct=0.1800
- prior state `productos` (40 of 40 rows):
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=2, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=67, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=0, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=2, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=13, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=46, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=44, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=22, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=29, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=37, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=103, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=52, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=116, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=7, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=1
    3. SELECT pct FROM ventas.descuentos binds=[3] rows=1
- result: ERROR -20005: Limite de credito excedido
- state changes: (no changes)

### Observation 4e87de11 (traffic, path f554f7c10750)
- clock (SYSDATE): 2026-01-08 13:21:00; sequences start at: seq_ventas=53000
- call: fn_registrar_venta(p_cliente=19, p_producto=22, p_cantidad=50)
- prior state `productos` (40 of 40 rows):
    id=1, nombre='Producto 1', precio=9909.00, stock=13, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=39, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=52, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=65, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=104, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=12, nombre='Producto 12', precio=49018.00, stock=36, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=75, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=88, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=101, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=114, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=20, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=33, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=72, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=85, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=17, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=30, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=95, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=108, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=90, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=42, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
- result: ERROR -20002: Producto no disponible
- state changes: (no changes)

### Observation 534a4239 (traffic, path f554f7c10750)
- clock (SYSDATE): 2026-02-12 15:30:00; sequences start at: seq_ventas=213000
- call: fn_registrar_venta(p_cliente=16, p_producto=42, p_cantidad=5)
- prior state `productos` (40 of 40 rows):
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=14, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=47, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=47, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=77, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=2, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=31, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=87, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=53, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=16, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=19, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=0
- result: ERROR -20002: Producto no disponible
- state changes: (no changes)

### Observation fb24a631 (traffic, path f554f7c10750)
- clock (SYSDATE): 2026-03-02 13:36:00; sequences start at: seq_ventas=300000
- call: fn_registrar_venta(p_cliente=15, p_producto=42, p_cantidad=2)
- prior state `productos` (40 of 40 rows):
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=2, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=67, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=0, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=2, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=13, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=46, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=44, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=22, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=29, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=37, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=103, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=52, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=116, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=7, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=0
- result: ERROR -20002: Producto no disponible
- state changes: (no changes)

### Observation ddae4333 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-07 14:08:00; sequences start at: seq_ventas=49000
- call: fn_registrar_venta(p_cliente=14, p_producto=10, p_cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation 63c05611 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-02-12 09:23:00; sequences start at: seq_ventas=210000
- call: fn_registrar_venta(p_cliente=32, p_producto=2, p_cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation bea3f183 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-03-01 10:08:00; sequences start at: seq_ventas=296000
- call: fn_registrar_venta(p_cliente=11, p_producto=31, p_cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation 25c8d9be (traffic, path 9a533d61b2f8)
- clock (SYSDATE): 2026-01-15 09:04:00; sequences start at: seq_ventas=85000
- call: fn_registrar_venta(p_cliente=31, p_producto=10, p_cantidad=5)
- prior state `clientes` (30 of 30 rows):
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=37919.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=113757.00
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=227514.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=379190.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=396299.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=72137.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=337570.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=965477.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=176264.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=344853.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=290646.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=410808.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=665898.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=348669.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=656619.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=389317.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=670921.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=197085.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=325178.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=773960.00
- prior state `productos` (40 of 40 rows):
    id=1, nombre='Producto 1', precio=9909.00, stock=13, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=26, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=52, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=65, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=13, nombre='Producto 13', precio=8937.00, stock=49, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=88, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=114, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=23, nombre='Producto 23', precio=40127.00, stock=59, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=30, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=95, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=108, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=42, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=85, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=92, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=89, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=55, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=71, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=35, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=17, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=25, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=0
- result: ERROR -20004: Cliente no existe
- state changes: (no changes)

### Observation 88275b7a (traffic, path 9a533d61b2f8)
- clock (SYSDATE): 2026-01-27 17:21:00; sequences start at: seq_ventas=147000
- call: fn_registrar_venta(p_cliente=31, p_producto=27, p_cantidad=1)
- prior state `clientes` (30 of 30 rows):
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=189595.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=17109.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=244623.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=110056.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=290646.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=665898.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=389317.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=773960.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=87464.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=720031.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=444831.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=275074.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=1086922.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=559366.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=600711.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=449488.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1528118.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=605583.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=2197507.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=281987.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=316996.00
- prior state `productos` (40 of 40 rows):
    id=6, nombre='Producto 6', precio=49504.00, stock=78, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=91, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=117, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=10, activo='S'
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=19, nombre='Producto 19', precio=8451.00, stock=7, activo='S'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=27, nombre='Producto 27', precio=23803.00, stock=111, activo='S'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=56, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=34, nombre='Producto 34', precio=31236.00, stock=82, activo='S'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=14, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=27, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=40, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=92, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=89, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=25, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=8, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=14, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=93, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=86, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=29, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=47, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=85, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=22, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=23, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=78, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=47, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=39, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=14, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=0
- result: ERROR -20004: Cliente no existe
- state changes: (no changes)

### Observation 54aff19f (traffic, path 9a533d61b2f8)
- clock (SYSDATE): 2026-03-07 19:04:00; sequences start at: seq_ventas=319000
- call: fn_registrar_venta(p_cliente=31, p_producto=9, p_cantidad=1)
- prior state `clientes` (30 of 30 rows):
    id=4, nombre='Cliente 4', limite_credito=200000.00, deuda=151676.00
    id=8, nombre='Cliente 8', limite_credito=200000.00, deuda=303352.00
    id=12, nombre='Cliente 12', limite_credito=200000.00, deuda=55028.00
    id=16, nombre='Cliente 16', limite_credito=200000.00, deuda=206704.00
    id=20, nombre='Cliente 20', limite_credito=200000.00, deuda=358380.00
    id=28, nombre='Cliente 28', limite_credito=200000.00, deuda=261732.00
    id=26, nombre='Cliente 26', limite_credito=1000000.00, deuda=730944.00
    id=14, nombre='Cliente 14', limite_credito=1000000.00, deuda=466400.00
    id=29, nombre='Cliente 29', limite_credito=500000.00, deuda=426979.00
    id=2, nombre='Cliente 2', limite_credito=1000000.00, deuda=695625.00
    id=21, nombre='Cliente 21', limite_credito=500000.00, deuda=453768.00
    id=3, nombre='Cliente 3', limite_credito=3000000.00, deuda=1220636.00
    id=13, nombre='Cliente 13', limite_credito=500000.00, deuda=464025.00
    id=17, nombre='Cliente 17', limite_credito=500000.00, deuda=362088.00
    id=19, nombre='Cliente 19', limite_credito=3000000.00, deuda=1857935.00
    id=23, nombre='Cliente 23', limite_credito=3000000.00, deuda=2655099.00
    id=15, nombre='Cliente 15', limite_credito=3000000.00, deuda=1585587.00
    id=25, nombre='Cliente 25', limite_credito=500000.00, deuda=328181.00
    id=18, nombre='Cliente 18', limite_credito=1000000.00, deuda=975567.00
    id=7, nombre='Cliente 7', limite_credito=3000000.00, deuda=2694203.00
    id=5, nombre='Cliente 5', limite_credito=500000.00, deuda=274412.00
    id=27, nombre='Cliente 27', limite_credito=3000000.00, deuda=2605149.00
    id=22, nombre='Cliente 22', limite_credito=1000000.00, deuda=980177.00
    id=1, nombre='Cliente 1', limite_credito=500000.00, deuda=135070.00
    id=30, nombre='Cliente 30', limite_credito=1000000.00, deuda=961103.00
    id=6, nombre='Cliente 6', limite_credito=1000000.00, deuda=434741.00
    id=10, nombre='Cliente 10', limite_credito=1000000.00, deuda=828960.00
    id=9, nombre='Cliente 9', limite_credito=500000.00, deuda=495497.00
    id=11, nombre='Cliente 11', limite_credito=3000000.00, deuda=1109235.00
    id=24, nombre='Cliente 24', limite_credito=200000.00, deuda=149257.00
- prior state `productos` (40 of 40 rows):
    id=11, nombre='Producto 11', precio=41099.00, stock=23, activo='N'
    id=22, nombre='Producto 22', precio=32208.00, stock=46, activo='N'
    id=28, nombre='Producto 28', precio=31722.00, stock=4, activo='S'
    id=33, nombre='Producto 33', precio=23317.00, stock=69, activo='N'
    id=37, nombre='Producto 37', precio=6993.00, stock=1, activo='S'
    id=14, nombre='Producto 14', precio=16856.00, stock=12, activo='S'
    id=31, nombre='Producto 31', precio=7479.00, stock=12, activo='S'
    id=19, nombre='Producto 19', precio=8451.00, stock=6, activo='S'
    id=29, nombre='Producto 29', precio=39641.00, stock=7, activo='S'
    id=3, nombre='Producto 3', precio=25747.00, stock=38, activo='S'
    id=4, nombre='Producto 4', precio=33666.00, stock=2, activo='S'
    id=5, nombre='Producto 5', precio=41585.00, stock=63, activo='S'
    id=21, nombre='Producto 21', precio=24289.00, stock=17, activo='S'
    id=24, nombre='Producto 24', precio=48046.00, stock=68, activo='S'
    id=18, nombre='Producto 18', precio=48532.00, stock=101, activo='S'
    id=32, nombre='Producto 32', precio=15398.00, stock=36, activo='S'
    id=1, nombre='Producto 1', precio=9909.00, stock=5, activo='S'
    id=2, nombre='Producto 2', precio=17828.00, stock=4, activo='S'
    id=36, nombre='Producto 36', precio=47074.00, stock=84, activo='S'
    id=8, nombre='Producto 8', precio=17342.00, stock=90, activo='S'
    id=34, nombre='Producto 34', precio=31236.00, stock=81, activo='S'
    id=10, nombre='Producto 10', precio=33180.00, stock=5, activo='S'
    id=40, nombre='Producto 40', precio=30750.00, stock=39, activo='S'
    id=30, nombre='Producto 30', precio=47560.00, stock=9, activo='S'
    id=7, nombre='Producto 7', precio=9423.00, stock=89, activo='S'
    id=16, nombre='Producto 16', precio=32694.00, stock=84, activo='S'
    id=20, nombre='Producto 20', precio=16370.00, stock=2, activo='S'
    id=17, nombre='Producto 17', precio=40613.00, stock=67, activo='S'
    id=39, nombre='Producto 39', precio=22831.00, stock=0, activo='S'
    id=38, nombre='Producto 38', precio=14912.00, stock=2, activo='S'
    id=12, nombre='Producto 12', precio=49018.00, stock=13, activo='S'
    id=15, nombre='Producto 15', precio=24775.00, stock=46, activo='S'
    id=23, nombre='Producto 23', precio=40127.00, stock=44, activo='S'
    id=25, nombre='Producto 25', precio=7965.00, stock=22, activo='S'
    id=35, nombre='Producto 35', precio=39155.00, stock=29, activo='S'
    id=6, nombre='Producto 6', precio=49504.00, stock=37, activo='S'
    id=27, nombre='Producto 27', precio=23803.00, stock=103, activo='S'
    id=26, nombre='Producto 26', precio=15884.00, stock=52, activo='S'
    id=9, nombre='Producto 9', precio=25261.00, stock=116, activo='S'
    id=13, nombre='Producto 13', precio=8937.00, stock=7, activo='S'
- executed SQL (10046 trace):
    1. SELECT * FROM ventas.productos WHERE id = p_producto binds=[2] rows=1
    2. SELECT * FROM ventas.clientes WHERE id = p_cliente binds=[1] rows=0
- result: ERROR -20004: Cliente no existe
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
- `db.session_get("name", default)` / `db.session_set("name", value)` -> package (session)
  state, like Oracle package globals: it starts empty on every new database session, carries
  over between calls of the same session (observations show `session` and `step`), is shared
  by all routines of the same package, and is NOT undone when a call fails. The default
  fixes the variable's type (e.g. `db.session_get("total", 0)`).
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
