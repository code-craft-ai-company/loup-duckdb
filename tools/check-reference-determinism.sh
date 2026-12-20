#!/usr/bin/env bash
# Check that the deterministic reference build (E00.47) writes reproducible files.
#
#   tools/check-reference-determinism.sh [DUCKDB]    # default: the deterministic reference build
#
# Runs one workload twice with the same LOUP_DUCKDB_RANDOM_SEED and once with another, threads=1, and compares
# every file it writes: a plain and an encrypted .duckdb file, a WAL left by a session that skips the shutdown
# checkpoint, and CSV, JSON and Parquet (plain, zstd, encrypted) output. The two runs with one seed must be
# byte-identical; the other seed must change the files that hold random values (database identifier, nonces).
# LOUP_DUCKDB_ZERO_INITIALIZE=1 zeroes buffers: upstream leaves some bytes of a .duckdb file unwritten (the gap
# between an uncompacted FSST segment's symbol table and its dictionary, padding in block headers), and without it
# they hold whatever the heap held before.
# E13.55 runs loup-duckdb through the same workload.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
DUCKDB="${1:-$LOUP_DUCKDB_SCRATCH/reference/deterministic/duckdb}"
WORK="$LOUP_DUCKDB_SCRATCH/determinism"
rm -rf "$WORK" && mkdir -p "$WORK"

workload() {
    local dir="$1"
    mkdir -p "$dir"
    (cd "$dir" && "$DUCKDB" -batch -bail <<'SQL' >/dev/null
SET threads = 1;
-- No httpfs: encrypted writes use mbedtls with RandomEngine's nonces, as upstream's tests do.
SET force_mbedtls_unsafe = true;
ATTACH 'plain.duckdb' AS p;
CREATE TABLE p.t AS
    SELECT i, i % 97 AS k, 'row ' || i AS s, i * 0.5 AS d, uuid() AS u, DATE '2000-01-01' + (i % 9000)::INTEGER AS dt
    FROM range(300000) r(i);
CREATE TABLE p.n AS SELECT i, [i, i + 1] AS l, {'a': i, 'b': 'x' || i} AS st FROM range(5000) r(i);
CHECKPOINT p;
ATTACH 'encrypted.duckdb' AS e (ENCRYPTION_KEY 'loup-duckdb-test-key');
CREATE TABLE e.t AS SELECT * FROM p.t;
CHECKPOINT e;
COPY p.t TO 'out.csv';
COPY p.n TO 'out.json';
COPY p.t TO 'out.parquet' (FORMAT parquet);
COPY p.t TO 'out-zstd.parquet' (FORMAT parquet, COMPRESSION zstd);
PRAGMA add_parquet_key('k1', '0123456789112345');
COPY p.t TO 'out-encrypted.parquet' (FORMAT parquet, ENCRYPTION_CONFIG {footer_key: 'k1'});
SQL
    )
    (cd "$dir" && "$DUCKDB" -batch -bail <<'SQL' >/dev/null
SET threads = 1;
ATTACH 'wal.duckdb' AS w;
CREATE TABLE w.t AS SELECT i, 'v' || i AS s FROM range(1000) r(i);
CHECKPOINT w;
PRAGMA disable_checkpoint_on_shutdown;
INSERT INTO w.t SELECT i, 'w' || i FROM range(1000, 2000) r(i);
DELETE FROM w.t WHERE i % 7 = 0;
SQL
    )
}

export LOUP_DUCKDB_ZERO_INITIALIZE=1
LOUP_DUCKDB_RANDOM_SEED=42 workload "$WORK/seed42-a"
LOUP_DUCKDB_RANDOM_SEED=42 workload "$WORK/seed42-b"
LOUP_DUCKDB_RANDOM_SEED=43 workload "$WORK/seed43"

fail=0
for f in $(cd "$WORK/seed42-a" && find . -type f | sort); do
    size="$(stat -c %s "$WORK/seed42-a/$f")"
    if cmp -s "$WORK/seed42-a/$f" "$WORK/seed42-b/$f"; then same="identical"; else same="DIFFERENT"; fail=1; fi
    if cmp -s "$WORK/seed42-a/$f" "$WORK/seed43/$f"; then other="same with seed 43"; else other="differs with seed 43"; fi
    printf '%-26s %10s bytes  seed 42 twice: %-9s  %s\n' "$f" "$size" "$same" "$other"
done
for f in plain.duckdb encrypted.duckdb out-encrypted.parquet; do
    if cmp -s "$WORK/seed42-a/$f" "$WORK/seed43/$f"; then
        echo "check-reference-determinism: $f does not depend on the seed: is the patch applied?" >&2; fail=1
    fi
done
[ -f "$WORK/seed42-a/wal.duckdb.wal" ] || { echo "check-reference-determinism: no WAL was left" >&2; fail=1; }
[ "$fail" -eq 0 ] && echo "deterministic: $DUCKDB"
exit "$fail"
