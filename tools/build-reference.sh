#!/usr/bin/env bash
# Build the reference DuckDB v1.5.6: the differential oracle, host only, never shipped or linked (D2).
#
#   tools/build-reference.sh                  # release (E00.6): duckdb, unittest, benchmark_runner
#   tools/build-reference.sh deterministic    # the same with tools/reference-patches applied (E00.47)
#
# Out-of-source build into $LOUP_DUCKDB_SCRATCH/reference/<variant>, with the in-tree extensions this port targets
# linked statically. The release variant builds third_party/duckdb-1.5.6 as it is (never edited). The deterministic
# variant builds a copy under $LOUP_DUCKDB_SCRATCH/reference/src-deterministic with tools/reference-patches/*.patch
# applied: there every unseeded RandomEngine takes its seed from LOUP_DUCKDB_RANDOM_SEED when that is set, and
# LOUP_DUCKDB_ZERO_INITIALIZE zeroes buffers (as unittest --zero-initialize), so files it writes are reproducible
# (byte-identical comparisons, D4; run them with threads=1 and both variables set).
#
# cmake and ninja come from a virtualenv under $LOUP_DUCKDB_SCRATCH, so nothing is installed system-wide. The build
# takes one of the machine's two native-build slots (shared with loup-postgresql, as tools/bin/loup does). The
# toolchain used (GCC, glibc, libstdc++) is recorded next to the binaries: EXPLAIN order and printed doubles depend
# on it (E08.2, E18.24).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
VARIANT="${1:-release}"
UPSTREAM="$ROOT/third_party/duckdb-1.5.6"
OUT="$LOUP_DUCKDB_SCRATCH/reference/$VARIANT"
VENV="$LOUP_DUCKDB_SCRATCH/venv-build"
JOBS="${JOBS:-3}"

"$ROOT/tools/fetch-upstream.sh" >/dev/null
case "$VARIANT" in
release)
    SRC="$UPSTREAM" ;;
deterministic)
    SRC="$LOUP_DUCKDB_SCRATCH/reference/src-deterministic"
    stamp="$(cat "$ROOT"/tools/reference-patches/*.patch | sha256sum | cut -c1-16)"
    if [ "$(cat "$SRC/.loup-duckdb-patches" 2>/dev/null)" != "$stamp" ]; then
        rm -rf "$SRC" && mkdir -p "$SRC"
        git -C "$UPSTREAM" archive HEAD | tar -x -C "$SRC"
        for p in "$ROOT"/tools/reference-patches/*.patch; do
            patch -s -p1 -d "$SRC" <"$p"
        done
        echo "$stamp" >"$SRC/.loup-duckdb-patches"
    fi ;;
*)
    echo "build-reference: unknown variant '$VARIANT' (release or deterministic)" >&2; exit 2 ;;
esac

if [ ! -x "$VENV/bin/cmake" ] || [ ! -x "$VENV/bin/ninja" ]; then
    python3 -m venv "$VENV"
    "$VENV/bin/pip" install --quiet "cmake>=3.29,<4" "ninja>=1.11"
fi
export PATH="$VENV/bin:$PATH"

mkdir -p "$OUT"
cmake -S "$SRC" -B "$OUT" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++ \
    -DOVERRIDE_GIT_DESCRIBE=v1.5.6-0-g069cc9f9b5 \
    -DBUILD_EXTENSIONS="core_functions;json;parquet;icu;tpch;tpcds;autocomplete" \
    -DBUILD_UNITTESTS=1 -DBUILD_BENCHMARKS=1 \
    -DENABLE_EXTENSION_AUTOLOADING=0 -DENABLE_EXTENSION_AUTOINSTALL=0 >"$OUT/configure.log"

dir="$LOUP_BUILD_LOCKS"
busy=75
while :; do
    for lock in "$dir/native-build.lock" "$dir/native-build-2.lock"; do
        set +e
        flock -n -E "$busy" "$lock" cmake --build "$OUT" --parallel "$JOBS"
        rc=$?
        set -e
        [ "$rc" -ne "$busy" ] && break 2
    done
    sleep 30
done
[ "$rc" -eq 0 ] || exit "$rc"

{
    echo "variant: $VARIANT"
    echo "duckdb: $("$OUT/duckdb" -version)"
    echo "gcc: $(gcc --version | head -1)"
    echo "glibc: $(ldd --version | head -1)"
    echo "libstdc++: $(readlink -f "$(g++ -print-file-name=libstdc++.so.6)")"
    echo "built: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
} >"$OUT/TOOLCHAIN.txt"
cat "$OUT/TOOLCHAIN.txt"
"$ROOT/tools/fetch-upstream.sh" >/dev/null   # the upstream tree is still untouched
echo "reference build: $OUT"
