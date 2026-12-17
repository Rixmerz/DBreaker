#!/usr/bin/env bash
# Create a dedicated PostgreSQL cluster for the LEGACY (source) database, with libfaketime
# preloaded so DBreaker can set now()/current_timestamp per call, like Oracle's FIXED_DATE.
#
# libfaketime affects the whole server process, so the legacy clone gets its own cluster
# (port 5433) and the migration target keeps running on real time.
#
# The clone writes the timestamp file before each call ("YYYY-MM-DD HH:MM:SS" freezes the
# clock) and writes "+0" afterwards (real time). Requires: apt package libfaketime.
set -euo pipefail
VER="${PG_VERSION:-16}"
PORT="${DBK_PGSRC_PORT:-5433}"
CLOCK_FILE="${DBK_PGSRC_FAKETIME_FILE:-/var/lib/dbreaker/faketime/pg.rc}"
LIB="$(dpkg -L libfaketime | grep '/libfaketime.so.1$')"

mkdir -p "$(dirname "$CLOCK_FILE")"
echo "+0" > "$CLOCK_FILE"
chmod -R a+rwX "$(dirname "$CLOCK_FILE")"
pg_lsclusters | grep -q "^$VER *legacy " || pg_createcluster "$VER" legacy --port "$PORT" >/dev/null
cat > "/etc/postgresql/$VER/legacy/environment" <<ENV
LD_PRELOAD = '$LIB'
FAKETIME_TIMESTAMP_FILE = '$CLOCK_FILE'
FAKETIME_NO_CACHE = '1'
FAKETIME_DONT_FAKE_MONOTONIC = '1'
ENV
pg_ctlcluster "$VER" legacy restart 2>/dev/null || pg_ctlcluster "$VER" legacy start
su postgres -c "psql -p $PORT -tc \"select 1 from pg_roles where rolname = 'dbreaker'\"" | grep -q 1 || \
  su postgres -c "psql -p $PORT -c \"CREATE ROLE dbreaker LOGIN SUPERUSER PASSWORD 'dbreaker'\""
echo "legacy cluster on port $PORT, clock file $CLOCK_FILE"
