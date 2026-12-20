# Source this file: `. tools/env.sh`
# Puts the project's pinned Loup toolchain (Loup Lite 1.36.1, installed in ~/.loup) first on PATH.
LOUP_DUCKDB_LOUP_VERSION="1.36.1"
LOUP_HOME="${LOUP_HOME:-$HOME/.loup}"
export PATH="$LOUP_HOME/bin:$PATH"
if ! loup --version 2>/dev/null | grep -q "^loup ${LOUP_DUCKDB_LOUP_VERSION} "; then
    echo "tools/env.sh: expected Loup ${LOUP_DUCKDB_LOUP_VERSION} in ${LOUP_HOME}; install with:" >&2
    echo "  sh loup-install.sh --version ${LOUP_DUCKDB_LOUP_VERSION} --no-modify-path   (from code-craft-ai-company/loup-releases)" >&2
fi
# Modules import each other by their path under source/ (e.g. `from main.version import (...)`).
_LOUP_DUCKDB_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
export LOUPPATH="${_LOUP_DUCKDB_ROOT}/source${LOUPPATH:+:${LOUPPATH}}"
# Working space lives on /mnt/data, never on /tmp (a RAM-backed tmpfs on this machine).
export LOUP_DUCKDB_SCRATCH="${LOUP_DUCKDB_SCRATCH:-/mnt/data/myron/scratch/loup-duckdb}"
mkdir -p "$LOUP_DUCKDB_SCRATCH/tmp"
export TMPDIR="$LOUP_DUCKDB_SCRATCH/tmp"
# Native builds take one of the machine's two build slots, shared with loup-postgresql (a build peaks
# ~10 GB and the machine has 4 cores): tools/bin/loup waits for a free slot.
export LOUP_BUILD_LOCKS="${LOUP_BUILD_LOCKS:-/mnt/data/myron/scratch/loup-postgresql}"
mkdir -p "$LOUP_BUILD_LOCKS"
export PATH="${_LOUP_DUCKDB_ROOT}/tools/bin:$PATH"
