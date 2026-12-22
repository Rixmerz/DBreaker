# Dossier: usp_transfer_stock

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE usp_transfer_stock(origin IN INTEGER, destination IN INTEGER, product IN INTEGER, quantity IN INTEGER, origin_balance OUT INTEGER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE capacities (
  warehouse NUMBER(10,0) NOT NULL,
  max_units NUMBER(10,0) NOT NULL,
  PRIMARY KEY (warehouse)
)

TABLE stock (
  warehouse NUMBER(10,0) NOT NULL,
  product NUMBER(10,0) NOT NULL,
  quantity NUMBER(10,0) NOT NULL,
  PRIMARY KEY (warehouse, product)
)

TABLE stock_transfers (
  id NUMBER(10,0) NOT NULL,
  origin NUMBER(10,0) NOT NULL,
  destination NUMBER(10,0) NOT NULL,
  product NUMBER(10,0) NOT NULL,
  quantity NUMBER(10,0) NOT NULL,
  urgent VARCHAR2(1) NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_stock_transfers

## Corpus: 233 observations, 7 distinct paths according to the trace

| path | observations |
| --- | --- |
| d648ffbc4a55 | 88 |
| 60356ff6c78d | 47 |
| e83acf9d3fb6 | 36 |
| 1ede57f57024 | 21 |
| 976a12920ae3 | 20 |
| 49e15354f856 | 15 |
| 880130515c0c | 6 |

## Representative sample

### Observation ea896fdb (traffic, path d648ffbc4a55)
- clock (SYSDATE): 2026-01-06 09:45:00; sequences start at: seq_stock_transfers=56000
- call: usp_transfer_stock(origin=5, destination=2, product=6, quantity=1)
- prior state `stock` (26 of 26 rows):
    warehouse=1, product=1, quantity=48
    warehouse=1, product=2, quantity=54
    warehouse=1, product=3, quantity=70
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=116
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=85
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=118
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=149
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=5
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=45
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=0
- result: ERROR -20003: Insufficient stock at origin
- state changes: (no changes)

### Observation b41ce0c0 (traffic, path d648ffbc4a55)
- clock (SYSDATE): 2026-02-04 10:35:00; sequences start at: seq_stock_transfers=132000
- call: usp_transfer_stock(origin=5, destination=3, product=6, quantity=10)
- prior state `stock` (29 of 29 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=42
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=11
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=111
    warehouse=1, product=8, quantity=123
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=118
    warehouse=2, product=4, quantity=102
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=2
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=2
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=150
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=42
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=0
- result: ERROR -20003: Insufficient stock at origin
- state changes: (no changes)

### Observation 9c2e66be (traffic, path d648ffbc4a55)
- clock (SYSDATE): 2026-03-03 13:29:00; sequences start at: seq_stock_transfers=195000
- call: usp_transfer_stock(origin=1, destination=2, product=5, quantity=100)
- prior state `stock` (29 of 29 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=32
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=50
    warehouse=1, product=5, quantity=97
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=53
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=278
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=109
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=22
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=14
    warehouse=3, product=5, quantity=186
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=62
    warehouse=3, product=8, quantity=17
    warehouse=4, product=2, quantity=0
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=18
    warehouse=4, product=7, quantity=40
    warehouse=4, product=8, quantity=36
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: ERROR -20003: Insufficient stock at origin
- state changes: (no changes)

### Observation 5f61e1d8 (traffic, path 60356ff6c78d)
- clock (SYSDATE): 2026-01-05 14:28:00; sequences start at: seq_stock_transfers=52000
- call: usp_transfer_stock(origin=2, destination=1, product=7, quantity=2)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (26 of 26 rows):
    warehouse=1, product=1, quantity=48
    warehouse=1, product=2, quantity=54
    warehouse=1, product=3, quantity=70
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=114
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=85
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=118
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=151
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=5
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=45
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=1
    6. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    7. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=149
- state changes: UPDATE stock [1, 7] quantity=116; UPDATE stock [2, 7] quantity=149; INSERT stock_transfers id=52000, origin=2, destination=1, product=7, quantity=2, urgent='N'

### Observation 906aa717 (traffic, path 60356ff6c78d)
- clock (SYSDATE): 2026-02-14 17:43:00; sequences start at: seq_stock_transfers=156000
- call: usp_transfer_stock(origin=4, destination=2, product=2, quantity=150)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (29 of 29 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=42
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=9
    warehouse=1, product=5, quantity=87
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=111
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=118
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=109
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=2
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=55
    warehouse=3, product=5, quantity=186
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=2
    warehouse=3, product=8, quantity=17
    warehouse=4, product=2, quantity=150
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=28
    warehouse=4, product=7, quantity=42
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=1
    6. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    7. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=0
- state changes: UPDATE stock [2, 2] quantity=268; UPDATE stock [4, 2] quantity=0; INSERT stock_transfers id=156000, origin=4, destination=2, product=2, quantity=150, urgent='Y'

### Observation ca50d580 (traffic, path 60356ff6c78d)
- clock (SYSDATE): 2026-03-11 08:06:00; sequences start at: seq_stock_transfers=214000
- call: usp_transfer_stock(origin=3, destination=4, product=4, quantity=2)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (30 of 30 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=32
    warehouse=1, product=3, quantity=30
    warehouse=1, product=4, quantity=51
    warehouse=1, product=5, quantity=97
    warehouse=1, product=6, quantity=118
    warehouse=1, product=7, quantity=52
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=278
    warehouse=2, product=3, quantity=40
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=109
    warehouse=2, product=6, quantity=125
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=22
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=13
    warehouse=3, product=5, quantity=186
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=62
    warehouse=3, product=8, quantity=17
    warehouse=4, product=2, quantity=0
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=18
    warehouse=4, product=7, quantity=41
    warehouse=4, product=8, quantity=36
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=1
    6. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    7. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=11
- state changes: UPDATE stock [3, 4] quantity=11; UPDATE stock [4, 4] quantity=19; INSERT stock_transfers id=214000, origin=3, destination=4, product=4, quantity=2, urgent='N'

### Observation 8dc10f74 (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-01-05 17:05:00; sequences start at: seq_stock_transfers=50000
- call: usp_transfer_stock(origin=5, destination=5, product=6, quantity=1)
- executed SQL: (none)
- result: ERROR -20002: Origin equals destination
- state changes: (no changes)

### Observation cd6d8a1f (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-02-04 13:10:00; sequences start at: seq_stock_transfers=131000
- call: usp_transfer_stock(origin=4, destination=4, product=4, quantity=40)
- executed SQL: (none)
- result: ERROR -20002: Origin equals destination
- state changes: (no changes)

### Observation 70db08ff (traffic, path e83acf9d3fb6)
- clock (SYSDATE): 2026-03-14 11:42:00; sequences start at: seq_stock_transfers=222000
- call: usp_transfer_stock(origin=5, destination=5, product=1, quantity=1)
- executed SQL: (none)
- result: ERROR -20002: Origin equals destination
- state changes: (no changes)

### Observation b9d1246e (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-06 14:04:00; sequences start at: seq_stock_transfers=55000
- call: usp_transfer_stock(origin=1, destination=1, product=6, quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation 46e1189d (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-19 11:20:00; sequences start at: seq_stock_transfers=92000
- call: usp_transfer_stock(origin=4, destination=3, product=2, quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation 93981bd7 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-02-23 15:27:00; sequences start at: seq_stock_transfers=176000
- call: usp_transfer_stock(origin=3, destination=1, product=5, quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation e3bcf28c (traffic, path 976a12920ae3)
- clock (SYSDATE): 2026-01-07 12:44:00; sequences start at: seq_stock_transfers=58000
- call: usp_transfer_stock(origin=2, destination=5, product=1, quantity=20)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (27 of 27 rows):
    warehouse=1, product=1, quantity=48
    warehouse=1, product=2, quantity=54
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=1
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=116
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=85
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=117
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=149
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=5
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=45
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=0
- result: ERROR -20004: Destination warehouse does not exist
- state changes: (no changes)

### Observation 6daf3b3a (traffic, path 976a12920ae3)
- clock (SYSDATE): 2026-02-05 11:29:00; sequences start at: seq_stock_transfers=135000
- call: usp_transfer_stock(origin=3, destination=5, product=6, quantity=1)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (29 of 29 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=42
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=11
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=111
    warehouse=1, product=8, quantity=123
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=118
    warehouse=2, product=4, quantity=102
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=2
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=2
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=150
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=42
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=0
- result: ERROR -20004: Destination warehouse does not exist
- state changes: (no changes)

### Observation 3bf81104 (traffic, path 976a12920ae3)
- clock (SYSDATE): 2026-03-04 09:00:00; sequences start at: seq_stock_transfers=198000
- call: usp_transfer_stock(origin=2, destination=5, product=2, quantity=1)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (29 of 29 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=32
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=50
    warehouse=1, product=5, quantity=97
    warehouse=1, product=6, quantity=113
    warehouse=1, product=7, quantity=53
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=278
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=109
    warehouse=2, product=6, quantity=130
    warehouse=2, product=7, quantity=155
    warehouse=2, product=8, quantity=22
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=14
    warehouse=3, product=5, quantity=186
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=62
    warehouse=3, product=8, quantity=17
    warehouse=4, product=2, quantity=0
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=18
    warehouse=4, product=7, quantity=40
    warehouse=4, product=8, quantity=36
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=0
- result: ERROR -20004: Destination warehouse does not exist
- state changes: (no changes)

### Observation 0aeb60a0 (traffic, path 49e15354f856)
- clock (SYSDATE): 2026-01-05 15:33:00; sequences start at: seq_stock_transfers=51000
- call: usp_transfer_stock(origin=1, destination=4, product=7, quantity=20)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (26 of 26 rows):
    warehouse=1, product=1, quantity=48
    warehouse=1, product=2, quantity=54
    warehouse=1, product=3, quantity=70
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=114
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=85
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=118
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=151
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=5
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=45
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
- result: ERROR -20005: Destination capacity exceeded
- state changes: (no changes)

### Observation 74710f4c (traffic, path 49e15354f856)
- clock (SYSDATE): 2026-01-20 13:18:00; sequences start at: seq_stock_transfers=94000
- call: usp_transfer_stock(origin=2, destination=4, product=4, quantity=10)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (27 of 27 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=44
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=6
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=111
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=112
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=44
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
- result: ERROR -20005: Destination capacity exceeded
- state changes: (no changes)

### Observation d08efcca (traffic, path 49e15354f856)
- clock (SYSDATE): 2026-03-21 10:20:00; sequences start at: seq_stock_transfers=241000
- call: usp_transfer_stock(origin=3, destination=4, product=3, quantity=20)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (31 of 31 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=32
    warehouse=1, product=3, quantity=10
    warehouse=1, product=4, quantity=51
    warehouse=1, product=5, quantity=97
    warehouse=1, product=6, quantity=118
    warehouse=1, product=7, quantity=72
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=63
    warehouse=2, product=2, quantity=178
    warehouse=2, product=3, quantity=40
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=114
    warehouse=2, product=6, quantity=125
    warehouse=2, product=7, quantity=55
    warehouse=2, product=8, quantity=22
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=164
    warehouse=3, product=4, quantity=11
    warehouse=3, product=5, quantity=181
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=62
    warehouse=3, product=8, quantity=17
    warehouse=4, product=1, quantity=2
    warehouse=4, product=2, quantity=100
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=19
    warehouse=4, product=5, quantity=18
    warehouse=4, product=7, quantity=121
    warehouse=4, product=8, quantity=36
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
- result: ERROR -20005: Destination capacity exceeded
- state changes: (no changes)

### Observation 36487e4c (traffic, path 880130515c0c)
- clock (SYSDATE): 2026-01-06 13:33:00; sequences start at: seq_stock_transfers=57000
- call: usp_transfer_stock(origin=2, destination=1, product=4, quantity=1)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (26 of 26 rows):
    warehouse=1, product=1, quantity=48
    warehouse=1, product=2, quantity=54
    warehouse=1, product=3, quantity=70
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=116
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=85
    warehouse=2, product=2, quantity=96
    warehouse=2, product=4, quantity=118
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=149
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=5
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=170
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=12
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=45
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=0
    6. INSERT INTO dbo.stock (warehouse, product, quantity) VALUES (@destination, @product, @quantity) rows=1
    7. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    8. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=117
- state changes: INSERT stock warehouse=1, product=4, quantity=1; UPDATE stock [2, 4] quantity=117; INSERT stock_transfers id=57000, origin=2, destination=1, product=4, quantity=1, urgent='N'

### Observation 09762c5c (traffic, path 880130515c0c)
- clock (SYSDATE): 2026-02-03 17:29:00; sequences start at: seq_stock_transfers=127000
- call: usp_transfer_stock(origin=1, destination=2, product=8, quantity=2)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (28 of 28 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=42
    warehouse=1, product=3, quantity=70
    warehouse=1, product=4, quantity=11
    warehouse=1, product=5, quantity=92
    warehouse=1, product=6, quantity=103
    warehouse=1, product=7, quantity=111
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=118
    warehouse=2, product=4, quantity=102
    warehouse=2, product=5, quantity=129
    warehouse=2, product=6, quantity=140
    warehouse=2, product=7, quantity=155
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=144
    warehouse=3, product=4, quantity=155
    warehouse=3, product=5, quantity=166
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=2
    warehouse=3, product=8, quantity=19
    warehouse=4, product=2, quantity=150
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=17
    warehouse=4, product=5, quantity=23
    warehouse=4, product=7, quantity=42
    warehouse=4, product=8, quantity=56
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=0
    6. INSERT INTO dbo.stock (warehouse, product, quantity) VALUES (@destination, @product, @quantity) rows=1
    7. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    8. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=123
- state changes: INSERT stock warehouse=2, product=8, quantity=2; UPDATE stock [1, 8] quantity=123; INSERT stock_transfers id=127000, origin=1, destination=2, product=8, quantity=2, urgent='N'

### Observation f9ca0b1c (traffic, path 880130515c0c)
- clock (SYSDATE): 2026-03-14 12:54:00; sequences start at: seq_stock_transfers=223000
- call: usp_transfer_stock(origin=2, destination=4, product=1, quantity=2)
- prior state `capacities` (4 of 4 rows):
    warehouse=1, max_units=5000
    warehouse=2, max_units=1200
    warehouse=3, max_units=800
    warehouse=4, max_units=300
- prior state `stock` (30 of 30 rows):
    warehouse=1, product=1, quantity=68
    warehouse=1, product=2, quantity=32
    warehouse=1, product=3, quantity=10
    warehouse=1, product=4, quantity=51
    warehouse=1, product=5, quantity=97
    warehouse=1, product=6, quantity=118
    warehouse=1, product=7, quantity=52
    warehouse=1, product=8, quantity=125
    warehouse=2, product=1, quantity=65
    warehouse=2, product=2, quantity=278
    warehouse=2, product=3, quantity=40
    warehouse=2, product=4, quantity=204
    warehouse=2, product=5, quantity=109
    warehouse=2, product=6, quantity=125
    warehouse=2, product=7, quantity=55
    warehouse=2, product=8, quantity=22
    warehouse=3, product=1, quantity=122
    warehouse=3, product=2, quantity=15
    warehouse=3, product=3, quantity=164
    warehouse=3, product=4, quantity=11
    warehouse=3, product=5, quantity=186
    warehouse=3, product=6, quantity=177
    warehouse=3, product=7, quantity=62
    warehouse=3, product=8, quantity=17
    warehouse=4, product=2, quantity=0
    warehouse=4, product=3, quantity=1
    warehouse=4, product=4, quantity=19
    warehouse=4, product=5, quantity=18
    warehouse=4, product=7, quantity=141
    warehouse=4, product=8, quantity=36
- executed SQL (10046 trace):
    1. SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
    2. SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination rows=1
    3. SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination rows=1
    4. UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product rows=1
    5. UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product rows=0
    6. INSERT INTO dbo.stock (warehouse, product, quantity) VALUES (@destination, @product, @quantity) rows=1
    7. INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent) VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg) rows=1
    8. SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product rows=1
- result: origin_balance=63
- state changes: INSERT stock warehouse=4, product=1, quantity=2; UPDATE stock [2, 1] quantity=63; INSERT stock_transfers id=223000, origin=2, destination=4, product=1, quantity=2, urgent='N'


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
- `db.count("table", where={...})`, `db.sum/max/min/avg("table", "col", where={...})` (None if no rows)
- Joins: any read call accepts a "table alias" spec plus `join=[("other alias", {"a.col": "o.col"})]`
  (inner) and/or `left_join=[...]`; columns in where/order_by are then "alias.col", and each row is
  read as `r.alias.column` (a left-join miss gives NULL columns). Example:
  `for r in db.select_all("accounts c", join=[("customers k", {"k.id": "c.customer_id"})], where={"k.segment": s}, order_by=["c.id"])`
- GROUP BY: `for g in db.aggregate("movements m", group_by=["m.kind"], aggs={"total": ("sum", "m.amount"),
  "n": ("count", "*")}, where={...}, having={"n__ge": 2}, order_by=["-total"])` -> rows `g.kind`, `g.total`,
  `g.n` (aggregates: sum, count, min, max, avg; joins allowed; order_by/having may use output names or
  grouped columns). Several aggregates in one query, stored in a variable:
  `t = db.aggregate_one("movements m", aggs={"n": ("count", "*"), "s": ("sum", "m.amount")}, where={...})`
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
`days_between(a, b)` (a - b in days), `extract(d, "day")` (parts: year, month, day, hour,
minute, second, isodow), `hour(d)` (0-23), `iso_dow(d)` (1=Monday..7=Sunday),
`length(s)` (LENGTH: '' and NULL -> NULL), `substr(s, start, n)` (Oracle SUBSTR), `to_char(x)` (Oracle implicit
number->text conversion, e.g. 0.5 -> '.5'), `abs`, `min`, `max` (LEAST/GREATEST: NULL if any is NULL),
`upper`, `lower`, `trim`, `ltrim(s[, chars])`, `rtrim(s[, chars])`, `replace(s, old[, new])`,
`instr(s, sub[, start[, occurrence]])`, `lpad(s, n[, pad])`, `rpad(s, n[, pad])`, `to_number(s)`,
`ceil`, `floor`, `sign`, `power(x, y)`, `mod(a, b)` (Oracle MOD), `nvl2(a, b, c)`,
`decode(x, s1, r1, ..., [default])` (NULL matches NULL), `to_char_date(d, "YYYY-MM-DD HH24:MI:SS")`
(masks YYYY YY MM MON DD DY HH24 HH MI SS), `to_date(s, mask)`, `months_between(a, b)`. Concatenate text with `+` or f-strings
(numbers inside text always with to_char).

Storage semantics: when writing to a NUMBER(p,s) column the value is rounded
to s decimals; a VARCHAR2(n) value that is too long raises -12899; NOT NULL raises -1400; a duplicate PK raises -1.
If the call ends in an error, its changes are rolled back (sequences are not).

Return: `return {"p_out": value, ...}` with the OUT parameters; for functions the key
is `"return"`. Example:

```python
def handler(db, p_id, p_amount):
    c = db.select_one("accounts", where={"id": p_id})
    if c is None:
        fail(-20001, "Not found: " + to_char(p_id))
    db.update("accounts", where={"id": p_id}, values={"balance": db.col("balance") - p_amount})
    return {"p_balance": rnd(c.balance - p_amount, 2)}
```
