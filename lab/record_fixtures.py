"""Record the real 10046 traces used by the parser tests (tests/fixtures/*.trc).

Usage: python lab/record_fixtures.py     (needs the Oracle lab)
"""
from __future__ import annotations

import os
import random
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import oracledb  # noqa: E402

from dbreaker.oracle.clone import OracleClone  # noqa: E402
from dbreaker.oracle.conn import connect  # noqa: E402

OUT = ROOT / "tests" / "fixtures"


def record(cur, tag: str, level: int, body) -> None:
    cur.execute(f"alter session set tracefile_identifier = '{tag}'")
    cur.execute(f"alter session set events '10046 trace name context forever, level {level}'")
    try:
        body()
    except oracledb.DatabaseError:
        pass
    cur.execute("alter session set events '10046 trace name context off'")
    cur.execute("select value from v$diag_info where name = 'Default Trace File'")
    name = os.path.basename(cur.fetchone()[0])
    cur.execute("select payload from v$diag_trace_file_contents where trace_filename = :f order by line_number", f=name)
    (OUT / f"{tag}.trc").write_text("".join(r[0] or "" for r in cur))
    print(f"recorded {tag}.trc")


def application(conn, cur) -> None:
    """60 calls as an application would make them: positional and named notation."""
    rng = random.Random(5)
    for i in range(60):
        out = cur.var(Decimal)
        try:
            if i % 3 == 0:
                cur.execute("begin pr_apply_payment(p_account_id => :a, p_amount => :b, p_final_balance => :c); end;",
                            a=rng.randint(100, 160), b=rng.choice([0, 500, 1000, 25000]), c=out)
            else:
                cur.callproc("pr_apply_payment", [rng.randint(100, 160), rng.choice([100, 2000, 50000]), out])
            conn.commit()
        except oracledb.DatabaseError:
            conn.rollback()


def main() -> None:
    clone = OracleClone()
    if not clone.has_baseline():
        clone.save_baseline()
    cur, conn = clone.cur, clone.conn
    clone.set_clock(datetime(2026, 1, 31, 10))
    record(cur, "payment", 12, lambda: cur.callproc("pr_apply_payment", [101, Decimal("1500.50"), cur.var(Decimal)]))
    record(cur, "delinquency", 12, lambda: cur.callproc("pr_evaluate_delinquency", [cur.var(Decimal)]))
    record(cur, "risk_function", 12, lambda: cur.callfunc("fn_risk_category", str, [3]))
    record(cur, "interest_error", 12, lambda: cur.callproc("pr_calculate_interest", [99999, cur.var(Decimal)]))
    conn.commit()  # release the row locks before another session touches the same accounts
    # a new connection: cursors already open when tracing starts have no SQL text in the trace
    app = connect()
    app_cur = app.cursor()
    record(app_cur, "app_session", 4, lambda: application(app, app_cur))
    app.close()
    conn.commit()
    clone._dirty = None  # calls were made behind the clone's back: restore everything
    clone.restore_baseline()
    clone.close()


if __name__ == "__main__":
    main()
