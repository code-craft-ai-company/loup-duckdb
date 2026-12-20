#!/usr/bin/env bash
# E00.11: the Loup sqllogictest reader (tests/harness/sqllogictest/parser.loup) must read every upstream test file
# into the same records as upstream's own parser (tools/reference-driver/parse_dump.cpp, built by
# tools/reference-driver/build.sh). Dumps both for every .test, .test_slow and .test_coverage file and compares.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
D="$LOUP_DUCKDB_SCRATCH/parse-dump"
mkdir -p "$D"
[ -x "$LOUP_DUCKDB_SCRATCH/reference/tools/parse_dump" ] || "$ROOT/tools/reference-driver/build.sh"
cd "$ROOT/third_party/duckdb-1.5.6"
find test -type f \( -name "*.test" -o -name "*.test_slow" -o -name "*.test_coverage" \) | sort >"$D/files.txt"
xargs -a "$D/files.txt" "$LOUP_DUCKDB_SCRATCH/reference/tools/parse_dump" >"$D/reference.txt"
loup run "$ROOT/tests/harness/parse_dump.loup" "$D/files.txt" "$D/loup.txt"
if cmp -s "$D/reference.txt" "$D/loup.txt"; then
    echo "parser dump: equal on $(grep -c '^END' "$D/loup.txt") files, $(grep -vc '^FILE\|^END' "$D/loup.txt") records," \
         "$(grep -c '^ERROR' "$D/loup.txt" || true) parse errors"
else
    diff "$D/reference.txt" "$D/loup.txt" | head -20
    echo "parser dump: DIFFERENT (reference $D/reference.txt, Loup $D/loup.txt)" >&2
    exit 1
fi
