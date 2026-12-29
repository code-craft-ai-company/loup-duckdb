# Source this file: `. tools/env.sh`
# Puts the project's pinned Loup toolchain (Loup Lite 1.36.1, installed in ~/.loup) first on PATH.
_LOUP_DUCKDB_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
LOUP_HOME="${LOUP_HOME:-$HOME/.loup}"
export PATH="$LOUP_HOME/bin:$PATH"
# The pin (E00.1): every field of tools/toolchain-pin.txt must equal the installed build's BUILDINFO.txt. A build of
# Loup's main at the commit of tools/toolchain-main.txt (1.36.2 before its release) will do too.
_loup_duckdb_pin="${_LOUP_DUCKDB_ROOT}/tools/toolchain-pin.txt"
if grep -qx "$(sed -n '/^commit: /p' "${_LOUP_DUCKDB_ROOT}/tools/toolchain-main.txt")" "$LOUP_HOME/BUILDINFO.txt" 2>/dev/null; then
    _loup_duckdb_pin="${_LOUP_DUCKDB_ROOT}/tools/toolchain-main.txt"
    _loup_duckdb_main=1
fi
_loup_duckdb_pin_ok=1
while IFS=': ' read -r _k _v; do
    case "$_k" in ''|'#'*) continue ;; esac
    if ! grep -qx "${_k}: ${_v}" "$LOUP_HOME/BUILDINFO.txt" 2>/dev/null; then
        echo "tools/env.sh: the Loup in $LOUP_HOME does not match tools/toolchain-pin.txt (${_k}: ${_v})." >&2
        _loup_duckdb_pin_ok=0
    fi
done < "$_loup_duckdb_pin"
if [ "$_loup_duckdb_pin_ok" != 1 ]; then
    echo "  install with: sh loup-install.sh --version $(sed -n 's/^version: //p' "${_LOUP_DUCKDB_ROOT}/tools/toolchain-pin.txt") --no-modify-path   (from code-craft-ai-company/loup-releases)" >&2
    unset _k _v _loup_duckdb_pin_ok _loup_duckdb_pin
    return 1 2>/dev/null || exit 1
fi
unset _k _v _loup_duckdb_pin_ok _loup_duckdb_pin
if [ ! -f "$LOUP_HOME/share/loup/packages/loup/compress/zstd.loup" ]; then
    echo "tools/env.sh: $LOUP_HOME lacks the package loup.compress; see tools/toolchain-main.txt." >&2
fi
if [ ! -f "$LOUP_HOME/share/loup/packages/loup/crypto/aead/aesgcm.loup" ]; then
    echo "tools/env.sh: $LOUP_HOME lacks the ciphers of loup.crypto; see tools/toolchain-main.txt." >&2
fi
# Modules import each other by their path under source/ (e.g. `from main.version import (...)`).
# The sqllogictest runner (tests/harness) imports by its path there too (`from sqllogictest.backend import (...)`).
# `from os.memory import (...)` finds the platform layer of the lane (docs/design/platform.md): the interpreter's
# here, the host's for `loup build` (tools/bin/loup).
export LOUP_DUCKDB_ROOT="$_LOUP_DUCKDB_ROOT"
export LOUPPATH="${_LOUP_DUCKDB_ROOT}/source/platform/scripted:${_LOUP_DUCKDB_ROOT}/source:${_LOUP_DUCKDB_ROOT}/tests/harness:${_LOUP_DUCKDB_ROOT}/tools${LOUPPATH:+:${LOUPPATH}}"
# The interpreter of 1.36.1 (loup run, loup test) can break on `out = out + x` in a method called through its base
# class: "IndexError: list index -5010079 out of range" (docs/conventions.md). Without its append rewrite it does not.
# Loup's main has that fixed, and is much faster with the rewrite.
if [ "${_loup_duckdb_main:-}" = 1 ]; then
    unset LOUP_INTERP_NO_APPEND_REWRITE _loup_duckdb_main
else
    export LOUP_INTERP_NO_APPEND_REWRITE=1
fi
# Working space lives on /mnt/data, never on /tmp (a RAM-backed tmpfs on this machine).
export LOUP_DUCKDB_SCRATCH="${LOUP_DUCKDB_SCRATCH:-/mnt/data/myron/scratch/loup-duckdb}"
mkdir -p "$LOUP_DUCKDB_SCRATCH/tmp"
export TMPDIR="$LOUP_DUCKDB_SCRATCH/tmp"
# Native builds take one of the machine's two build slots, shared with loup-postgresql (a build peaks
# ~10 GB and the machine has 4 cores): tools/bin/loup waits for a free slot.
export LOUP_BUILD_LOCKS="${LOUP_BUILD_LOCKS:-/mnt/data/myron/scratch/loup-postgresql}"
mkdir -p "$LOUP_BUILD_LOCKS"
export PATH="${_LOUP_DUCKDB_ROOT}/tools/bin:$PATH"
