#!/usr/bin/env bash
# fetch-upstream.sh: clone the pinned DuckDB release into third_party/ and verify it.
#
# Usage: tools/fetch-upstream.sh
# Result: third_party/duckdb-1.5.6/ (gitignored), at tag v1.5.6, commit 069cc9f9b5be...
# Idempotent: an existing clone is verified, not fetched again. Fails if the clone is at another commit
# or has local changes (upstream sources and tests are never edited: specs/compatibility-target.md).
set -euo pipefail

VERSION="1.5.6"
TAG="v${VERSION}"
COMMIT="069cc9f9b5be802405797faecc284961b07c70ef"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${ROOT}/third_party/duckdb-${VERSION}"

if [[ ! -d "${DEST}/.git" ]]; then
    rm -rf "${DEST}.cloning"
    git -c advice.detachedHead=false clone -q --depth 1 --branch "${TAG}" https://github.com/duckdb/duckdb.git "${DEST}.cloning"
    mv "${DEST}.cloning" "${DEST}"
fi
head="$(git -C "${DEST}" rev-parse HEAD)"
[[ "${head}" == "${COMMIT}" ]] || { echo "fetch-upstream: ${DEST} is at ${head}, expected ${COMMIT}" >&2; exit 1; }
[[ -z "$(git -C "${DEST}" status --porcelain)" ]] || { echo "fetch-upstream: ${DEST} has local changes" >&2; exit 1; }
echo "fetch-upstream: ${DEST} at ${TAG} (${COMMIT}) verified"
