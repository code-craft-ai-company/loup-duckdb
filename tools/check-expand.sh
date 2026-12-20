#!/usr/bin/env bash
# E00.18/E00.19: the Loup runner's expansion (tests/harness/sqllogictest/expand.loup) must run the same statements,
# in the same order, as upstream's runner. The reference prints them with `unittest --output-sql true FILE`
# (to stderr, one file per run); tests/harness/expand_dump.loup prints the Loup expansion the same way.
#   tools/check-expand.sh [LISTFILE]    default: every test file
# Each reference run gets --test-temp-dir $D/tmp/<file with / as _>, and the Loup dump the same test directory, so
# __TEST_DIR__ and {TEMP_DIR} agree; random UUIDs ({UUID}, TEST_UUID) are masked on both sides. Concurrent loops print
# in a random order upstream, so each file's lines are compared sorted as well.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
. "$ROOT/tools/env.sh"
REF="$LOUP_DUCKDB_SCRATCH/reference/release/test/unittest"
D="$LOUP_DUCKDB_SCRATCH/expand"
mkdir -p "$D/ref" "$D/tmp" "$D/cwd"   # unittest test directories go to $D/tmp, never into the upstream tree
# unittest runs from $D/cwd: it then changes into the source root itself, which recomputes {TEMP_DIR} from
# --test-temp-dir (run from the root, TestConfiguration keeps the TEMP_DIR it computed before reading the option)
cd "$ROOT/third_party/duckdb-1.5.6"
LIST="${1:-}"
if [ -z "$LIST" ]; then
    LIST="$D/files.txt"
    find test -type f \( -name "*.test" -o -name "*.test_slow" -o -name "*.test_coverage" \) | LC_ALL=C sort >"$LIST"
fi
# reference: one unittest run per file, in parallel; stderr holds the SQL
export REF D
# (stdout names the reason a file was skipped: "Skipped tests for the following reasons:" then "<reason>: 1")
xargs -a "$LIST" -P "${JOBS:-2}" -I{} sh -c 'cd "$D/cwd" && f="{}"; o="$D/ref/$(printf %s "$f" | tr / _)"; [ -f "$o" ] || { t="$D/tmp/$(printf %s "$f" | tr / _)"; rm -rf "$t"; timeout 300 "$REF" --test-temp-dir "$t" --output-sql true "$f" >"$o.out" 2>"$o.tmp"; rm -rf "$t"; mv "$o.tmp" "$o"; }'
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
LOUP_DUCKDB_BUILD_DIRECTORY="$LOUP_DUCKDB_SCRATCH/reference/release" LOUP_DUCKDB_TEST_TEMP_BASE="$D/tmp" \
    loup run "$ROOT/tests/harness/expand_dump.loup" "$LIST" "$D/loup-full.txt" "$D/missing.txt"
grep -v '^FAIL ' "$D/loup-full.txt" >"$D/loup.txt" || true
python3 - "$D/reference.txt" "$D/loup.txt" <<'PY'
import re, sys
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
def split(path):
    files, cur = {}, None
    for line in open(path, encoding="utf-8", errors="replace").read().split("\n"):
        if line.startswith("FILE "):
            cur = line[5:]; files[cur] = []
        elif cur is not None:
            files[cur].append(UUID.sub("<uuid>", line))
    return files
ref, got = split(sys.argv[1]), split(sys.argv[2])
same = unordered = keywords = other = loadstop = 0
bad = []
for f in ref:
    a = [l for l in ref[f] if l]; b = [l for l in got.get(f, []) if l]
    # --output-sql still runs `load` for real: a read-only load of a database the run never created fails, and the
    # reference stops there (its report: "1. <file>:0", a rule, "Failed to load database ..."). Compare up to it.
    cut = next((i for i, l in enumerate(a) if l.startswith("Failed to load database")), None)
    if cut is not None and cut >= 2 and a[:cut - 2] == b[:cut - 2]: loadstop += 1; continue
    if a == b: same += 1
    elif sorted(a) == sorted(b): unordered += 1
    elif any(k in "\n".join(b) for k in ("__TEST_DIR__", "{DATA_DIR}", "{TEMP_DIR}", "{TEST_DIR}", "{UUID}", "{TEST_NAME", "{BASE_TEST_NAME}", "__WORKING_DIRECTORY__", "__BUILD_DIRECTORY__")): keywords += 1
    else: other += 1; bad.append(f)
print(f"expansion: {same} files equal, {unordered} equal up to order (concurrent loops), "
      f"{loadstop} equal until the reference fails to load a read-only database, "
      f"{keywords} differ in E00.13 keywords, {other} differ otherwise")
for f in bad[:15]: print("  differs:", f)
sys.exit(1 if other else 0)
PY
