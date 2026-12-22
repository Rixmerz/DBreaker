from decimal import Decimal
from pathlib import Path

from dbreaker.capture.tracefile import parse_trace, tables_touched

FIX = Path(__file__).parent / "fixtures"


def test_parses_user_sql_with_binds_and_rowcounts():
    ev = parse_trace((FIX / "payment.trc").read_text())
    assert [e.op for e in ev] == ["SELECT", "UPDATE", "INSERT"]
    assert all(e.dep == 1 for e in ev)
    assert ev[0].binds == [Decimal("101")] and ev[0].rows == 1
    assert ev[1].rows == 1
    assert "FOR UPDATE" in ev[0].sql


def test_filters_sys_recursive_and_optimizer_sql():
    raw = (FIX / "delinquency.trc").read_text()
    assert len(parse_trace(raw, keep_sys=True)) > len(parse_trace(raw))
    assert not any("OPT_DYN_SAMP" in e.sql for e in parse_trace(raw))


def test_cursor_loop_fetch_counts_and_repeated_execs():
    ev = parse_trace((FIX / "delinquency.trc").read_text())
    assert ev[0].op == "SELECT" and ev[0].rows > 1  # rows summed over the FETCHes
    updates = [e for e in ev if e.op == "UPDATE"]
    assert len(updates) > 5 and len({e.sql for e in updates}) <= 2


def test_zero_rows_select():
    ev = parse_trace((FIX / "interest_error.trc").read_text())
    assert len(ev) == 1 and ev[0].rows == 0


def test_tables_touched():
    t = tables_touched(parse_trace((FIX / "payment.trc").read_text()))
    assert t["accounts"] == {"SELECT", "UPDATE"}
    assert t["movements"] == {"INSERT"}
