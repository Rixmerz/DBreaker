# Running DBreaker on a real system

This is the checklist for a first real test: a clone of your legacy database, a sample of
real calls, and 3–5 routines of medium complexity. Everything privileged happens on the
clone; production is at most traced read-only to harvest calls.

## 0. What you need

| Item | Notes |
| --- | --- |
| A **clone** of the legacy schema (Data Pump / RMAN / `pg_dump` / backup restore) | Never production. Oracle 18c or later (thin driver needs 12.1+; older paths are documented), PostgreSQL, or SQL Server. |
| Privileges **on the clone** | Oracle: `ALTER SESSION`, `ALTER SYSTEM` (for `FIXED_DATE`), `EXECUTE ON DBMS_FLASHBACK`, `SELECT ON V_$DIAG_INFO` and `V_$DIAG_TRACE_FILE_CONTENTS` (or `CREATE ANY DIRECTORY` for older versions), create table/sequence. See the `GRANTS` list in `lab/install.py`. |
| A **PostgreSQL** target | Not needed for the business logic document. Only used to install and run the generated PL/pgSQL (`DBK_PG_DSN`). Needs the `dblink` extension if routines use autonomous transactions or package state. |
| A sample of **real calls** | Hundreds per routine, ideally covering month-ends and unusual days. |
| Claude Code (or an `ANTHROPIC_API_KEY` for `dbreaker infer`) | The agent mode (agent driving the CLI) is the one validated in this repository. |

## 1. Triage before spending effort

```bash
export DBK_ORACLE_DSN=clonehost:1521/PDB DBK_ORACLE_USER=app DBK_ORACLE_PASSWORD=...
python -m dbreaker --workdir assessment assess -n 60
```

Read `assessment/ASSESSMENT.md`. Start with **green** routines, then amber ones. **Red** means a
construct the IR cannot express yet (e.g. a `REF CURSOR` or collection parameter, `BLOB`
columns, `UTL_HTTP`): keep those on the legacy system or migrate them by hand, and certify the
hand-written code with `dbreaker shadow`.

## 2. Get real calls

Option A — you already have them (application logs, queue messages): write a JSON Lines file,
one call per line:

```json
{"proc": "pr_apply_payment", "inputs": {"p_account_id": 101, "p_amount": 1500.5}, "clock": "2026-03-01T10:15:00"}
```

Add `"session": "<id>"` to consecutive calls made in the same database session (needed for
packaged routines that keep state).

Option B — harvest them from SQL traces of the application's sessions (a test environment, or
production if your policies allow read-only diagnostics):

```sql
-- for the application's sessions, e.g. via DBMS_MONITOR.SESSION_TRACE_ENABLE or a logon trigger
ALTER SESSION SET EVENTS '10046 trace name context forever, level 4';
```

```bash
python -m dbreaker harvest-calls traces/*.trc --procs pr_apply_payment pr_calculate_interest -o calls.jsonl
```

Enable tracing **before** the application connects. Cursors that were already open when tracing
starts have no SQL text in the trace; `harvest-calls` cannot identify those executions and prints
how many it lost.

## 3. Capture on the clone

```bash
python -m dbreaker --workdir runs capture --calls calls.jsonl      # state evolves as in production
python -m dbreaker --workdir runs capture --calls calls.jsonl --independent   # each call from the baseline
```

The first run saves a baseline. `DBK_RESTORE=auto` (default) keeps table copies for small
schemas and uses `FLASHBACK TABLE ... TO SCN` above `DBK_FLASHBACK_ABOVE_ROWS` rows. Only tables
dirtied since the last restore (plus their FK children) are restored. For large tables,
`DBK_CAPTURE=rows` (or `auto` above `DBK_ROWS_THRESHOLD`) captures only the rows each call read
or changed.

## 4. Infer (blind)

Seal or simply do not give the inference agent access to the source. Brief it with the prompt
used in this repository's experiments (see the README): it may only use
`dossier / show / probe / check` with your `--workdir`. Start at `low` effort; raise it only if
`check` stops converging.

## 5. Deliver the business logic document

```bash
python -m dbreaker --workdir runs document -o docs/BUSINESS_LOGIC --glossary glossary.json
```

This is the first deliverable, useful even if nothing is ever migrated. Write a glossary with
titles, purposes and the names the business uses (see `lab/glossary.json`), and review the listed
open points with someone who knows the business. For stronger evidence, run step 6 first: its
fresh probes are included in the document.

## 6. Certify, then shadow

```bash
python -m dbreaker --workdir runs certify pr_apply_payment -n 200
python -m dbreaker --workdir runs live --suite ...      # or wire LiveShadow into your own call path
python -m dbreaker --workdir runs router pr_apply_payment --handler runs/pr_apply_payment/handler.py
```

`certify` generates fresh probes at that moment, runs them on the original and compares with
the IR and the generated PL/pgSQL. Anything not EQUIVALENT comes with counterexamples.

## Known gaps to watch for

- `SYSTIMESTAMP`/`CURRENT_TIMESTAMP` are not frozen by `FIXED_DATE` (assess flags them).
- `TIMESTAMP` columns are compared at second precision; `CLOB` as text.
- Not expressible yet: `REF CURSOR`/collection/record/BOOLEAN parameters, `BLOB`/`RAW`/object
  columns, hierarchical queries, analytic functions, `MERGE`, `PIVOT`, regular expressions.
  `assess` reports them as red/amber so you see them before inference.
- SQL Server clock control requires a VM clone (`DBK_MSSQL_CLOCK_CMD`).
