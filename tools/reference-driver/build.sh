#!/usr/bin/env bash
# Build the host-only reference tools against the reference build (tools/build-reference.sh): parse_dump (E00.11).
# Never shipped (D2). Output: $LOUP_DUCKDB_SCRATCH/reference/tools/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
. "$ROOT/tools/env.sh"
UP="$ROOT/third_party/duckdb-1.5.6"
REF="$LOUP_DUCKDB_SCRATCH/reference/release"
OUT="$LOUP_DUCKDB_SCRATCH/reference/tools"
[ -f "$REF/src/libduckdb.so" ] || { echo "reference-driver: run tools/build-reference.sh first" >&2; exit 1; }
mkdir -p "$OUT"
INC=(-I "$ROOT/tools/reference-driver/shim" -I "$UP/src/include" -I "$UP/test/include" -I "$UP/test/sqlite"
     -I "$UP/third_party/fmt/include" -I "$UP/third_party/re2")
g++ -std=c++17 -O1 -w "${INC[@]}" "$ROOT/tools/reference-driver/parse_dump.cpp" "$UP/test/sqlite/sqllogic_parser.cpp" \
    -L "$REF/src" -lduckdb -Wl,-rpath,"$REF/src" -o "$OUT/parse_dump"
echo "built $OUT/parse_dump"
