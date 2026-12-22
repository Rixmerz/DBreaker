# Dossier: fn_register_sale

Source code: **obfuscated (wrapped), not available**. Everything below is observable.

## Signature (USER_ARGUMENTS)
`PROCEDURE fn_register_sale(p_customer IN INTEGER, p_product IN INTEGER, p_quantity IN INTEGER, p_total OUT NUMBER)`

## Dependencies (USER_DEPENDENCIES)
```sql
TABLE customers (
  id NUMBER(10,0) NOT NULL,
  name VARCHAR2(80) NOT NULL,
  credit_limit NUMBER(14,2) NOT NULL,
  debt NUMBER(14,2) NOT NULL,
  PRIMARY KEY (id)
)

TABLE discounts (
  qty_from NUMBER(10,0) NOT NULL,
  pct NUMBER(5,4) NOT NULL,
  PRIMARY KEY (qty_from)
)

TABLE products (
  id NUMBER(10,0) NOT NULL,
  name VARCHAR2(80) NOT NULL,
  price NUMBER(12,2) NOT NULL,
  stock NUMBER(10,0) NOT NULL,
  active VARCHAR2(1) NOT NULL,
  PRIMARY KEY (id)
)

TABLE sales (
  id NUMBER(10,0) NOT NULL,
  customer_id NUMBER(10,0) NOT NULL,
  product_id NUMBER(10,0) NOT NULL,
  quantity NUMBER(10,0) NOT NULL,
  total NUMBER(14,2) NOT NULL,
  PRIMARY KEY (id)
)
```
Sequences: seq_sales

## Corpus: 401 observations, 12 distinct paths according to the trace

| path | observations |
| --- | --- |
| 9ff111c419a4 | 112 |
| 327f79e0107e | 95 |
| 04d0ec06791a | 89 |
| 056d6909fb34 | 44 |
| 1ede57f57024 | 33 |
| 3752112c4787 | 13 |
| 85c7b600fc61 | 6 |
| 9f6f11bf85a0 | 4 |
| d8c2edad384f | 2 |
| 2585bfb5e531 | 1 |
| 95ff0aef9117 | 1 |
| 5127aeecad2c | 1 |

## Representative sample

### Observation e3361d47 (traffic, path 9ff111c419a4)
- clock (SYSDATE): 2026-01-06 20:28:00; sequences start at: seq_sales=44000
- call: fn_register_sale(p_customer=27, p_product=14, p_quantity=50)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[14] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[27] rows=1
    3. SELECT pct FROM sales.discounts binds=[50] rows=1
    4. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[14] rows=0
    5. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[27] rows=0
    6. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=741664
- state changes: UPDATE customers [27] debt=965477.00; UPDATE products [14] stock=12; INSERT sales id=44000, customer_id=27, product_id=14, quantity=50, total=741664.00

### Observation 4b773a4f (traffic, path 9ff111c419a4)
- clock (SYSDATE): 2026-01-27 15:36:00; sequences start at: seq_sales=146000
- call: fn_register_sale(p_customer=3, p_product=2, p_quantity=12)
- prior state `customers` (30 of 30 rows):
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=290646.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=665898.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=389317.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=773960.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=87464.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=720031.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=444831.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=275074.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=1086922.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=559366.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=600711.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=449488.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1528118.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=605583.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=2197507.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=281987.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=8, name='Product 8', price=17342.00, stock=92, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=17, name='Product 17', price=40613.00, stock=89, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
    id=1, name='Product 1', price=9909.00, stock=8, active='Y'
    id=20, name='Product 20', price=16370.00, stock=14, active='Y'
    id=35, name='Product 35', price=39155.00, stock=93, active='Y'
    id=16, name='Product 16', price=32694.00, stock=86, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=30, name='Product 30', price=47560.00, stock=29, active='Y'
    id=15, name='Product 15', price=24775.00, stock=47, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=36, name='Product 36', price=47074.00, stock=85, active='Y'
    id=31, name='Product 31', price=7479.00, stock=22, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
    id=26, name='Product 26', price=15884.00, stock=78, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=47, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=13, name='Product 13', price=8937.00, stock=39, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=1
    3. SELECT pct FROM sales.discounts binds=[3] rows=1
    4. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[2] rows=0
    5. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[1] rows=0
    6. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=203239
- state changes: UPDATE customers [3] debt=316996.00; UPDATE products [2] stock=14; INSERT sales id=146000, customer_id=3, product_id=2, quantity=12, total=203239.00

### Observation 227ec9e1 (traffic, path 9ff111c419a4)
- clock (SYSDATE): 2026-02-19 11:24:00; sequences start at: seq_sales=246000
- call: fn_register_sale(p_customer=7, p_product=25, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=87464.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=695625.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=945219.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=424001.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=140806.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=453768.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=409480.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=2686238.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=861162.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=1220636.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=464025.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=820023.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=362088.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=235257.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=1857935.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=2655099.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=1664573.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1585587.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=328181.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=975567.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=1071840.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=26, name='Product 26', price=15884.00, stock=53, active='Y'
    id=13, name='Product 13', price=8937.00, stock=16, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
    id=20, name='Product 20', price=16370.00, stock=2, active='Y'
    id=17, name='Product 17', price=40613.00, stock=67, active='Y'
    id=35, name='Product 35', price=39155.00, stock=30, active='Y'
    id=39, name='Product 39', price=22831.00, stock=0, active='Y'
    id=38, name='Product 38', price=14912.00, stock=2, active='Y'
    id=27, name='Product 27', price=23803.00, stock=110, active='Y'
    id=12, name='Product 12', price=49018.00, stock=13, active='Y'
    id=15, name='Product 15', price=24775.00, stock=46, active='Y'
    id=31, name='Product 31', price=7479.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=44, active='Y'
    id=6, name='Product 6', price=49504.00, stock=57, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=1
    3. SELECT pct FROM sales.discounts binds=[3] rows=1
    4. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[2] rows=0
    5. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[1] rows=0
    6. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=7965
- state changes: UPDATE customers [7] debt=2694203.00; UPDATE products [25] stock=22; INSERT sales id=246000, customer_id=7, product_id=25, quantity=1, total=7965.00

### Observation 698d435b (traffic, path 327f79e0107e)
- clock (SYSDATE): 2026-01-05 16:07:00; sequences start at: seq_sales=40000
- call: fn_register_sale(p_customer=26, p_product=10, p_quantity=60)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[10] rows=1
- result: ERROR -20003: Insufficient stock
- state changes: (no changes)

### Observation c85f773d (traffic, path 327f79e0107e)
- clock (SYSDATE): 2026-02-07 15:45:00; sequences start at: seq_sales=193000
- call: fn_register_sale(p_customer=31, p_product=28, p_quantity=50)
- prior state `products` (40 of 40 rows):
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=17, name='Product 17', price=40613.00, stock=89, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
    id=20, name='Product 20', price=16370.00, stock=14, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=30, name='Product 30', price=47560.00, stock=29, active='Y'
    id=15, name='Product 15', price=24775.00, stock=47, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=31, name='Product 31', price=7479.00, stock=22, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=47, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=26, name='Product 26', price=15884.00, stock=73, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=6, name='Product 6', price=49504.00, stock=77, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=39, name='Product 39', price=22831.00, stock=2, active='Y'
    id=16, name='Product 16', price=32694.00, stock=85, active='Y'
    id=13, name='Product 13', price=8937.00, stock=38, active='Y'
    id=35, name='Product 35', price=39155.00, stock=91, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
- result: ERROR -20003: Insufficient stock
- state changes: (no changes)

### Observation 4b16114d (traffic, path 327f79e0107e)
- clock (SYSDATE): 2026-03-03 16:08:00; sequences start at: seq_sales=305000
- call: fn_register_sale(p_customer=28, p_product=30, p_quantity=12)
- prior state `products` (40 of 40 rows):
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
    id=20, name='Product 20', price=16370.00, stock=2, active='Y'
    id=17, name='Product 17', price=40613.00, stock=67, active='Y'
    id=39, name='Product 39', price=22831.00, stock=0, active='Y'
    id=38, name='Product 38', price=14912.00, stock=2, active='Y'
    id=12, name='Product 12', price=49018.00, stock=13, active='Y'
    id=15, name='Product 15', price=24775.00, stock=46, active='Y'
    id=31, name='Product 31', price=7479.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=44, active='Y'
    id=25, name='Product 25', price=7965.00, stock=22, active='Y'
    id=35, name='Product 35', price=39155.00, stock=29, active='Y'
    id=6, name='Product 6', price=49504.00, stock=37, active='Y'
    id=27, name='Product 27', price=23803.00, stock=103, active='Y'
    id=26, name='Product 26', price=15884.00, stock=52, active='Y'
    id=9, name='Product 9', price=25261.00, stock=116, active='Y'
    id=13, name='Product 13', price=8937.00, stock=7, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
- result: ERROR -20003: Insufficient stock
- state changes: (no changes)

### Observation 328ad1e5 (traffic, path 04d0ec06791a)
- clock (SYSDATE): 2026-01-05 09:08:00; sequences start at: seq_sales=41000
- call: fn_register_sale(p_customer=8, p_product=35, p_quantity=3)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[35] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[8] rows=1
    3. SELECT pct FROM sales.discounts binds=[3] rows=1
- result: ERROR -20005: Credit limit exceeded
- state changes: (no changes)

### Observation ba1cb826 (traffic, path 04d0ec06791a)
- clock (SYSDATE): 2026-01-24 10:01:00; sequences start at: seq_sales=131000
- call: fn_register_sale(p_customer=4, p_product=23, p_quantity=50)
- prior state `customers` (30 of 30 rows):
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=344853.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=290646.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=665898.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=389317.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=197085.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=773960.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=87464.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=720031.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=444831.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=275074.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=461445.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=1086922.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=559366.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1070670.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=521291.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=1644242.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=26, name='Product 26', price=15884.00, stock=85, active='Y'
    id=8, name='Product 8', price=17342.00, stock=92, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=17, name='Product 17', price=40613.00, stock=89, active='Y'
    id=24, name='Product 24', price=48046.00, stock=71, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
    id=1, name='Product 1', price=9909.00, stock=8, active='Y'
    id=20, name='Product 20', price=16370.00, stock=14, active='Y'
    id=18, name='Product 18', price=48532.00, stock=113, active='Y'
    id=35, name='Product 35', price=39155.00, stock=93, active='Y'
    id=16, name='Product 16', price=32694.00, stock=86, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=30, name='Product 30', price=47560.00, stock=29, active='Y'
    id=15, name='Product 15', price=24775.00, stock=47, active='Y'
    id=21, name='Product 21', price=24289.00, stock=20, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=36, name='Product 36', price=47074.00, stock=85, active='Y'
    id=31, name='Product 31', price=7479.00, stock=22, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=1
    3. SELECT pct FROM sales.discounts binds=[3] rows=1
- result: ERROR -20005: Credit limit exceeded
- state changes: (no changes)

### Observation 970de9b6 (traffic, path 04d0ec06791a)
- clock (SYSDATE): 2026-03-02 10:07:00; sequences start at: seq_sales=301000
- call: fn_register_sale(p_customer=1, p_product=17, p_quantity=60)
- prior state `customers` (30 of 30 rows):
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=695625.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=140806.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=453768.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=1220636.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=464025.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=362088.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=1857935.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=2655099.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1585587.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=328181.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=975567.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=1071840.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=2694203.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=274412.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=2605149.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=980177.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=135070.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=961103.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=434741.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=828960.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=495497.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
    id=20, name='Product 20', price=16370.00, stock=2, active='Y'
    id=17, name='Product 17', price=40613.00, stock=67, active='Y'
    id=39, name='Product 39', price=22831.00, stock=0, active='Y'
    id=38, name='Product 38', price=14912.00, stock=2, active='Y'
    id=12, name='Product 12', price=49018.00, stock=13, active='Y'
    id=15, name='Product 15', price=24775.00, stock=46, active='Y'
    id=31, name='Product 31', price=7479.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=44, active='Y'
    id=25, name='Product 25', price=7965.00, stock=22, active='Y'
    id=35, name='Product 35', price=39155.00, stock=29, active='Y'
    id=6, name='Product 6', price=49504.00, stock=37, active='Y'
    id=27, name='Product 27', price=23803.00, stock=103, active='Y'
    id=26, name='Product 26', price=15884.00, stock=52, active='Y'
    id=9, name='Product 9', price=25261.00, stock=116, active='Y'
    id=13, name='Product 13', price=8937.00, stock=7, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=1
    3. SELECT pct FROM sales.discounts binds=[3] rows=1
- result: ERROR -20005: Credit limit exceeded
- state changes: (no changes)

### Observation 4e87de11 (traffic, path 056d6909fb34)
- clock (SYSDATE): 2026-01-08 13:21:00; sequences start at: seq_sales=53000
- call: fn_register_sale(p_customer=19, p_product=22, p_quantity=50)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=26, name='Product 26', price=15884.00, stock=90, active='Y'
    id=31, name='Product 31', price=7479.00, stock=42, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation 534a4239 (traffic, path 056d6909fb34)
- clock (SYSDATE): 2026-02-12 15:30:00; sequences start at: seq_sales=213000
- call: fn_register_sale(p_customer=16, p_product=42, p_quantity=5)
- prior state `products` (40 of 40 rows):
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
    id=20, name='Product 20', price=16370.00, stock=14, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=15, name='Product 15', price=24775.00, stock=47, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=47, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=6, name='Product 6', price=49504.00, stock=77, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=39, name='Product 39', price=22831.00, stock=2, active='Y'
    id=35, name='Product 35', price=39155.00, stock=31, active='Y'
    id=17, name='Product 17', price=40613.00, stock=87, active='Y'
    id=26, name='Product 26', price=15884.00, stock=53, active='Y'
    id=13, name='Product 13', price=8937.00, stock=16, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=31, name='Product 31', price=7479.00, stock=19, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=0
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation fb24a631 (traffic, path 056d6909fb34)
- clock (SYSDATE): 2026-03-02 13:36:00; sequences start at: seq_sales=300000
- call: fn_register_sale(p_customer=15, p_product=42, p_quantity=2)
- prior state `products` (40 of 40 rows):
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
    id=20, name='Product 20', price=16370.00, stock=2, active='Y'
    id=17, name='Product 17', price=40613.00, stock=67, active='Y'
    id=39, name='Product 39', price=22831.00, stock=0, active='Y'
    id=38, name='Product 38', price=14912.00, stock=2, active='Y'
    id=12, name='Product 12', price=49018.00, stock=13, active='Y'
    id=15, name='Product 15', price=24775.00, stock=46, active='Y'
    id=31, name='Product 31', price=7479.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=44, active='Y'
    id=25, name='Product 25', price=7965.00, stock=22, active='Y'
    id=35, name='Product 35', price=39155.00, stock=29, active='Y'
    id=6, name='Product 6', price=49504.00, stock=37, active='Y'
    id=27, name='Product 27', price=23803.00, stock=103, active='Y'
    id=26, name='Product 26', price=15884.00, stock=52, active='Y'
    id=9, name='Product 9', price=25261.00, stock=116, active='Y'
    id=13, name='Product 13', price=8937.00, stock=7, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=0
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation ddae4333 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-01-07 14:08:00; sequences start at: seq_sales=49000
- call: fn_register_sale(p_customer=14, p_product=10, p_quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation 63c05611 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-02-12 09:23:00; sequences start at: seq_sales=210000
- call: fn_register_sale(p_customer=32, p_product=2, p_quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation bea3f183 (traffic, path 1ede57f57024)
- clock (SYSDATE): 2026-03-01 10:08:00; sequences start at: seq_sales=296000
- call: fn_register_sale(p_customer=11, p_product=31, p_quantity=0)
- executed SQL: (none)
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation 25c8d9be (traffic, path 3752112c4787)
- clock (SYSDATE): 2026-01-15 09:04:00; sequences start at: seq_sales=85000
- call: fn_register_sale(p_customer=31, p_product=10, p_quantity=5)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=965477.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=176264.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=344853.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=290646.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=410808.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=665898.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=348669.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=656619.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=389317.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=670921.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=197085.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=325178.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=773960.00
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=31, name='Product 31', price=7479.00, stock=42, active='Y'
    id=26, name='Product 26', price=15884.00, stock=85, active='Y'
    id=8, name='Product 8', price=17342.00, stock=92, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=17, name='Product 17', price=40613.00, stock=89, active='Y'
    id=15, name='Product 15', price=24775.00, stock=55, active='Y'
    id=24, name='Product 24', price=48046.00, stock=71, active='Y'
    id=25, name='Product 25', price=7965.00, stock=35, active='Y'
    id=20, name='Product 20', price=16370.00, stock=17, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=21, name='Product 21', price=24289.00, stock=25, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=0
- result: ERROR -20004: Customer does not exist
- state changes: (no changes)

### Observation 88275b7a (traffic, path 3752112c4787)
- clock (SYSDATE): 2026-01-27 17:21:00; sequences start at: seq_sales=147000
- call: fn_register_sale(p_customer=31, p_product=27, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=290646.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=665898.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=389317.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=773960.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=87464.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=720031.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=444831.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=275074.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=1086922.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=559366.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=600711.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=449488.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1528118.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=605583.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=2197507.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=281987.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=316996.00
- prior state `products` (40 of 40 rows):
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=8, name='Product 8', price=17342.00, stock=92, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=17, name='Product 17', price=40613.00, stock=89, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=12, name='Product 12', price=49018.00, stock=25, active='Y'
    id=1, name='Product 1', price=9909.00, stock=8, active='Y'
    id=20, name='Product 20', price=16370.00, stock=14, active='Y'
    id=35, name='Product 35', price=39155.00, stock=93, active='Y'
    id=16, name='Product 16', price=32694.00, stock=86, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=30, name='Product 30', price=47560.00, stock=29, active='Y'
    id=15, name='Product 15', price=24775.00, stock=47, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=36, name='Product 36', price=47074.00, stock=85, active='Y'
    id=31, name='Product 31', price=7479.00, stock=22, active='Y'
    id=25, name='Product 25', price=7965.00, stock=23, active='Y'
    id=26, name='Product 26', price=15884.00, stock=78, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=23, name='Product 23', price=40127.00, stock=47, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=13, name='Product 13', price=8937.00, stock=39, active='Y'
    id=2, name='Product 2', price=17828.00, stock=14, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=0
- result: ERROR -20004: Customer does not exist
- state changes: (no changes)

### Observation 54aff19f (traffic, path 3752112c4787)
- clock (SYSDATE): 2026-03-07 19:04:00; sequences start at: seq_sales=319000
- call: fn_register_sale(p_customer=31, p_product=9, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=730944.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=466400.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=426979.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=695625.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=453768.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=1220636.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=464025.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=362088.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=1857935.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=2655099.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=1585587.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=328181.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=975567.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=2694203.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=274412.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=2605149.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=980177.00
    id=1, name='Customer 1', credit_limit=500000.00, debt=135070.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=961103.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=434741.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=828960.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=495497.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=1109235.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=149257.00
- prior state `products` (40 of 40 rows):
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=14, name='Product 14', price=16856.00, stock=12, active='Y'
    id=31, name='Product 31', price=7479.00, stock=12, active='Y'
    id=19, name='Product 19', price=8451.00, stock=6, active='Y'
    id=29, name='Product 29', price=39641.00, stock=7, active='Y'
    id=3, name='Product 3', price=25747.00, stock=38, active='Y'
    id=4, name='Product 4', price=33666.00, stock=2, active='Y'
    id=5, name='Product 5', price=41585.00, stock=63, active='Y'
    id=21, name='Product 21', price=24289.00, stock=17, active='Y'
    id=24, name='Product 24', price=48046.00, stock=68, active='Y'
    id=18, name='Product 18', price=48532.00, stock=101, active='Y'
    id=32, name='Product 32', price=15398.00, stock=36, active='Y'
    id=1, name='Product 1', price=9909.00, stock=5, active='Y'
    id=2, name='Product 2', price=17828.00, stock=4, active='Y'
    id=36, name='Product 36', price=47074.00, stock=84, active='Y'
    id=8, name='Product 8', price=17342.00, stock=90, active='Y'
    id=34, name='Product 34', price=31236.00, stock=81, active='Y'
    id=10, name='Product 10', price=33180.00, stock=5, active='Y'
    id=40, name='Product 40', price=30750.00, stock=39, active='Y'
    id=30, name='Product 30', price=47560.00, stock=9, active='Y'
    id=7, name='Product 7', price=9423.00, stock=89, active='Y'
    id=16, name='Product 16', price=32694.00, stock=84, active='Y'
    id=20, name='Product 20', price=16370.00, stock=2, active='Y'
    id=17, name='Product 17', price=40613.00, stock=67, active='Y'
    id=39, name='Product 39', price=22831.00, stock=0, active='Y'
    id=38, name='Product 38', price=14912.00, stock=2, active='Y'
    id=12, name='Product 12', price=49018.00, stock=13, active='Y'
    id=15, name='Product 15', price=24775.00, stock=46, active='Y'
    id=23, name='Product 23', price=40127.00, stock=44, active='Y'
    id=25, name='Product 25', price=7965.00, stock=22, active='Y'
    id=35, name='Product 35', price=39155.00, stock=29, active='Y'
    id=6, name='Product 6', price=49504.00, stock=37, active='Y'
    id=27, name='Product 27', price=23803.00, stock=103, active='Y'
    id=26, name='Product 26', price=15884.00, stock=52, active='Y'
    id=9, name='Product 9', price=25261.00, stock=116, active='Y'
    id=13, name='Product 13', price=8937.00, stock=7, active='Y'
- executed SQL (10046 trace):
    1. SELECT * FROM sales.products WHERE id = p_product binds=[2] rows=1
    2. SELECT * FROM sales.customers WHERE id = p_customer binds=[1] rows=0
- result: ERROR -20004: Customer does not exist
- state changes: (no changes)

### Observation 14c09aa7 (probe, path 85c7b600fc61)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=500000
- call: fn_register_sale(p_customer=3, p_product=1, p_quantity=10)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=1, name='Product 1', price=10.10, stock=13, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
    4. SELECT * FROM sales.customers WHERE id = p_customer binds=[3] rows=1
    5. SELECT pct FROM sales.discounts binds=[10] rows=1
    6. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[1] rows=0
    7. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[3] rows=0
    8. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=96
- state changes: UPDATE customers [3] debt=113853.00; UPDATE products [1] stock=3; INSERT sales id=500000, customer_id=3, product_id=1, quantity=10, total=96.00

### Observation c2545913 (probe, path 85c7b600fc61)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=502000
- call: fn_register_sale(p_customer=4, p_product=1, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=190091.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
    4. SELECT * FROM sales.customers WHERE id = p_customer binds=[4] rows=1
    5. SELECT pct FROM sales.discounts binds=[1] rows=1
    6. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[1] rows=0
    7. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[4] rows=0
    8. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=9909
- state changes: UPDATE customers [4] debt=200000.00; UPDATE products [1] stock=12; INSERT sales id=502000, customer_id=4, product_id=1, quantity=1, total=9909.00

### Observation d9730121 (probe, path 85c7b600fc61)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=513000
- call: fn_register_sale(p_customer=3, p_product=1, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `discounts` (4 of 4 rows):
    qty_from=1, pct=0.0000
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
    id=1, name='Product 1', price=0.50, stock=13, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
    4. SELECT * FROM sales.customers WHERE id = p_customer binds=[3] rows=1
    5. SELECT pct FROM sales.discounts binds=[1] rows=1
    6. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[1] rows=0
    7. UPDATE sales.customers SET debt = debt + p_total WHERE id = p_customer binds=[3] rows=0
    8. INSERT INTO sales.sales (id, customer_id, product_id, quantity, total) rows=0
- result: p_total=1
- state changes: UPDATE customers [3] debt=113758.00; UPDATE products [1] stock=12; INSERT sales id=513000, customer_id=3, product_id=1, quantity=1, total=1.00

### Observation 4bda81fb (probe, path 9f6f11bf85a0)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=503000
- call: fn_register_sale(p_customer=3, p_product=99, p_quantity=1)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[99] rows=0
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation e7bbd2c7 (probe, path 9f6f11bf85a0)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=505000
- call: fn_register_sale(p_customer=3, p_product=NULL, p_quantity=1)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product rows=0
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation 9810440a (probe, path 9f6f11bf85a0)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=508000
- call: fn_register_sale(p_customer=99, p_product=11, p_quantity=1)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[11] rows=1
- result: ERROR -20002: Product not available
- state changes: (no changes)

### Observation 23bfc16d (probe, path d8c2edad384f)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=506000
- call: fn_register_sale(p_customer=3, p_product=1, p_quantity=NULL)
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation de392344 (probe, path d8c2edad384f)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=507000
- call: fn_register_sale(p_customer=3, p_product=1, p_quantity=-2)
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
- result: ERROR -20001: Invalid quantity
- state changes: (no changes)

### Observation 6484b9d8 (probe, path 2585bfb5e531)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=504000
- call: fn_register_sale(p_customer=NULL, p_product=1, p_quantity=1)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
    4. SELECT * FROM sales.customers WHERE id = p_customer rows=0
- result: ERROR -20004: Customer does not exist
- state changes: (no changes)

### Observation 20003449 (probe, path 95ff0aef9117)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=509000
- call: fn_register_sale(p_customer=99, p_product=1, p_quantity=100)
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
- result: ERROR -20003: Insufficient stock
- state changes: (no changes)

### Observation 8bba44a6 (probe, path 5127aeecad2c)
- clock (SYSDATE): 2026-01-15 12:00:00; sequences start at: seq_sales=512000
- call: fn_register_sale(p_customer=3, p_product=1, p_quantity=5)
- prior state `customers` (30 of 30 rows):
    id=1, name='Customer 1', credit_limit=500000.00, debt=37919.00
    id=2, name='Customer 2', credit_limit=1000000.00, debt=75838.00
    id=3, name='Customer 3', credit_limit=3000000.00, debt=113757.00
    id=4, name='Customer 4', credit_limit=200000.00, debt=151676.00
    id=5, name='Customer 5', credit_limit=500000.00, debt=189595.00
    id=6, name='Customer 6', credit_limit=1000000.00, debt=227514.00
    id=7, name='Customer 7', credit_limit=3000000.00, debt=265433.00
    id=8, name='Customer 8', credit_limit=200000.00, debt=303352.00
    id=9, name='Customer 9', credit_limit=500000.00, debt=341271.00
    id=10, name='Customer 10', credit_limit=1000000.00, debt=379190.00
    id=11, name='Customer 11', credit_limit=3000000.00, debt=17109.00
    id=12, name='Customer 12', credit_limit=200000.00, debt=55028.00
    id=13, name='Customer 13', credit_limit=500000.00, debt=92947.00
    id=14, name='Customer 14', credit_limit=1000000.00, debt=130866.00
    id=15, name='Customer 15', credit_limit=3000000.00, debt=168785.00
    id=16, name='Customer 16', credit_limit=200000.00, debt=206704.00
    id=17, name='Customer 17', credit_limit=500000.00, debt=244623.00
    id=18, name='Customer 18', credit_limit=1000000.00, debt=282542.00
    id=19, name='Customer 19', credit_limit=3000000.00, debt=320461.00
    id=20, name='Customer 20', credit_limit=200000.00, debt=358380.00
    id=21, name='Customer 21', credit_limit=500000.00, debt=396299.00
    id=22, name='Customer 22', credit_limit=1000000.00, debt=34218.00
    id=23, name='Customer 23', credit_limit=3000000.00, debt=72137.00
    id=24, name='Customer 24', credit_limit=200000.00, debt=110056.00
    id=25, name='Customer 25', credit_limit=500000.00, debt=147975.00
    id=26, name='Customer 26', credit_limit=1000000.00, debt=185894.00
    id=27, name='Customer 27', credit_limit=3000000.00, debt=223813.00
    id=28, name='Customer 28', credit_limit=200000.00, debt=261732.00
    id=29, name='Customer 29', credit_limit=500000.00, debt=299651.00
    id=30, name='Customer 30', credit_limit=1000000.00, debt=337570.00
- prior state `discounts` (3 of 3 rows):
    qty_from=10, pct=0.0500
    qty_from=50, pct=0.1200
    qty_from=200, pct=0.1800
- prior state `products` (40 of 40 rows):
    id=1, name='Product 1', price=9909.00, stock=13, active='Y'
    id=2, name='Product 2', price=17828.00, stock=26, active='Y'
    id=3, name='Product 3', price=25747.00, stock=39, active='Y'
    id=4, name='Product 4', price=33666.00, stock=52, active='Y'
    id=5, name='Product 5', price=41585.00, stock=65, active='Y'
    id=6, name='Product 6', price=49504.00, stock=78, active='Y'
    id=7, name='Product 7', price=9423.00, stock=91, active='Y'
    id=8, name='Product 8', price=17342.00, stock=104, active='Y'
    id=9, name='Product 9', price=25261.00, stock=117, active='Y'
    id=10, name='Product 10', price=33180.00, stock=10, active='Y'
    id=11, name='Product 11', price=41099.00, stock=23, active='N'
    id=12, name='Product 12', price=49018.00, stock=36, active='Y'
    id=13, name='Product 13', price=8937.00, stock=49, active='Y'
    id=14, name='Product 14', price=16856.00, stock=62, active='Y'
    id=15, name='Product 15', price=24775.00, stock=75, active='Y'
    id=16, name='Product 16', price=32694.00, stock=88, active='Y'
    id=17, name='Product 17', price=40613.00, stock=101, active='Y'
    id=18, name='Product 18', price=48532.00, stock=114, active='Y'
    id=19, name='Product 19', price=8451.00, stock=7, active='Y'
    id=20, name='Product 20', price=16370.00, stock=20, active='Y'
    id=21, name='Product 21', price=24289.00, stock=33, active='Y'
    id=22, name='Product 22', price=32208.00, stock=46, active='N'
    id=23, name='Product 23', price=40127.00, stock=59, active='Y'
    id=24, name='Product 24', price=48046.00, stock=72, active='Y'
    id=25, name='Product 25', price=7965.00, stock=85, active='Y'
    id=26, name='Product 26', price=15884.00, stock=98, active='Y'
    id=27, name='Product 27', price=23803.00, stock=111, active='Y'
    id=28, name='Product 28', price=31722.00, stock=4, active='Y'
    id=29, name='Product 29', price=39641.00, stock=17, active='Y'
    id=30, name='Product 30', price=47560.00, stock=30, active='Y'
    id=31, name='Product 31', price=7479.00, stock=43, active='Y'
    id=32, name='Product 32', price=15398.00, stock=56, active='Y'
    id=33, name='Product 33', price=23317.00, stock=69, active='N'
    id=34, name='Product 34', price=31236.00, stock=82, active='Y'
    id=35, name='Product 35', price=39155.00, stock=95, active='Y'
    id=36, name='Product 36', price=47074.00, stock=108, active='Y'
    id=37, name='Product 37', price=6993.00, stock=1, active='Y'
    id=38, name='Product 38', price=14912.00, stock=14, active='Y'
    id=39, name='Product 39', price=22831.00, stock=27, active='Y'
    id=40, name='Product 40', price=30750.00, stock=40, active='Y'
- executed SQL (10046 trace):
    1. select p.prokind, p.proargnames, p.proargmodes, binds=['fn_register_sale', 'sales', 4] rows=1
    2. select sequence_name from information_schema.sequences where sequence_schema = $1 binds=['Y', 'USAGE', 'SELECT, UPDATE, USAGE', 425, 'sales', 4, '1259', 'i', 1] rows=1
    3. SELECT * FROM sales.products WHERE id = p_product binds=[1] rows=1
    4. SELECT * FROM sales.customers WHERE id = p_customer binds=[3] rows=1
    5. SELECT pct FROM sales.discounts binds=[5] rows=0
    6. UPDATE sales.products SET stock = stock - p_quantity WHERE id = p_product binds=[1] rows=0
- result: ERROR -1400: null value in column "debt" of relation "customers" violates not-null constraint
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
