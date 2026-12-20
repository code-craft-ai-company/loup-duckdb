#!/usr/bin/env bash
# Build the CLI binary into build/duckdb with the pinned toolchain.
# Route: `loup build --runtime libos` (loup-llvm + the Loup libOS + loup-llbe): a static executable with no
# clang and no libc, the closest host lane to Helios (decision D2, specs/compatibility-target.md).
set -euo pipefail
cd "$(dirname "$0")/.."
. tools/env.sh
ulimit -c 0
mkdir -p build
set +o pipefail
loup build --runtime libos -o build/duckdb "$@" 2>&1 | grep -v "W_ANY_IN_AOT_MODE"
status=${PIPESTATUS[0]}
set -o pipefail
exit "$status"
