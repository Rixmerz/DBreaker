# DBreaker

Migrate business logic trapped in **inaccessible** stored procedures (obfuscated with
`wrap`, lost sources, vanished vendor) by observing their behavior in a controlled clone,
**without reading the source code**, and certify equivalence against the original system.

> The LLM migrates; we certify the equivalence.

The verifier does not care who wrote the new code (an LLM, humans, a converter such as
ora2pg, or DBreaker's own inference engine), so it complements any migration instead of
competing with it.

## Status

The deliverables, from the simplest to the most ambitious:

1. **A business logic document** ([example](docs/BUSINESS_LOGIC.md)): what every routine does,
   in plain English, with its evidence and its open questions. No target database needed.
2. **A verdict on somebody else's migration** (`dbreaker shadow`).
3. **Migrated, certified code** (`dbreaker certify`) and a safe cutover (`live`, `router`).

| Phase (from the plan) | Status |
| --- | --- |
| 0 — MVP: reconstruct obfuscated PL/SQL from traces and prove equivalence | **done — yes** (blind Opus agents: 10/10 routines certified across Oracle, PostgreSQL and SQL Server, including triggers, autonomous transactions, package state, joins and GROUP BY) |
| 1 — Equivalence oracle as a product (certify third-party migrations, coverage) | **done** (`dbreaker shadow`) |
| 2 — Forensic mode (dump only, no traffic) | **done** (`dbreaker assess`) |
| 3 — Pure inference and other engines | **done**: PostgreSQL and SQL Server as source engines (blind agents certified), plus row-level capture for large tables, live shadow mode and a cutover router |

## Business logic document

```bash
python -m dbreaker document runs/pr_apply_payment runs/pr_calculate_interest --glossary lab/glossary.json
lab/document.sh      # the ten lab routines -> docs/BUSINESS_LOGIC.md and a printable .html
```

For each operation: purpose, information needed and returned, rules step by step, when it
refuses to proceed, fixed business values, information read and changed, real examples, and how
solid the evidence is. An appendix shows which operations touch which information.

- **The rules are not written by an LLM.** They are rendered deterministically from the handler
  that reproduces the observations. Titles, purposes and friendly names come from an optional
  glossary (`lab/glossary.json`) and never change a rule.
- **It says what it does not know.** `dbreaker/strength.py` injects small errors into the handler
  (`>` instead of `>=`, a slightly different threshold) and replays the evidence. An error that
  nothing notices becomes a question for someone who knows the business. On the ten lab routines
  5 of 95 injected errors go unnoticed, e.g. no daily total fell between 2,000,000 and 2,000,001.
- If any execution contradicts the rules, the section is marked as not final.
- It needs observations and a handler, so the legacy system still has to be observed on a clone;
  what it does not need is a target database or generated code.

## Phase 0 result: **yes**

An independent Opus agent with no access to the source reconstructed the 4 obfuscated
lab procedures using only the observation tools (`dossier`, `show`, `probe`, `check`).
Each handler was then certified with ~150 probes **generated at certification time** (the
agent could not have seen them), executed on the original Oracle and compared against the
IR and against the automatically generated PL/pgSQL:

| Procedure | Traffic | Agent probes | Training | Holdout IR | Holdout PL/pgSQL | Size (AST nodes) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `pr_apply_payment` | 222 | 13 | 235/235 | 142/142 | 142/142 | 147 | EQUIVALENT |
| `pr_calculate_interest` | 148 | 9 | 157/157 | 139/139 | 139/139 | 173 | EQUIVALENT |
| `pr_evaluate_delinquency` | 74 | 8 | 82/82 | 145/145 | 145/145 | 144 | EQUIVALENT |
| `fn_risk_category` | 222 | 46 | 268/268 | 143/143 | 143/143 | 115 | EQUIVALENT |

The holdout has fewer than 150 cases because probes whose state mutation violates an
Oracle constraint are discarded. Full evidence lives in `runs/<proc>/`: corpus, probes,
holdout, `handler.py` (the agent's IR), `<proc>.sql` (generated PL/pgSQL) and
`certificate.json`.

What the agent discovered through active probing that was not in the traffic:

- Risk category `B`, which never appeared in production, and the exact, strict thresholds
  (2M, 3M and 10M for SMB), found by boundary search.
- The implicit rounding of the rate to 4 decimals for delinquent accounts: a hidden
  `NUMBER(6,4)` variable turns `0.1875 × 1.5` into `0.2813`.
- That the rate is read from `tbl_rates` on every call, with bounds `>= min` and `< max`,
  and that overlapping tiers raise ORA-01422.
- The month-end logic of `pr_evaluate_delinquency` (a 5000 fee at any hour of the last day of the
  month) and the use of `TRUNC(SYSDATE)` in the 30-day rule.

Run: 41 tool calls, about 5.5 minutes and about 170k tokens at the agent's default effort.

### About names and certificates

The blind experiments ran while the simulated legacy systems were in Spanish. All identifiers,
data and messages were later renamed mechanically, one to one, in the sources, the stored
observations and the handlers; the agents were not run again. The original evidence is in git
history (commit `8b448e8`). After the rename the English labs were reinstalled and every handler
was certified again on the live engines with fresh probes: 29 certificates, all EQUIVALENT.

That re-certification exposed a flaw in the original one: random probes never produced a
successful `pr_reverse_transfer`, so its 198/198 said nothing about the main case on the target.
`certify` now requires fresh probes to reach every outcome known from the training observations
(success and each error code); otherwise the verdict is `INCOMPLETE`. All handlers pass the
stricter rule.

The tables in this README give the original experiment's figures; the holdouts and `certificate.json`
files in `runs*/` are those of the new certification, so their counts differ.

### Blind experiment protocol

1. Simulated production traffic was captured: 666 calls in about 18 s.
2. Before launching the agent, `lab/oracle/blackbox/` and the reference handlers
   (`tests/reference/`) were encrypted with a key never written to disk, and every derived
   artifact was deleted (including the PostgreSQL target schema). Nothing was committed to
   git until the experiment finished.
3. The agent received explicit rules: do not read sources or encrypted files, do not query
   Oracle or PostgreSQL directly, do not unwrap. It stated that it complied. Isolation is
   by protocol, not by sandbox.
4. Certification probes were generated after the agent finished, with a new seed.

Machinery control: the reference handlers (`tests/reference/`) were written with knowledge
of the source. They reproduce 100% of the traffic in the IR and in PostgreSQL, and a handler
with a subtle bug (missing the rate rounding) is rejected by the traffic (120/148).

## Lab v2 and Opus effort level

Lab v2 adds two procedures with the plan's "hard problems":

- `pr_transfer`: commissions by tier and segment with minimum and maximum, a daily limit,
  value date with a 14:00 cut-off skipping weekends and holidays, and a trigger (delegating
  to obfuscated code) that writes the audit trail.
- `pr_reverse_transfer`: logs every attempt with `PRAGMA AUTONOMOUS_TRANSACTION`; that
  write survives even when the call ends in error.

To measure which effort level is worth it, three blind Opus agents ran in parallel, each
with its own Oracle clone, the same corpus and the same brief. All three were certified with
the same 200 holdout probes per procedure; every sequence starts at a different value so the
certificate can tell which sequence feeds which column.

| Effort | Verdict | Holdout IR / PL/pgSQL | Own probes | Tool calls | Tokens | Time | Size (transfer / reverse) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| low | EQUIVALENT ×2 | 199/199 and 198/198 | 36 | 21 | ~143k | ~3.1 min | 409 / 240 |
| medium | EQUIVALENT ×2 | 199/199 and 198/198 | 77 | 36 | ~175k | ~5.3 min | 416 / 247 |
| high | EQUIVALENT ×2 | 199/199 and 198/198 | 67 | 43 | ~192k | ~6.3 min | 383 / 240 |

Reading: with these tools, **`low` is enough and the cheapest** (~25% fewer tokens, half the
time of `high`). Because the verifier rejects any error, effort is a cost knob, not a
correctness knob: start at `low` and escalate only when `check` does not converge or
`certify` fails. `high` produced the shortest program and also found a weakness in the
certifier itself (all sequences started at the same value), which has been fixed. Caveat:
one run per level, so no statistical significance; harder procedures may separate the
levels — lab v3 below tried exactly that.

## Lab v3: package state

`pkg_teller.withdraw` lives in a package whose body keeps **session globals**: a running total
per database session (cap 500,000) and a call counter that adds a 300 fee on every third
counted withdrawal. Its behavior depends on earlier calls in the same session, so it cannot
be explained call by call. DBreaker now:

- captures traffic and probes as **database sessions** (`session`, `step` on each
  observation; `DBMS_SESSION.RESET_PACKAGE` starts a fresh session);
- offers session variables in the IR (`db.session_get/session_set`), not undone on errors,
  shared by all routines of a package; the verifier carries them across the steps of a
  session;
- emulates them in PostgreSQL with a per-backend store written through an autonomous
  `dblink` session, because Oracle package state survives rollbacks;
- generates multi-call session probes; the CLI exposes `probe ... --then 'p=v,...'`.

A stateless handler explains only 399/457 traffic observations; the reference handler with
session state explains all of them and is certified on IR and PostgreSQL.

Blind run, three Opus agents again, same holdout (200 probe sessions = 638 calls):

| Effort | Verdict | Holdout IR / PL/pgSQL (calls) | Own probe calls | Tool calls | Tokens | Time | Size |
| --- | --- | --- | --- | --- | --- | --- | --- |
| low | EQUIVALENT | 638/638 | 33 | 7 | ~95k | ~1.0 min | 164 |
| medium | EQUIVALENT | 638/638 | 53 | 15 | ~106k | ~2.3 min | 164 |
| high | EQUIVALENT | 638/638 | 56 | 17 | ~127k | ~2.3 min | 170 |

All three found the non-obvious details by probing sessions: the counter only advances for
calls that get past the account read (an insufficient-balance failure still uses up a
position), the cap counts amounts but not fees, and failed calls do not add to the total.
The conclusion from lab v2 holds: **`low` is sufficient and cheapest** for this class of
logic; escalate only when `check` stalls.

## Oracle versions

| Version | Lab v1 (4 procs) | Lab v2 (trigger + autonomous) | Agent handlers inferred on 26ai |
| --- | --- | --- | --- |
| 26ai Free 23.26 | EQUIVALENT | EQUIVALENT | — (origin) |
| 21c XE | EQUIVALENT | EQUIVALENT | 100% of traffic and holdout |
| 18c XE | EQUIVALENT | EQUIVALENT | 100% of traffic and holdout |

Behavior inferred on one version is portable to the others. For versions without
`V$DIAG_TRACE_FILE_CONTENTS` (before 12.2) or without `ALTER SEQUENCE ... RESTART` (before
18c), the clone switches automatically to a portable path:

- it reads the trace file through a BFILE (requires `CREATE ANY DIRECTORY`);
- it resets sequences by moving them with `INCREMENT BY`.

Both paths were tested by forcing them on 18c (`DBK_TRACE_READER=bfile`,
`DBK_SEQ_RESET=increment`). 11g requires python-oracledb thick mode (Instant Client) and was
not tested.

## Phase 1: shadow verifier for third-party migrations

`python -m dbreaker shadow <proc> code.sql` installs PL/pgSQL written by anyone (ora2pg,
SCT, an LLM or a person) and compares it with everything observed on the original Oracle.
The report is grouped by **behavior region** (trace path plus outcome) and states, per
region, whether it is ready for cutover, with counterexamples. With
`examples/pr_apply_payment.ora2pg_style.sql`, a literal translation with typical pitfalls, the
verifier marks two regions as not ready:

- the success region, because the implicit `%TYPE` rounding is missing;
- the -20001 region, because `||` with NULL nulls the whole message in PostgreSQL.

The other two regions are certified ready.

## Phase 2: forensic mode

`python -m dbreaker assess` sizes a migration from a **restored dump with no production
traffic**: dictionary facts (wrapped, packaged, dependencies, triggers, references to
`UTL_HTTP`/`UTL_FILE`/`DBMS_SCHEDULER`/... and database links), synthetic probes drawn from
the dump's own data domains, a path-saturation curve, observed error codes, commits inside
the call and trigger SQL. Each routine gets a readiness tier (green/amber/red) and an
explainable effort estimate. On the lab (9 routines, 40 probes each, 47 s):

| routine | tier | paths found | flags | est. hours |
| --- | --- | --- | --- | --- |
| `pr_transfer` | amber | 6 | triggers | 19.0 |
| `pkg_teller.withdraw` | amber | 5 | package state? | 16.5 |
| `pr_calculate_interest` | amber | 4 | discovery not saturated | 15.5 |
| `pr_reverse_transfer` | amber | 3 | commit inside, triggers | 14.5 |
| `pr_apply_payment` | green | 4 | — | 11.0 |
| `pr_evaluate_delinquency` | green | 3 | — | 11.0 |

(Figures from the original run; the current full report is `assessment_lab/ASSESSMENT.md`.) It is a sizing aid, not a certificate.

## Phase 3: other engines, large tables, live shadow, cutover router

### Source engines: PostgreSQL and SQL Server

Only the capture layer is engine-specific; the IR, verifier, explorer, certificates,
shadow verifier and router are shared. `DBK_SOURCE=oracle|postgres|sqlserver` selects the
legacy engine:

| Engine | Nested-SQL trace | Errors | Boundary semantics | Clock |
| --- | --- | --- | --- | --- |
| Oracle | 10046 trace (binds, rows) | `RAISE_APPLICATION_ERROR` / ORA codes | NUMBER as passed | `FIXED_DATE` |
| PostgreSQL | `auto_explain` (nested statements as client notices; values from plan conditions, actual rows) | custom SQLSTATE `XX9nn` → -209nn | `integer` parameters **round** | **libfaketime** on a dedicated legacy cluster, frozen per call |
| SQL Server | Extended Events `sp_statement_completed` with a per-call `event_file` | `THROW 50nnn` → -20nnn | `int` parameters **truncate** | machine-level only: `DBK_MSSQL_CLOCK_CMD` hook for a VM clone (see below) |

Each engine has its own black-box lab (`lab/postgres`, `lab/sqlserver`) and was attacked by a
blind Opus agent at `low` effort:

| Engine | Routine | Traffic | Agent probes | Holdout IR / PL/pgSQL | Agent time / tokens | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| PostgreSQL 16 | `sales.fn_register_sale` | 386 | 15 | 183/183 | ~1.3 min / ~89k | EQUIVALENT |
| SQL Server 2022 | `dbo.usp_transfer_stock` | 218 | 15 | 200/200 | ~1.1 min / ~89k | EQUIVALENT |

Two boundary findings surfaced on the way: PostgreSQL rounds a decimal passed to an
`integer` parameter (4.91 → 5) while SQL Server truncates it. DBreaker models the first with
an `INTEGER` argument type (the IR rounds, and the generated PL/pgSQL declares `integer`) and
records the second as the value the routine received. The PostgreSQL agent also discovered
on its own that a missing discount tier yields a NULL total and a NOT NULL violation.

### Clock control on non-Oracle sources

Oracle has `FIXED_DATE`; the other engines need help.

- **PostgreSQL — libfaketime.** `lab/postgres/legacy-cluster.sh` creates a separate cluster
  for the legacy database (port 5433) with `libfaketime` preloaded through the cluster's
  `environment` file (`FAKETIME_TIMESTAMP_FILE`, `FAKETIME_NO_CACHE=1`,
  `FAKETIME_DONT_FAKE_MONOTONIC=1`). It is a separate cluster because libfaketime affects the
  whole server, and the migration target must keep real time. Before each call the clone
  writes the instant to the timestamp file (freezing `now()`), and after the call it writes
  `+0`. The lab adds a clock-dependent routine, `sales.fn_current_price`: sales hours
  08:00-21:00, +10% on weekends, -15% on the 1st of the month.
  - Its reference handler is certified EQUIVALENT on 186/186 holdout calls with varied
    clocks, and the holdout found one branch the traffic had not.
  - A handler that ignores the clock explains only 143/256 traffic observations.
- **SQL Server — not with LD_PRELOAD.** The investigation went in three steps:
  - `sqlservr` carries the file capability `cap_net_bind_service`, which turns on glibc's
    secure-execution mode and makes it ignore `LD_PRELOAD`. Removing that capability fixes
    the loading.
  - Once loaded, interposing `clock_gettime` (which `GETDATE()` uses) breaks SQLPAL at
    startup. libfaketime 0.9.8 and 0.9.10 deadlock (single and multi-threaded variants, even
    with a `+0` offset). A minimal custom shim, and even a pass-through wrapper, also hang;
    the versioned-symbol variant segfaults. Interposing only `time`/`gettimeofday` works, but
    `GETDATE()` does not use them.
  - SQL Server's clock can therefore only be set at machine level. The SQL Server clone runs
    `DBK_MSSQL_CLOCK_CMD` (e.g. `ssh clone sudo date -s '{ts}'`) before each call and
    `DBK_MSSQL_CLOCK_RELEASE_CMD` after it. That hook is meant for a dedicated VM clone and
    is **not tested here** (no VM in this sandbox).

### Large tables: row-level capture

`DBK_CAPTURE=rows` (or `auto` above `DBK_ROWS_THRESHOLD` rows) avoids full snapshots:

- changed rows come from a flashback version query (`VERSIONS BETWEEN SCN`);
- read rows come from the equality predicates of the traced SQL, and the whole table is
  used when they cannot be bounded safely (OR, subqueries, no equality);
- the prior state is read after the call with `AS OF SCN`.

All three Oracle labs re-captured in row mode reproduce 100% of their traffic with the
reference handlers, keeping 0.8-7 prior-state rows per call (the cursor batch still needs
its full table).

### Live shadow mode

`python -m dbreaker live --suite v1` runs new production traffic through the legacy system,
which keeps serving every call, and compares each call with the migrated PL/pgSQL in real
time, per behavior region (`live/LIVE_REPORT.md`). On v1 with the agent-certified code: 45/45
new calls matched, replay latency p50 ≈ 18 ms.

### Cutover router

`python -m dbreaker router <proc> --sql migrated.sql` (or `--handler`) learns, from inputs,
clock features and rows looked up by input keys, which calls land in certified regions. It
routes to the new system only through decision-tree leaves that are pure and confirmed on a
validation split, using observed-value thresholds. It exports `ROUTER.md`, `router.json` and a
PL/pgSQL gateway function:

- with the fully certified handler, 100% of held-out calls go to the new system, with 0 unsafe;
- with the ora2pg-style translation (2/4 regions ready), it learns `p_amount <= 0 → new` and
  keeps everything else on legacy, again with 0 unsafe calls.

## Real-system readiness

What was added for running DBreaker on a real legacy database (runbook:
[docs/REAL_TEST.md](docs/REAL_TEST.md)):

- **Real calls.** `capture --calls calls.jsonl` replays a log of production calls on the clone
  (state evolving, or `--independent`). `harvest-calls` builds that log from 10046 traces of
  the application's sessions, in positional and named notation. Validated by tracing a
  simulated application (60 calls), harvesting, replaying and checking: 60/60 explained.
- **Restore at scale.** Only tables dirtied since the last restore are restored, plus their
  FK children. Oracle can restore with `FLASHBACK TABLE ... TO SCN`, whose cost follows the
  amount changed, not the table size. `DBK_RESTORE=auto` chooses by schema size.
- **IR for real SQL:**
  - joins (`join`/`left_join`, `r.alias.column`) and `GROUP BY`/`HAVING` via `db.aggregate`;
  - `db.aggregate_one` and scalar `max/min/avg`;
  - Oracle-semantics `upper/lower/trim/replace/instr/lpad/rpad/to_number/ceil/floor/sign/power/mod/nvl2/decode/to_char_date/to_date/months_between`;
  - `TIMESTAMP` (second precision), `CLOB` and `PLS_INTEGER` types.

  Each construct is translated to PL/pgSQL and tested IR-vs-PostgreSQL.
- **Know before you spend.** `assess` marks parameters and columns of types the IR cannot
  express (`REF CURSOR`, collections, `BOOLEAN`, `BLOB`, ...) as red. It marks SQL constructs
  seen in the trace that may need work (`CONNECT BY`, analytic functions, `MERGE`, `PIVOT`,
  regular expressions, `SYSTIMESTAMP`, ...) as amber.

Lab v4 (`pr_customer_statement`: joins, GROUP BY, text formatting, `DECODE`, `PLS_INTEGER`,
`TIMESTAMP` and `CLOB` columns) was reconstructed blind by an Opus agent at `low` effort in
~1.1 min and ~93k tokens. It was certified EQUIVALENT on 194/194 fresh probes (IR and
PL/pgSQL). Its feedback led to two IR fixes:

- qualified names in `aggregate` `order_by`, which were silently ignored;
- `aggregate_one`.

`pr_accounts_cursor` (`REF CURSOR` output) is correctly reported red by `assess`.

## Architecture

```
Legacy Oracle ──► Capture ──────────► Inference engine ──► IR with effects
(black box)       10046 trace,        LLM / agent proposes,   restricted Python
                  state before/       the verifier refutes     handler +
                  after, outputs      with counterexamples     evidence
                       ▲                                            │
                       │ active probes                              ▼
                  Explorer ◄──────── Differential verifier ◄── PL/pgSQL
                  (clock, mutations,  Oracle vs IR vs Postgres  (deterministic
                   boundaries; no     on never-seen probes       translator)
                   source)
```

| Plan component | Module | What it does |
| --- | --- | --- |
| Controlled clone | `dbreaker/oracle/clone.py` | `FIXED_DATE` for `SYSDATE`, sequences reset to known values, baseline restore by table copy (degraded mode: no Flashback or PDB snapshots needed), snapshot before/after |
| Capture (trace + dictionary) | `dbreaker/capture/tracefile.py`, `dbreaker/oracle/catalog.py` | Level-12 10046 parser (user recursive SQL with binds, rows and errors; filters SYS and optimizer SQL). Signature, transitive dependencies (called code and table triggers) and DDL from the dictionary, which stays visible for wrapped code |
| IR with effects | `dbreaker/ir/` | AST-validated Python subset with an explicit data API (`db.select_one/select_all/insert/update/autonomous_insert/...`), exact Decimal arithmetic, SQL three-valued logic, Oracle storage semantics (rounding to column scale, ORA-00001/01400/12899, rollback on error, autonomous writes survive) |
| Inference engine | `dbreaker/infer/` | Dossier with observable surface only; CEGIS loop (proposal → replay against all observations → counterexamples); shortest-program preference. Proposer: LLM via API, scripted (tests), or an agent driving the CLI |
| PL/pgSQL generation | `dbreaker/generate/` | **Deterministic** (no LLM) IR → PL/pgSQL translator plus a `compat` layer with Oracle semantics (controllable `SYSDATE`, `LAST_DAY`, `ADD_MONTHS`, 38-digit division, number→text conversion, `LEAST`/`GREATEST` NULL rules, `SUBSTR`, `RAISE_APPLICATION_ERROR`, autonomous transactions via `dblink`) |
| Active exploration | `dbreaker/explore/probes.py` | Source-free probes: calendar pivots (month/year end, leap day), mutations of dependent rows (parameter tables included), NULLs, missing keys, boundaries, short strings. Coverage measured by *trace paths* (set of SQL statements executed) |
| Differential verification | `dbreaker/certify.py`, `dbreaker/postgres/target.py` | Fresh probes generated at certification, run on the original Oracle and replayed in the IR and in PostgreSQL; compares error, outputs and final state diff |
| Business logic document | `dbreaker/document.py`, `dbreaker/strength.py` | Plain-English specification rendered from the handlers; mutation testing of the evidence |
| Shadow verifier (Phase 1) | `dbreaker/shadow.py` | Certifies third-party PL/pgSQL per behavior region |
| Forensic assessment (Phase 2) | `dbreaker/assess.py` | Dump-only inventory, risk flags, path saturation, effort estimate |
| Source engines (Phase 3) | `dbreaker/sources/` | PostgreSQL (`auto_explain`) and SQL Server (Extended Events) clones with the Oracle clone's interface |
| Live shadow | `dbreaker/live.py` | Legacy serves; migrated code compared per call and per region |
| Cutover router | `dbreaker/router.py` | Region-safe routing rules and PL/pgSQL gateway function |

## Lab

`lab/` holds the black box: a loan-portfolio schema, seed data and procedures with real
logic (branches, cursors, DML, exceptions, business constants, parameter tables, month-end
logic, implicit type rounding, triggers, autonomous transactions):

| Object | Signature |
| --- | --- |
| `pr_apply_payment` | `(p_account_id IN NUMBER, p_amount IN NUMBER, p_final_balance OUT NUMBER)` |
| `pr_calculate_interest` | `(p_account_id IN NUMBER, p_interest OUT NUMBER)` |
| `pr_evaluate_delinquency` | `(p_flagged OUT NUMBER)` — cursor batch |
| `fn_risk_category` | `(p_customer_id IN NUMBER) RETURN VARCHAR2` |
| `pr_transfer` (v2) | `(p_origin IN NUMBER, p_destination IN NUMBER, p_amount IN NUMBER, p_id OUT NUMBER, p_value_date OUT DATE)` |
| `pr_reverse_transfer` (v2) | `(p_id IN NUMBER, p_reason IN VARCHAR2)` |
| `pkg_teller.withdraw` (v3) | `(p_account_id IN NUMBER, p_amount IN NUMBER, p_balance OUT NUMBER)` — package state |
| `pr_customer_statement` (v4) | `(p_customer_id IN PLS_INTEGER, p_from IN DATE, p_summary OUT VARCHAR2, p_category OUT VARCHAR2)` |
| `pr_accounts_cursor` (v4) | `(p_customer_id IN NUMBER, p_rc OUT SYS_REFCURSOR)` — not supported, flagged red |

`lab/install.py` is the **only** code that reads `lab/oracle/blackbox*/*.sql`, and it
compiles them with `DBMS_DDL.CREATE_WRAPPED`: only obfuscated code remains in the database.
Oracle cannot wrap triggers, so the lab trigger only delegates to a wrapped procedure. The
`dbreaker` package never opens those files.

## Usage

```bash
docker compose -f lab/docker-compose.yml up -d          # Oracle Free + PostgreSQL
python -m venv .venv && .venv/bin/pip install -e '.[dev,llm]'
.venv/bin/python lab/install.py --reset                  # schema + obfuscated procedures

python -m dbreaker capture                               # "production" traffic -> runs/<proc>/
python -m dbreaker capture --calls calls.jsonl            # replay real calls instead of a lab workload
python -m dbreaker harvest-calls app.trc --procs P -o calls.jsonl   # real calls from application traces
python -m dbreaker capture --suite v2 --workdir runs_v2  # lab v2
python -m dbreaker dossier pr_apply_payment --print       # what the inference engine sees
python -m dbreaker probe pr_evaluate_delinquency --clock 2026-02-28T23:30:00   # active probing
python -m dbreaker check pr_apply_payment runs/pr_apply_payment/handler.py --save
python -m dbreaker infer pr_apply_payment                 # CEGIS loop with an LLM (ANTHROPIC_API_KEY)
python -m dbreaker certify pr_apply_payment -n 150        # holdout: Oracle vs IR vs PL/pgSQL
python -m dbreaker document runs/pr_apply_payment          # business logic document (no target database)
python -m dbreaker shadow pr_apply_payment code.sql       # Phase 1: certify third-party PL/pgSQL
python -m dbreaker assess --workdir assessment            # Phase 2: forensic assessment (no traffic)
python -m dbreaker live --suite v1                        # live shadow of migrated code
python -m dbreaker router pr_apply_payment --sql code.sql  # cutover router
sudo lab/postgres/legacy-cluster.sh && python lab/postgres/install.py --reset       # PG legacy + libfaketime
DBK_SOURCE=postgres  python -m dbreaker --workdir runs_pg    capture --suite pg     # PostgreSQL source
DBK_SOURCE=sqlserver python -m dbreaker --workdir runs_mssql capture --suite mssql  # SQL Server source
python -m dbreaker report
```

Environment: `DBK_ORACLE_DSN`, `DBK_ORACLE_USER`, `DBK_ORACLE_PASSWORD`,
`DBK_ORACLE_SYS_PASSWORD`, `DBK_PG_DSN`, `DBK_WORKDIR`, `DBK_MODEL`, `DBK_TRACE_READER`,
`DBK_SEQ_RESET`, `DBK_CAPTURE`, `DBK_ROWS_THRESHOLD`, `DBK_SOURCE`, `DBK_PGSRC_DSN`,
`DBK_PGSRC_SCHEMA`, `DBK_PGSRC_FAKETIME_FILE`, `DBK_MSSQL_HOST`/`PORT`/`USER`/`PASSWORD`/
`DATABASE`/`SCHEMA`, `DBK_MSSQL_CLOCK_CMD`, `DBK_MSSQL_CLOCK_RELEASE_CMD`, `DBK_RESTORE`
(`auto`/`copy`/`flashback`), `DBK_FLASHBACK_ABOVE_ROWS`.

Tests: `pytest` (PostgreSQL and Oracle tests are skipped when unavailable).
In an ephemeral sandbox without docker compose, `lab/dev-up.sh` starts Docker, PostgreSQL
and the Oracle lab container.

## Known limits

- The clone needs privileges production does not grant (`ALTER SYSTEM` for `FIXED_DATE`,
  reading trace files); that is why all privileged work happens on a clone.
- `FIXED_DATE` freezes `SYSDATE` but not `SYSTIMESTAMP`.
- Non-terminating divisions are matched at 38 significant digits; Oracle may internally use
  up to 40.
- Not modeled yet: effects outside the database (`UTL_HTTP`, `UTL_FILE`; `assess` flags them
  as red), foreign keys on the target, and package state read by a *different* routine of the
  same package within one session (supported by the IR/PG store, but certification replays
  one routine at a time).
- Package-state emulation in PostgreSQL is keyed by backend PID; a connection pool must call
  `compat.pkg_reset()` when it hands a connection to a new logical session.
- Blind-experiment isolation is by protocol, not by sandbox.

## Roadmap

In order of expected value:

1. **Pilot on a real schema** (3-5 routines), delivering the business logic document first.
2. **Probe what the evidence leaves open.** Turn the unnoticed errors of `strength.py` into
   targeted probes, so that `certify` closes exact boundaries instead of only reporting them.
3. **Coverage of real PL/SQL**: `REF CURSOR` and collection parameters, `MERGE`, analytic
   functions, `CONNECT BY`, regular expressions, `SYSTIMESTAMP`.
4. **Whole processes, not only routines**: sequences of calls across routines of one package or
   business process, in certification and in the document.
5. **Continuous integration** for the offline and PostgreSQL tests, and smaller evidence in git.
6. **Stronger experiments**: sandboxed blind isolation, several runs per effort level, and the
   `infer` API loop exercised with a real model.
7. Engine gaps: SQL Server clock on a VM clone (hook untested), row-level capture for PostgreSQL
   and SQL Server, live shadow fed by real CDC, a router aware of session state.

## License

DBreaker is licensed under the GNU Affero General Public License v3.0 only (AGPL-3.0-only). See [LICENSE](LICENSE).
