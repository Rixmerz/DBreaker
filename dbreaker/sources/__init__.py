"""Source (legacy) engines. ``DBK_SOURCE`` selects one: oracle (default), postgres or sqlserver."""
from __future__ import annotations

import os


def open_clone():
    engine = os.environ.get("DBK_SOURCE", "oracle").lower()
    if engine == "postgres":
        from .postgres_source import PostgresSourceClone
        return PostgresSourceClone()
    if engine == "sqlserver":
        from .sqlserver_source import SqlServerSourceClone
        return SqlServerSourceClone()
    if engine == "oracle":
        from ..oracle.clone import OracleClone
        return OracleClone()
    raise ValueError(f"unknown DBK_SOURCE {engine!r} (oracle | postgres | sqlserver)")
