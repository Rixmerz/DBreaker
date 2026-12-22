"""Dossier for the inference engine (LLM or agent).

Contains ONLY the observable surface: signature and dependencies from the data
dictionary, table DDL, and observations (inputs, clock, relevant prior state,
traced SQL, outputs, diff). Never the source code.
"""
from __future__ import annotations

from collections import defaultdict

from ..model import Observation, ProcInfo
from ..values import canon, show
from .verifier import fmt_diff

IR_SPEC = r"""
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
    lines = [f"### Observation {o.id} ({o.origin}, path {o.path})"]
    if o.session:
        lines.append(f"- database session {o.session}, step {o.step} "
                     f"({'new session' if o.step == 0 else 'same session as the previous step'})")
    lines.append(f"- clock (SYSDATE): {show(o.clock)}"
                 + (f"; sequences start at: {', '.join(f'{k}={v}' for k, v in o.seq_start.items())}"
                    if o.seq_start else ""))
    lines.append("- call: " + o.summary().split("] ", 1)[1].split(" -> ")[0])
    for t in o.pre_state:
        info = proc.tables[t]
        rows = _relevant_rows(o, t, info.pk)
        if rows:
            lines.append(f"- prior state `{t}` ({len(rows)} of {len(o.pre_state[t])} rows):")
            for r in rows:
                lines.append("    " + ", ".join(f"{k}={show(v)}" for k, v in r.items()))
    if o.trace:
        lines.append("- executed SQL (10046 trace):")
        for i, e in enumerate(o.trace[:max_events], 1):
            b = f" binds=[{', '.join(show(x) for x in e.binds)}]" if e.binds else ""
            err = f" ERROR {e.error}" if e.error else ""
            lines.append(f"    {i}. {e.sql}{b} rows={e.rows}{err}")
        if len(o.trace) > max_events:
            lines.append(f"    ... ({len(o.trace) - max_events} more executions)")
    else:
        lines.append("- executed SQL: (none)")
    if o.error:
        lines.append(f"- result: ERROR {o.error['code']}: {o.error['message']}")
    else:
        lines.append("- result: " + ", ".join(f"{k}={show(v)}" for k, v in (o.outputs or {}).items()))
    lines.append(f"- state changes: {fmt_diff(o.diff)}")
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
        f"# Dossier: {sig.name}",
        "",
        "Source code: **obfuscated (wrapped), not available**. Everything below is observable.",
        "",
        "## Signature (USER_ARGUMENTS)",
        f"`{sig.describe()}`",
        "",
        "## Dependencies (USER_DEPENDENCIES)",
        "```sql",
        "\n\n".join(t.describe() for t in proc.tables.values()),
        "```",
        f"Sequences: {', '.join(proc.sequences) or '(none)'}",
        "",
        f"## Corpus: {len(observations)} observations, {len(by)} distinct paths according to the trace",
        "",
        "| path | observations |",
        "| --- | --- |",
        *[f"| {p} | {n} |" for p, n in sorted(by.items(), key=lambda kv: -kv[1])],
        "",
        "## Representative sample",
        "",
    ]
    for o in sample(observations, per_path, limit):
        parts += [render_observation(o, proc), ""]
    parts.append(IR_SPEC)
    return "\n".join(parts)
