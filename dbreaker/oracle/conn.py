from __future__ import annotations

import oracledb

from ..config import settings


def connect(user: str | None = None, password: str | None = None):
    c = oracledb.connect(user=user or settings.ora_user, password=password or settings.ora_password,
                         dsn=settings.ora_dsn)
    c.autocommit = False
    return c


def connect_sys():
    return oracledb.connect(user="sys", password=settings.ora_sys_password, dsn=settings.ora_dsn,
                            mode=oracledb.AUTH_MODE_SYSDBA)


def error_of(exc: oracledb.DatabaseError) -> dict:
    """ORA-20001: msg\\nORA-06512: ... -> {"code": -20001, "message": "msg"}."""
    (err,) = exc.args
    full = getattr(err, "message", str(err))
    first = full.strip().splitlines()[0]
    msg = first.split(": ", 1)[1] if first.startswith("ORA-") and ": " in first else first
    code = getattr(err, "code", 0) or 0
    return {"code": -int(code), "message": msg}
