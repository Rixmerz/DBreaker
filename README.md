# DBreaker

Migración de lógica de negocio atrapada en procedimientos almacenados **inaccesibles**
(ofuscados con `wrap`, fuentes perdidas) observando su comportamiento en un clon
controlado, **sin leer el código fuente**, y certificando equivalencia contra el
sistema original.

> El LLM migra; nosotros certificamos la equivalencia.

Este repositorio implementa la **Fase 0 (MVP)** del plan: responder sí o no a
*¿se puede reconstruir un procedimiento PL/SQL ofuscado, sin leer su fuente, solo
observando trazas y sondeando un clon, y demostrar equivalencia?*

## Resultado del MVP: **sí**

Un agente Opus independiente, sin acceso al código fuente, reconstruyó los 4
procedimientos ofuscados del laboratorio usando solo las herramientas de observación
(`dossier`, `show`, `probe`, `check`). Después, cada handler se certificó con ~150
sondas **generadas al certificar** (el agente no pudo verlas), ejecutadas en el Oracle
original y comparadas contra el IR y contra el PL/pgSQL generado automáticamente:

| Procedimiento | Tráfico | Sondas del agente | Entrenamiento | Holdout IR | Holdout PL/pgSQL | Tamaño (nodos AST) | Veredicto |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `pr_aplicar_pago` | 222 | 13 | 235/235 | 142/142 | 142/142 | 147 | EQUIVALENTE |
| `pr_calcular_interes` | 148 | 9 | 157/157 | 139/139 | 139/139 | 173 | EQUIVALENTE |
| `pr_evaluar_mora` | 74 | 8 | 82/82 | 145/145 | 145/145 | 144 | EQUIVALENTE |
| `fn_categoria_riesgo` | 222 | 46 | 268/268 | 143/143 | 143/143 | 115 | EQUIVALENTE |

El holdout tiene menos de 150 casos porque se descartan las sondas cuya mutación de estado
viola una restricción de Oracle. Hay evidencia completa en `runs/<proc>/`: corpus, sondas,
holdout, `handler.py` (IR del agente), `<proc>.sql` (PL/pgSQL generado) y `certificate.json`.

Qué descubrió el agente con sondeo activo, y no estaba en el tráfico:

- La categoría `B` de riesgo, que nunca apareció en producción, y los umbrales exactos
  y estrictos (2M, 3M y 10M para PYME), encontrados por búsqueda en el borde.
- El redondeo implícito de la tasa a 4 decimales en mora. Una variable `NUMBER(6,4)`
  oculta en el PL/SQL hace que `0.1875 × 1.5` dé `0.2813`.
- Que la tasa se lee de `tbl_tasas` en cada llamada, con borde `>= min` y `< max`, y que
  si hay tramos solapados el resultado es ORA-01422.
- La lógica de fin de mes de `pr_evaluar_mora` (cargo de 5000 a cualquier hora del último
  día del mes) y el uso de `TRUNC(SYSDATE)` en la regla de 30 días.

Corrida: 41 llamadas a herramientas, unos 5,5 minutos y unos 170 mil tokens, con el
esfuerzo por defecto del agente.

### Protocolo del experimento ciego

1. Se capturó el tráfico simulado de producción: 666 llamadas en unos 18 s.
2. Antes de lanzar el agente, `lab/oracle/blackbox/` y los handlers de referencia
   (`tests/reference/`) se cifraron con una clave que nunca se escribió en disco, y se
   borró todo artefacto derivado (incluido el esquema destino en PostgreSQL).
3. El agente recibió reglas explícitas: no leer fuentes ni archivos cifrados, no consultar
   Oracle ni PostgreSQL directamente, no desofuscar. Declaró haberlas cumplido. El
   aislamiento es por protocolo, no por sandbox.
4. Las sondas de certificación se generaron después de que el agente terminó, con una
   semilla nueva.

Control de la maquinaria: los handlers de referencia (`tests/reference/`) se escribieron
conociendo la fuente. Reproducen el 100% del tráfico en el IR y en PostgreSQL, y un handler
con un error sutil (sin el redondeo de la tasa) queda rechazado por el tráfico (120/148).


## Arquitectura

```
Legacy Oracle ──► Captura ──────────► Motor de inferencia ──► IR con efectos
(caja negra)      traza 10046,        LLM / agente propone,    handler Python
                  estado antes/       el verificador lo falsa   restringido +
                  después, outputs    con contraejemplos        evidencia
                       ▲                                            │
                       │ sondas activas                             ▼
                 Explorador ◄──────── Verificador diferencial ◄── PL/pgSQL
                 (reloj, mutaciones,  Oracle vs IR vs Postgres    (traductor
                  bordes; sin fuente) en sondas nunca vistas       determinista)
```

| Pieza del plan | Módulo | Qué hace |
| --- | --- | --- |
| Clon controlado | `dbreaker/oracle/clone.py` | `FIXED_DATE` para `SYSDATE`, secuencias reiniciadas a valores conocidos, restauración a línea base por copia de tablas (modo degradado: sin Flashback ni snapshots de PDB), snapshot antes/después |
| Captura (traza + diccionario) | `dbreaker/capture/tracefile.py`, `dbreaker/oracle/catalog.py` | Parser 10046 nivel 12 (SQL recursivo del usuario con binds, filas y errores; filtra SQL de SYS y del optimizador). Firma, dependencias y DDL desde el diccionario, que sigue visible con código wrapped |
| IR con efectos | `dbreaker/ir/` | Subconjunto de Python validado por AST con API de datos explícita (`db.select_one/select_all/insert/update/...`), aritmética Decimal y semántica de almacenamiento Oracle (redondeo a la escala de la columna, ORA-00001/01400/12899, rollback ante error) |
| Motor de inferencia | `dbreaker/infer/` | Expediente con solo superficie observable; bucle CEGIS (propuesta → reproducción contra todas las observaciones → contraejemplos); preferencia por el programa más corto. Proponente LLM vía API, guionado (tests) o un agente usando la CLI |
| Generación PL/pgSQL | `dbreaker/generate/` | Traductor **determinista** (sin LLM) del IR a PL/pgSQL + capa `compat` con semántica Oracle (`SYSDATE` controlable, `LAST_DAY`, `ADD_MONTHS`, división a 38 dígitos, conversión número→texto, `RAISE_APPLICATION_ERROR`) |
| Exploración activa | `dbreaker/explore/probes.py` | Sondas sin fuente: pivotes de calendario (fin de mes/año, bisiesto), mutaciones de filas de tablas dependientes (incluidas tablas de parámetros), nulos, inexistentes, bordes. Cobertura medida por *caminos de traza* (conjunto de sentencias SQL ejecutadas) |
| Verificación diferencial | `dbreaker/certify.py`, `dbreaker/postgres/target.py` | Sondas nuevas generadas al certificar, ejecutadas en el Oracle original y reproducidas en el IR y en PostgreSQL; compara error, outputs y diff del estado final |

## Laboratorio

`lab/` contiene la caja negra: esquema de cartera de créditos, datos semilla y
4 procedimientos con lógica real (ramas, cursores, DML, excepciones, constantes de
negocio, tabla de parámetros, lógica de fin de mes, redondeos implícitos por tipo):

| Objeto | Firma |
| --- | --- |
| `pr_aplicar_pago` | `(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo_final OUT NUMBER)` |
| `pr_calcular_interes` | `(p_cuenta_id IN NUMBER, p_interes OUT NUMBER)` |
| `pr_evaluar_mora` | `(p_marcadas OUT NUMBER)` — lote con cursor |
| `fn_categoria_riesgo` | `(p_cliente_id IN NUMBER) RETURN VARCHAR2` |

`lab/install.py` es el **único** código que lee `lab/oracle/blackbox/*.sql`, y los
compila con `DBMS_DDL.CREATE_WRAPPED`: en la base solo queda código ofuscado. El
paquete `dbreaker` nunca abre esos archivos.

## Uso

```bash
docker compose -f lab/docker-compose.yml up -d          # Oracle Free + PostgreSQL
python -m venv .venv && .venv/bin/pip install -e '.[dev,llm]'
.venv/bin/python lab/install.py --reset                  # esquema + procedimientos ofuscados

python -m dbreaker capture                               # tráfico de "producción" -> runs/<proc>/
python -m dbreaker dossier pr_aplicar_pago --print       # lo que ve el motor de inferencia
python -m dbreaker probe pr_evaluar_mora --clock 2026-02-28T23:30:00   # sondeo activo
python -m dbreaker check pr_aplicar_pago runs/pr_aplicar_pago/handler.py --save
python -m dbreaker infer pr_aplicar_pago                 # bucle CEGIS con LLM (ANTHROPIC_API_KEY)
python -m dbreaker certify pr_aplicar_pago -n 150        # holdout: Oracle vs IR vs PL/pgSQL
python -m dbreaker report
```

Variables: `DBK_ORACLE_DSN`, `DBK_ORACLE_USER`, `DBK_ORACLE_PASSWORD`,
`DBK_ORACLE_SYS_PASSWORD`, `DBK_PG_DSN`, `DBK_WORKDIR`, `DBK_MODEL`.

Tests: `pytest` (los de PostgreSQL y Oracle se saltan si no están disponibles).

## Límites conocidos

- El clon necesita privilegios que producción no da (`ALTER SYSTEM` para `FIXED_DATE`,
  lectura de `V$DIAG_TRACE_FILE_CONTENTS`); por eso todo ocurre en un clon.
- `FIXED_DATE` congela `SYSDATE` pero no `SYSTIMESTAMP`.
- La precisión de divisiones no exactas se iguala a 38 dígitos significativos; Oracle
  internamente puede usar hasta 40.
- No se modelan aún: estado de paquete, transacciones autónomas, efectos fuera de la base
  (`UTL_HTTP`, `UTL_FILE`), triggers en cascada, claves foráneas en el destino.
- El estado previo se captura completo para las tablas leídas: válido para el
  laboratorio; en tablas grandes habría que capturar solo las filas que la traza toca.
- El aislamiento del experimento ciego es por protocolo (ver abajo), no por un sandbox.
