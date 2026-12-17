# DBreaker

Migrate business logic trapped in **inaccessible** stored procedures (obfuscated with
`wrap`, lost sources, vanished vendor) by observing their behavior in a controlled clone,
**without reading the source code**, and certify equivalence against the original system.

> The LLM migrates; we certify the equivalence.

The verifier does not care who wrote the new code (an LLM, humans, a converter such as
ora2pg, or DBreaker's own inference engine), so it complements any migration instead of
competing with it.

> **Language note.** The simulated legacy system in `lab/` is a Spanish-language bank:
> its table and column names (`cuentas`, `movimientos`, ...), seed data and business error
> messages (`'Monto invalido'`) are *data under test* and are intentionally left untouched.
> Everything else in the repository is in English.

## Status

| Phase (from the plan) | Status |
| --- | --- |
| 0 — MVP: reconstruct obfuscated PL/SQL from traces and prove equivalence | **done — yes** (blind Opus agents, 6/6 procedures certified) |
| 1 — Equivalence oracle as a product (certify third-party migrations, coverage) | **done** (`dbreaker shadow`) |
| 2 — Forensic mode (dump only, no traffic) | see [Phase 2](#phase-2-forensic-mode) |
| 3 — Pure inference and other engines | see [Roadmap](#roadmap) |

## Phase 0 result: **yes**

An independent Opus agent with no access to the source reconstructed the 4 obfuscated
lab procedures using only the observation tools (`dossier`, `show`, `probe`, `check`).
Each handler was then certified with ~150 probes **generated at certification time** (the
agent could not have seen them), executed on the original Oracle and compared against the
IR and against the automatically generated PL/pgSQL:

| Procedure | Traffic | Agent probes | Training | Holdout IR | Holdout PL/pgSQL | Size (AST nodes) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `pr_aplicar_pago` | 222 | 13 | 235/235 | 142/142 | 142/142 | 147 | EQUIVALENT |
| `pr_calcular_interes` | 148 | 9 | 157/157 | 139/139 | 139/139 | 173 | EQUIVALENT |
| `pr_evaluar_mora` | 74 | 8 | 82/82 | 145/145 | 145/145 | 144 | EQUIVALENT |
| `fn_categoria_riesgo` | 222 | 46 | 268/268 | 143/143 | 143/143 | 115 | EQUIVALENT |

The holdout has fewer than 150 cases because probes whose state mutation violates an
Oracle constraint are discarded. Full evidence lives in `runs/<proc>/`: corpus, probes,
holdout, `handler.py` (the agent's IR), `<proc>.sql` (generated PL/pgSQL) and
`certificate.json`.

What the agent discovered through active probing that was not in the traffic:

- Risk category `B`, which never appeared in production, and the exact, strict thresholds
  (2M, 3M and 10M for PYME), found by boundary search.
- The implicit rounding of the rate to 4 decimals for delinquent accounts: a hidden
  `NUMBER(6,4)` variable turns `0.1875 × 1.5` into `0.2813`.
- That the rate is read from `tbl_tasas` on every call, with bounds `>= min` and `< max`,
  and that overlapping tiers raise ORA-01422.
- The month-end logic of `pr_evaluar_mora` (a 5000 fee at any hour of the last day of the
  month) and the use of `TRUNC(SYSDATE)` in the 30-day rule.

Run: 41 tool calls, about 5.5 minutes and about 170k tokens at the agent's default effort.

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

- `pr_transferir`: commissions by tier and segment with minimum and maximum, a daily limit,
  value date with a 14:00 cut-off skipping weekends and holidays, and a trigger (delegating
  to obfuscated code) that writes the audit trail.
- `pr_reversar_transferencia`: logs every attempt with `PRAGMA AUTONOMOUS_TRANSACTION`; that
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
levels (see [lab v3](#lab-v3-package-state)).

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
`examples/pr_aplicar_pago.ora2pg_style.sql`, a literal translation with typical pitfalls, the
verifier marks two regions as not ready:

- the success region, because the implicit `%TYPE` rounding is missing;
- the -20001 region, because `||` with NULL nulls the whole message in PostgreSQL.

The other two regions are certified ready.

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
| Shadow verifier (Phase 1) | `dbreaker/shadow.py` | Certifies third-party PL/pgSQL per behavior region |

## Lab

`lab/` holds the black box: a loan-portfolio schema, seed data and procedures with real
logic (branches, cursors, DML, exceptions, business constants, parameter tables, month-end
logic, implicit type rounding, triggers, autonomous transactions):

| Object | Signature |
| --- | --- |
| `pr_aplicar_pago` | `(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo_final OUT NUMBER)` |
| `pr_calcular_interes` | `(p_cuenta_id IN NUMBER, p_interes OUT NUMBER)` |
| `pr_evaluar_mora` | `(p_marcadas OUT NUMBER)` — cursor batch |
| `fn_categoria_riesgo` | `(p_cliente_id IN NUMBER) RETURN VARCHAR2` |
| `pr_transferir` (v2) | `(p_origen IN NUMBER, p_destino IN NUMBER, p_monto IN NUMBER, p_id OUT NUMBER, p_fecha_valor OUT DATE)` |
| `pr_reversar_transferencia` (v2) | `(p_id IN NUMBER, p_motivo IN VARCHAR2)` |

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
python -m dbreaker capture --suite v2 --workdir runs_v2  # lab v2
python -m dbreaker dossier pr_aplicar_pago --print       # what the inference engine sees
python -m dbreaker probe pr_evaluar_mora --clock 2026-02-28T23:30:00   # active probing
python -m dbreaker check pr_aplicar_pago runs/pr_aplicar_pago/handler.py --save
python -m dbreaker infer pr_aplicar_pago                 # CEGIS loop with an LLM (ANTHROPIC_API_KEY)
python -m dbreaker certify pr_aplicar_pago -n 150        # holdout: Oracle vs IR vs PL/pgSQL
python -m dbreaker shadow pr_aplicar_pago code.sql       # Phase 1: certify third-party PL/pgSQL
python -m dbreaker report
```

Environment: `DBK_ORACLE_DSN`, `DBK_ORACLE_USER`, `DBK_ORACLE_PASSWORD`,
`DBK_ORACLE_SYS_PASSWORD`, `DBK_PG_DSN`, `DBK_WORKDIR`, `DBK_MODEL`, `DBK_TRACE_READER`,
`DBK_SEQ_RESET`.

Tests: `pytest` (PostgreSQL and Oracle tests are skipped when unavailable).

## Known limits

- The clone needs privileges production does not grant (`ALTER SYSTEM` for `FIXED_DATE`,
  reading trace files); that is why all privileged work happens on a clone.
- `FIXED_DATE` freezes `SYSDATE` but not `SYSTIMESTAMP`.
- Non-terminating divisions are matched at 38 significant digits; Oracle may internally use
  up to 40.
- Not modeled yet: effects outside the database (`UTL_HTTP`, `UTL_FILE`) and foreign keys on
  the target.
- The prior state is captured in full for the tables read: fine for the lab; large tables
  would need capturing only the rows the trace touches.
- Blind-experiment isolation is by protocol, not by sandbox.
