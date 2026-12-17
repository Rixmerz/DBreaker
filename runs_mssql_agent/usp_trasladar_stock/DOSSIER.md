# Dossier: usp_trasladar_stock

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE usp_trasladar_stock(origen IN INTEGER, destino IN INTEGER, producto IN INTEGER, cantidad IN INTEGER, saldo_origen OUT INTEGER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE capacidades (
  bodega NUMBER(10,0) NOT NULL,
  max_unidades NUMBER(10,0) NOT NULL,
  PRIMARY KEY (bodega)
)

TABLE stock (
  bodega NUMBER(10,0) NOT NULL,
  producto NUMBER(10,0) NOT NULL,
  cantidad NUMBER(10,0) NOT NULL,
  PRIMARY KEY (bodega, producto)
)

TABLE traslados (
  id NUMBER(10,0) NOT NULL,
  origen NUMBER(10,0) NOT NULL,
  destino NUMBER(10,0) NOT NULL,
  producto NUMBER(10,0) NOT NULL,
  cantidad NUMBER(10,0) NOT NULL,
  urgente VARCHAR2(1) NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_traslados

## Corpus: 218 observations, 7 distinct paths according to the trace

| path | observations |
| --- | --- |
| 63be65b291bc | 84 |
| c8309dbda586 | 43 |
| e83acf9d3fb6 | 36 |
| 1ede57f57024 | 19 |
| 2dab4d5df5cf | 19 |
| 49cdf10bf52c | 12 |
| d1bb14c3323f | 5 |

## Representative sample

### Observation ea896fdb (traffic, path 63be65b291bc)
- clock (SYSDATE): 2026-01-06 09:45:00; sequences start at: seq_traslados=56000
- call: usp_trasladar_stock(origen=5, destino=2, producto=6, cantidad=1)
- prior state `stock` (26 of 26 rows):
    bodega=1, producto=1, cantidad=48
    bodega=1, producto=2, cantidad=54
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=116
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=85
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=118
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=149
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=5
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=45
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=0
- result: ERROR -20003: Stock insuficiente en origen
- state changes: (no changes)

### Observation a814ac43 (traffic, path 63be65b291bc)
- clock (SYSDATE): 2026-02-03 14:49:00; sequences start at: seq_traslados=130000
- call: usp_trasladar_stock(origen=5, destino=3, producto=7, cantidad=10)
- prior state `stock` (29 of 29 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=11
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=123
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=102
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=2
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=2
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=42
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=0
- result: ERROR -20003: Stock insuficiente en origen
- state changes: (no changes)

### Observation 6f9b4ab0 (traffic, path 63be65b291bc)
- clock (SYSDATE): 2026-03-02 10:54:00; sequences start at: seq_traslados=193000
- call: usp_trasladar_stock(origen=4, destino=1, producto=4, cantidad=40)
- prior state `stock` (29 of 29 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=32
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=50
    bodega=1, producto=5, cantidad=97
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=53
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=278
    bodega=2, producto=4, cantidad=204
    bodega=2, producto=5, cantidad=109
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=22
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=14
    bodega=3, producto=5, cantidad=186
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=62
    bodega=3, producto=8, cantidad=17
    bodega=4, producto=2, cantidad=0
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=18
    bodega=4, producto=7, cantidad=40
    bodega=4, producto=8, cantidad=36
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: ERROR -20003: Stock insuficiente en origen
- state changes: (no changes)

### Observation 5f61e1d8 (traffic, path c8309dbda586)
- clock (SYSDATE): 2026-01-05 14:28:00; sequences start at: seq_traslados=52000
- call: usp_trasladar_stock(origen=2, destino=1, producto=7, cantidad=2)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (26 of 26 rows):
    bodega=1, producto=1, cantidad=48
    bodega=1, producto=2, cantidad=54
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=114
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=85
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=118
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=151
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=5
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=45
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=1
    6. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    7. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=149
- state changes: UPDATE stock [1, 7] cantidad=116; UPDATE stock [2, 7] cantidad=149; INSERT traslados id=52000, origen=2, destino=1, producto=7, cantidad=2, urgente='N'

### Observation 3e4194f0 (traffic, path c8309dbda586)
- clock (SYSDATE): 2026-02-12 14:32:00; sequences start at: seq_traslados=152000
- call: usp_trasladar_stock(origen=1, destino=4, producto=5, cantidad=5)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (29 of 29 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=9
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=204
    bodega=2, producto=5, cantidad=109
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=2
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=55
    bodega=3, producto=5, cantidad=186
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=2
    bodega=3, producto=8, cantidad=17
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=42
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=1
    6. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    7. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=87
- state changes: UPDATE stock [1, 5] cantidad=87; UPDATE stock [4, 5] cantidad=28; INSERT traslados id=152000, origen=1, destino=4, producto=5, cantidad=5, urgente='N'

### Observation c751d36a (traffic, path c8309dbda586)
- clock (SYSDATE): 2026-03-07 14:31:00; sequences start at: seq_traslados=206000
- call: usp_trasladar_stock(origen=3, destino=1, producto=4, cantidad=1)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (30 of 30 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=32
    bodega=1, producto=3, cantidad=30
    bodega=1, producto=4, cantidad=50
    bodega=1, producto=5, cantidad=97
    bodega=1, producto=6, cantidad=113
    bodega=1, producto=7, cantidad=52
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=278
    bodega=2, producto=3, cantidad=40
    bodega=2, producto=4, cantidad=204
    bodega=2, producto=5, cantidad=109
    bodega=2, producto=6, cantidad=130
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=22
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=14
    bodega=3, producto=5, cantidad=186
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=62
    bodega=3, producto=8, cantidad=17
    bodega=4, producto=2, cantidad=0
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=18
    bodega=4, producto=7, cantidad=41
    bodega=4, producto=8, cantidad=36
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=1
    6. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    7. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=13
- state changes: UPDATE stock [1, 4] cantidad=51; UPDATE stock [3, 4] cantidad=13; INSERT traslados id=206000, origen=3, destino=1, producto=4, cantidad=1, urgente='N'

### Observation 8dc10f74 (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-01-05 17:05:00; sequences start at: seq_traslados=50000
- call: usp_trasladar_stock(origen=5, destino=5, producto=6, cantidad=1)
- executed SQL: (none)
- result: ERROR -20002: Origen igual a destino
- state changes: (no changes)

### Observation cd6d8a1f (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-02-04 13:10:00; sequences start at: seq_traslados=131000
- call: usp_trasladar_stock(origen=4, destino=4, producto=4, cantidad=40)
- executed SQL: (none)
- result: ERROR -20002: Origen igual a destino
- state changes: (no changes)

### Observation 70db08ff (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-03-14 11:42:00; sequences start at: seq_traslados=222000
- call: usp_trasladar_stock(origen=5, destino=5, producto=1, cantidad=1)
- executed SQL: (none)
- result: ERROR -20002: Origen igual a destino
- state changes: (no changes)

### Observation b9d1246e (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-06 14:04:00; sequences start at: seq_traslados=55000
- call: usp_trasladar_stock(origen=1, destino=1, producto=6, cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation 58f48bb4 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-17 08:33:00; sequences start at: seq_traslados=88000
- call: usp_trasladar_stock(origen=2, destino=1, producto=4, cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation 2b50f916 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-02-14 11:47:00; sequences start at: seq_traslados=157000
- call: usp_trasladar_stock(origen=4, destino=2, producto=1, cantidad=0)
- executed SQL: (none)
- result: ERROR -20001: Cantidad invalida
- state changes: (no changes)

### Observation e3bcf28c (traffic, path 2dab4d5df5cf)
- clock (SYSDATE): 2026-01-07 12:44:00; sequences start at: seq_traslados=58000
- call: usp_trasladar_stock(origen=2, destino=5, producto=1, cantidad=20)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (27 of 27 rows):
    bodega=1, producto=1, cantidad=48
    bodega=1, producto=2, cantidad=54
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=1
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=116
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=85
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=117
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=149
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=5
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=45
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=0
- result: ERROR -20004: Bodega destino no existe
- state changes: (no changes)

### Observation 6daf3b3a (traffic, path 2dab4d5df5cf)
- clock (SYSDATE): 2026-02-05 11:29:00; sequences start at: seq_traslados=135000
- call: usp_trasladar_stock(origen=3, destino=5, producto=6, cantidad=1)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (29 of 29 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=11
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=123
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=102
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=2
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=2
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=42
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=0
- result: ERROR -20004: Bodega destino no existe
- state changes: (no changes)

### Observation 3bf81104 (traffic, path 2dab4d5df5cf)
- clock (SYSDATE): 2026-03-04 09:00:00; sequences start at: seq_traslados=198000
- call: usp_trasladar_stock(origen=2, destino=5, producto=2, cantidad=1)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (29 of 29 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=32
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=50
    bodega=1, producto=5, cantidad=97
    bodega=1, producto=6, cantidad=113
    bodega=1, producto=7, cantidad=53
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=278
    bodega=2, producto=4, cantidad=204
    bodega=2, producto=5, cantidad=109
    bodega=2, producto=6, cantidad=130
    bodega=2, producto=7, cantidad=155
    bodega=2, producto=8, cantidad=22
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=14
    bodega=3, producto=5, cantidad=186
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=62
    bodega=3, producto=8, cantidad=17
    bodega=4, producto=2, cantidad=0
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=18
    bodega=4, producto=7, cantidad=40
    bodega=4, producto=8, cantidad=36
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=0
- result: ERROR -20004: Bodega destino no existe
- state changes: (no changes)

### Observation 0aeb60a0 (traffic, path 49cdf10bf52c)
- clock (SYSDATE): 2026-01-05 15:33:00; sequences start at: seq_traslados=51000
- call: usp_trasladar_stock(origen=1, destino=4, producto=7, cantidad=20)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (26 of 26 rows):
    bodega=1, producto=1, cantidad=48
    bodega=1, producto=2, cantidad=54
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=114
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=85
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=118
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=151
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=5
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=45
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
- result: ERROR -20005: Capacidad de destino excedida
- state changes: (no changes)

### Observation 64c67534 (traffic, path 49cdf10bf52c)
- clock (SYSDATE): 2026-01-20 14:04:00; sequences start at: seq_traslados=93000
- call: usp_trasladar_stock(origen=2, destino=4, producto=7, cantidad=100)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (27 of 27 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=44
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=6
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=112
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=44
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
- result: ERROR -20005: Capacidad de destino excedida
- state changes: (no changes)

### Observation 214135ff (traffic, path 49cdf10bf52c)
- clock (SYSDATE): 2026-02-02 09:09:00; sequences start at: seq_traslados=125000
- call: usp_trasladar_stock(origen=4, destino=3, producto=5, cantidad=10)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (28 of 28 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=11
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=102
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=2
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=42
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
- result: ERROR -20005: Capacidad de destino excedida
- state changes: (no changes)

### Observation 36487e4c (traffic, path d1bb14c3323f)
- clock (SYSDATE): 2026-01-06 13:33:00; sequences start at: seq_traslados=57000
- call: usp_trasladar_stock(origen=2, destino=1, producto=4, cantidad=1)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (26 of 26 rows):
    bodega=1, producto=1, cantidad=48
    bodega=1, producto=2, cantidad=54
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=116
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=85
    bodega=2, producto=2, cantidad=96
    bodega=2, producto=4, cantidad=118
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=149
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=5
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=170
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=12
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=45
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=0
    6. INSERT INTO dbo.stock (bodega, producto, cantidad) VALUES (@destino, @producto, @cantidad) rows=1
    7. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    8. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=117
- state changes: INSERT stock bodega=1, producto=4, cantidad=1; UPDATE stock [2, 4] cantidad=117; INSERT traslados id=57000, origen=2, destino=1, producto=4, cantidad=1, urgente='N'

### Observation ed04e22f (traffic, path d1bb14c3323f)
- clock (SYSDATE): 2026-01-31 16:32:00; sequences start at: seq_traslados=124000
- call: usp_trasladar_stock(origen=4, destino=3, producto=7, cantidad=2)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (27 of 27 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=11
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=102
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=44
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=0
    6. INSERT INTO dbo.stock (bodega, producto, cantidad) VALUES (@destino, @producto, @cantidad) rows=1
    7. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    8. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=42
- state changes: INSERT stock bodega=3, producto=7, cantidad=2; UPDATE stock [4, 7] cantidad=42; INSERT traslados id=124000, origen=4, destino=3, producto=7, cantidad=2, urgente='N'

### Observation 09762c5c (traffic, path d1bb14c3323f)
- clock (SYSDATE): 2026-02-03 17:29:00; sequences start at: seq_traslados=127000
- call: usp_trasladar_stock(origen=1, destino=2, producto=8, cantidad=2)
- prior state `capacidades` (4 of 4 rows):
    bodega=1, max_unidades=5000
    bodega=2, max_unidades=1200
    bodega=3, max_unidades=800
    bodega=4, max_unidades=300
- prior state `stock` (28 of 28 rows):
    bodega=1, producto=1, cantidad=68
    bodega=1, producto=2, cantidad=42
    bodega=1, producto=3, cantidad=70
    bodega=1, producto=4, cantidad=11
    bodega=1, producto=5, cantidad=92
    bodega=1, producto=6, cantidad=103
    bodega=1, producto=7, cantidad=111
    bodega=1, producto=8, cantidad=125
    bodega=2, producto=1, cantidad=65
    bodega=2, producto=2, cantidad=118
    bodega=2, producto=4, cantidad=102
    bodega=2, producto=5, cantidad=129
    bodega=2, producto=6, cantidad=140
    bodega=2, producto=7, cantidad=155
    bodega=3, producto=1, cantidad=122
    bodega=3, producto=2, cantidad=15
    bodega=3, producto=3, cantidad=144
    bodega=3, producto=4, cantidad=155
    bodega=3, producto=5, cantidad=166
    bodega=3, producto=6, cantidad=177
    bodega=3, producto=7, cantidad=2
    bodega=3, producto=8, cantidad=19
    bodega=4, producto=2, cantidad=150
    bodega=4, producto=3, cantidad=1
    bodega=4, producto=4, cantidad=17
    bodega=4, producto=5, cantidad=23
    bodega=4, producto=7, cantidad=42
    bodega=4, producto=8, cantidad=56
- executed SQL (10046 trace):
    1. SELECT @disp = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
    2. SELECT @max = max_unidades FROM dbo.capacidades WHERE bodega = @destino rows=1
    3. SELECT @ocupado = ISNULL(SUM(cantidad), 0) FROM dbo.stock WHERE bodega = @destino rows=1
    4. UPDATE dbo.stock SET cantidad = cantidad - @cantidad WHERE bodega = @origen AND producto = @producto rows=1
    5. UPDATE dbo.stock SET cantidad = cantidad + @cantidad WHERE bodega = @destino AND producto = @producto rows=0
    6. INSERT INTO dbo.stock (bodega, producto, cantidad) VALUES (@destino, @producto, @cantidad) rows=1
    7. INSERT INTO dbo.traslados (id, origen, destino, producto, cantidad, urgente) VALUES (NEXT VALUE FOR dbo.seq_traslados, @origen, @destino, @producto, @cantidad, @urg) rows=1
    8. SELECT @saldo_origen = cantidad FROM dbo.stock WHERE bodega = @origen AND producto = @producto rows=1
- result: saldo_origen=123
- state changes: INSERT stock bodega=2, producto=8, cantidad=2; UPDATE stock [1, 8] cantidad=123; INSERT traslados id=127000, origen=1, destino=2, producto=8, cantidad=2, urgente='N'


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
