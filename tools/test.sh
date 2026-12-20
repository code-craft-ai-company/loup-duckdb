#!/usr/bin/env bash
# Unit tests.  tools/test.sh                 all files under tests/unit, 4 at a time
#              tools/test.sh <file|dir>...   just those
# JOBS=<n> overrides the parallelism.
set -euo pipefail
cd "$(dirname "$0")/.."
. tools/env.sh
ulimit -c 0
exec loup test --strict --jobs "${JOBS:-4}" "${@:-tests/unit}"
