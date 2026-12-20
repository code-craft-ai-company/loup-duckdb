#!/usr/bin/env bash
# E00.12: the Loup runner's test discovery (tests/harness/sqllogictest/discover.loup) must list the same files,
# with the same tags, as the reference unittest (`unittest --list-tests '*'`), and select the same files for a few
# Catch specs.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
REF="$LOUP_DUCKDB_SCRATCH/reference/release/test/unittest"
cd "$ROOT/third_party/duckdb-1.5.6"
fail=0
for spec in "*" "" "[select]" "test/sql/types/*" "*window*" "[parquet],[csv]" "*.test_slow" "~[.]"; do
    # unittest --list-tests exits with the number of tests it listed, so its status is ignored.
    want="$( { "$REF" --list-tests "$spec" 2>/dev/null || true; } | awk -F'\t' '$1 ~ /\.test(_slow|_coverage)?$/' | LC_ALL=C sort)"
    got="$(loup run "$ROOT/tests/harness/list_tests.loup" "$spec")"
    if [ "$want" = "$got" ]; then
        echo "spec '$spec': equal, $(printf '%s\n' "$got" | grep -c .) files"
    else
        echo "spec '$spec': DIFFERENT" >&2
        diff <(printf '%s\n' "$want") <(printf '%s\n' "$got") | head -10 >&2
        fail=1
    fi
done
exit "$fail"
