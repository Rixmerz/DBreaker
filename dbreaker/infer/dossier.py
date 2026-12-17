"""Expediente para el motor de inferencia (LLM o agente).

Contiene SOLO superficie observable: firma y dependencias del diccionario,
DDL de tablas, y observaciones (inputs, reloj, estado previo relevante, SQL
trazado, outputs, diff). Nunca el código fuente.
"""
from __future__ import annotations

from collections import defaultdict

from ..model import Observation, ProcInfo
from ..values import canon, show
from .verifier import fmt_diff

IR_SPEC = r"""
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
"""


def _relevant_rows(o: Observation, table: str, pk: list[str], cap: int = 60) -> list[dict]:
    rows = o.pre_state.get(table, [])
    binds = set()
    full_scan = False
    for e in o.trace:
        if table.upper() in e.sql.upper().split():
            if not e.binds:
                full_scan = True
            binds |= {canon(b) for b in e.binds}
    if full_scan or not binds:
        return rows[:cap]
    sel = [r for r in rows if any(canon(v) in binds for v in r.values())]
    return sel[:cap]


def render_observation(o: Observation, proc: ProcInfo, max_events: int = 14) -> str:
    lines = [f"### Observación {o.id} ({o.origin}, camino {o.path})"]
    lines.append(f"- reloj (SYSDATE): {show(o.clock)}"
                 + (f"; secuencias inician en: {', '.join(f'{k}={v}' for k, v in o.seq_start.items())}"
                    if o.seq_start else ""))
    lines.append("- llamada: " + o.summary().split("] ", 1)[1].split(" -> ")[0])
    for t in o.pre_state:
        info = proc.tables[t]
        rows = _relevant_rows(o, t, info.pk)
        if rows:
            lines.append(f"- estado previo `{t}` ({len(rows)} de {len(o.pre_state[t])} filas):")
            for r in rows:
                lines.append("    " + ", ".join(f"{k}={show(v)}" for k, v in r.items()))
    if o.trace:
        lines.append("- SQL ejecutado (traza 10046):")
        for i, e in enumerate(o.trace[:max_events], 1):
            b = f" binds=[{', '.join(show(x) for x in e.binds)}]" if e.binds else ""
            err = f" ERROR {e.error}" if e.error else ""
            lines.append(f"    {i}. {e.sql}{b} filas={e.rows}{err}")
        if len(o.trace) > max_events:
            lines.append(f"    ... ({len(o.trace) - max_events} ejecuciones más)")
    else:
        lines.append("- SQL ejecutado: (ninguno)")
    if o.error:
        lines.append(f"- resultado: ERROR {o.error['code']}: {o.error['message']}")
    else:
        lines.append("- resultado: " + ", ".join(f"{k}={show(v)}" for k, v in (o.outputs or {}).items()))
    lines.append(f"- cambios de estado: {fmt_diff(o.diff)}")
    return "\n".join(lines)


def sample(observations: list[Observation], per_path: int = 3, limit: int = 30) -> list[Observation]:
    by = defaultdict(list)
    for o in observations:
        by[o.path].append(o)
    out = []
    for path, group in sorted(by.items(), key=lambda kv: -len(kv[1])):
        step = max(1, len(group) // per_path)
        out += group[::step][:per_path]
    return out[:limit]


def build(proc: ProcInfo, observations: list[Observation], per_path: int = 3, limit: int = 30) -> str:
    sig = proc.signature
    by = defaultdict(int)
    for o in observations:
        by[o.path] += 1
    parts = [
        f"# Expediente: {sig.name}",
        "",
        "Código fuente: **ofuscado (wrapped), no disponible**. Todo lo siguiente es observable.",
        "",
        "## Firma (USER_ARGUMENTS)",
        f"`{sig.describe()}`",
        "",
        "## Dependencias (USER_DEPENDENCIES)",
        "```sql",
        "\n\n".join(t.describe() for t in proc.tables.values()),
        "```",
        f"Secuencias: {', '.join(proc.sequences) or '(ninguna)'}",
        "",
        f"## Corpus: {len(observations)} observaciones, {len(by)} caminos distintos según la traza",
        "",
        "| camino | observaciones |",
        "| --- | --- |",
        *[f"| {p} | {n} |" for p, n in sorted(by.items(), key=lambda kv: -kv[1])],
        "",
        "## Muestra representativa",
        "",
    ]
    for o in sample(observations, per_path, limit):
        parts += [render_observation(o, proc), ""]
    parts.append(IR_SPEC)
    return "\n".join(parts)
