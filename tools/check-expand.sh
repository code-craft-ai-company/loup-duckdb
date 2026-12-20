#!/usr/bin/env bash
# E00.18/E00.19: the Loup runner's expansion (tests/harness/sqllogictest/expand.loup) must run the same statements,
# in the same order, as upstream's runner. The reference prints them with `unittest --output-sql true FILE`
# (to stderr, one file per run); tests/harness/expand_dump.loup prints the Loup expansion the same way.
#   tools/check-expand.sh [LISTFILE]    default: every test file
# Files whose SQL holds keywords that E00.13 substitutes (__TEST_DIR__, {DATA_DIR}, ...) differ until E00.13 lands;
# concurrent loops print in a random order upstream, so each file's lines are compared sorted as well.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
REF="$LOUP_DUCKDB_SCRATCH/reference/release/test/unittest"
D="$LOUP_DUCKDB_SCRATCH/expand"
mkdir -p "$D/ref"
cd "$ROOT/third_party/duckdb-1.5.6"
LIST="${1:-}"
if [ -z "$LIST" ]; then
    LIST="$D/files.txt"
    find test -type f \( -name "*.test" -o -name "*.test_slow" -o -name "*.test_coverage" \) | LC_ALL=C sort >"$LIST"
fi
# reference: one unittest run per file, in parallel; stderr holds the SQL
export REF D
# (stdout names the reason a file was skipped: "Skipped tests for the following reasons:" then "<reason>: 1")
xargs -a "$LIST" -P "${JOBS:-2}" -I{} sh -c 'f="{}"; o="$D/ref/$(printf %s "$f" | tr / _)"; [ -f "$o" ] || { timeout 300 "$REF" --output-sql true "$f" >"$o.out" 2>"$o.tmp"; mv "$o.tmp" "$o"; }'
: >"$D/reference.txt"
: >"$D/missing.txt"
while read -r f; do
    o="$D/ref/$(printf %s "$f" | tr / _)"
    printf 'FILE %s\n' "$f" >>"$D/reference.txt"
    cat "$o" >>"$D/reference.txt"
    why="$(sed -n '/^Skipped tests for the following reasons:/{n;p}' "$o.out" | sed 's/: [0-9]*$//')"
    if [ -n "$why" ]; then
        printf 'SKIP %s\n' "$why" >>"$D/reference.txt"
        case "$why" in "require "*) printf '%s\t%s\n' "$f" "$why" >>"$D/missing.txt" ;; esac
    fi
done <"$LIST"
LOUP_DUCKDB_BUILD_DIRECTORY="$LOUP_DUCKDB_SCRATCH/reference/release" \
    loup run "$ROOT/tests/harness/expand_dump.loup" "$LIST" "$D/loup-full.txt" "$D/missing.txt"
grep -v '^FAIL ' "$D/loup-full.txt" >"$D/loup.txt" || true
python3 - "$D/reference.txt" "$D/loup.txt" <<'PY'
import sys
def split(path):
    files, cur = {}, None
    for line in open(path, encoding="utf-8", errors="replace").read().split("\n"):
        if line.startswith("FILE "):
            cur = line[5:]; files[cur] = []
        elif cur is not None:
            files[cur].append(line)
    return files
ref, got = split(sys.argv[1]), split(sys.argv[2])
same = unordered = keywords = other = 0
bad = []
for f in ref:
    a = [l for l in ref[f] if l]; b = [l for l in got.get(f, []) if l]
    if a == b: same += 1
    elif sorted(a) == sorted(b): unordered += 1
    elif any(k in "\n".join(b) for k in ("__TEST_DIR__", "{DATA_DIR}", "{TEMP_DIR}", "{TEST_DIR}", "{UUID}", "{TEST_NAME", "{BASE_TEST_NAME}", "__WORKING_DIRECTORY__", "__BUILD_DIRECTORY__")): keywords += 1
    else: other += 1; bad.append(f)
print(f"expansion: {same} files equal, {unordered} equal up to order (concurrent loops), "
      f"{keywords} differ in E00.13 keywords, {other} differ otherwise")
for f in bad[:15]: print("  differs:", f)
sys.exit(1 if other else 0)
PY
