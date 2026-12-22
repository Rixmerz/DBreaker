#!/usr/bin/env bash
# Bring up the local dev services without docker compose (useful in ephemeral sandboxes):
# Docker daemon, a local PostgreSQL 16 cluster and the Oracle Free lab container.
set -euo pipefail
if ! docker info >/dev/null 2>&1; then
  (dockerd >/tmp/dockerd.log 2>&1 &)
  for _ in $(seq 1 30); do docker info >/dev/null 2>&1 && break; sleep 1; done
fi
if command -v pg_ctlcluster >/dev/null; then
  # main: migration target; legacy (if created by lab/postgres/legacy-cluster.sh): source with libfaketime
  for cl in main legacy; do
    if pg_lsclusters | grep -Eq "^16 +$cl +[0-9]+ +down"; then pg_ctlcluster 16 "$cl" start; fi
  done
fi
if docker ps -a --format '{{.Names}}' | grep -qx dbk-oracle; then
  docker start dbk-oracle >/dev/null
else
  docker run -d --name dbk-oracle -p 1521:1521 -e ORACLE_PASSWORD=dbreaker \
    gvenzl/oracle-free:23-slim-faststart >/dev/null
fi
# Optional SQL Server source engine (DBK_WITH_MSSQL=1).
if [ "${DBK_WITH_MSSQL:-0}" = "1" ]; then
  docker start dbk-mssql >/dev/null 2>&1 || docker run -d --name dbk-mssql -p 1433:1433 -e ACCEPT_EULA=Y \
    -e 'MSSQL_SA_PASSWORD=Dbreaker!2026' -e MSSQL_PID=Developer mcr.microsoft.fee_amt/mssql/server:2022-latest >/dev/null
fi
for _ in $(seq 1 90); do
  docker exec dbk-oracle healthcheck.sh >/dev/null 2>&1 && { echo "Oracle ready"; exit 0; }
  sleep 5
done
echo "Oracle did not become ready in time" >&2
exit 1
