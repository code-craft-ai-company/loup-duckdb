#!/usr/bin/env python3
"""
Coverage of the upstream DuckDB v1.5.6 tree by the roadmap's work items.

    python3 tools/roadmap/coverage.py                 # summary per area, uncovered files listed
    python3 tools/roadmap/coverage.py --epic E07      # only the areas owned by E07 (see OWNERS)
    python3 tools/roadmap/coverage.py --check         # exit 1 if anything in scope is uncovered
    python3 tools/roadmap/coverage.py --sizes 1500 --epic E07   # items over 1500 upstream lines

Every item's description names what it ports in an `Upstream:` field and what measures it in a `Tests:`
field. Each field is a comma- or space-separated list of paths relative to third_party/duckdb-1.5.6:
a file (`src/planner/binder/statement/bind_insert.cpp`), a directory ending in `/`
(`src/optimizer/join_order/`) or a glob (`src/function/scalar/string/*.cpp`; `*` stays inside one directory,
`**` crosses directories). The field ends at the next
full stop followed by white space (or a `;`): keep the field a pure list of paths and end it with `. `.

In scope (each must be covered by some item):
  - every .cpp under src/, and every header under src/include/duckdb/ that has no .cpp of the same stem
    (header-only code: templates, executors, operator structs);
  - the in-tree extensions' own sources (.cpp, header-only .hpp) and the PEG grammar (.gram) files;
  - tools/shell/ and test/sqlite/ sources;
  - every directory under third_party/ (as a whole: an item ports it, takes it from the Loup runtime, or
    drops it, and says so);
  - every directory under test/sql/ (in some item's `Tests:` field).
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
UP = ROOT / "third_party" / "duckdb-1.5.6"
sys.path.insert(0, str(HERE))
import roadmap_data as data  # noqa: E402

EXTENSIONS = ["core_functions", "json", "parquet", "icu", "tpch", "tpcds", "autocomplete"]
# The ICU library itself (extension/icu/third_party) is replaced as a whole (E31); only the extension's code is listed.
EXT_EXCLUDE = ["extension/icu/third_party/"]

# Which epic is expected to cover which area (longest prefix wins). Used to group the report.
OWNERS = [
    ("test/sqlite/", "E00"), ("src/common/local_file_system", "E01"), ("src/common/file_system", "E01"),
    ("src/common/virtual_file_system", "E01"), ("src/common/allocator", "E01"), ("src/common/cgroups", "E01"),
    ("src/common/thread_util", "E01"), ("src/common/windows_util", "E01"), ("src/include/duckdb/common/allocator", "E01"),
    ("src/common/", "E02"), ("src/include/duckdb/common/", "E02"), ("src/include/duckdb/original/", "E02"),
    ("src/common/types/", "E03"), ("src/include/duckdb/common/types/", "E03"),
    ("src/common/vector_operations/", "E04"), ("src/include/duckdb/common/vector_operations/", "E04"),
    ("src/common/operator/", "E04"), ("src/include/duckdb/common/operator/", "E04"),
    ("src/common/row_operations/", "E04"), ("src/include/duckdb/common/row_operations/", "E04"),
    ("src/common/types/row/", "E04"), ("src/include/duckdb/common/types/row/", "E04"),
    ("src/common/types/column/", "E04"), ("src/include/duckdb/common/types/column/", "E04"),
    ("src/common/sort/", "E12"), ("src/include/duckdb/common/sort/", "E12"),
    ("src/common/radix_partitioning", "E04"),
    ("src/common/arrow/", "E27"), ("src/include/duckdb/common/arrow/", "E27"),
    ("src/common/adbc/", "E27"), ("src/include/duckdb/common/adbc/", "E27"),
    ("src/common/multi_file/", "E21"), ("src/include/duckdb/common/multi_file/", "E21"),
    ("src/common/crypto/", "E33"), ("src/common/encryption", "E33"),
    ("src/parser/", "E05"), ("src/include/duckdb/parser/", "E05"), ("extension/autocomplete/", "E05"),
    ("src/catalog/", "E06"), ("src/include/duckdb/catalog/", "E06"),
    ("src/planner/", "E07"), ("src/include/duckdb/planner/", "E07"),
    ("src/optimizer/", "E08"), ("src/include/duckdb/optimizer/", "E08"),
    ("src/execution/", "E09"), ("src/include/duckdb/execution/", "E09"), ("src/parallel/", "E09"),
    ("src/include/duckdb/parallel/", "E09"),
    ("src/execution/operator/aggregate/", "E10"), ("src/include/duckdb/execution/operator/aggregate/", "E10"),
    ("src/execution/radix_partitioned_hashtable", "E10"), ("src/execution/aggregate_hashtable", "E10"),
    ("src/execution/operator/join/", "E11"), ("src/include/duckdb/execution/operator/join/", "E11"),
    ("src/execution/join_hashtable", "E11"), ("src/execution/nested_loop_join/", "E11"),
    ("src/execution/operator/order/", "E12"), ("src/include/duckdb/execution/operator/order/", "E12"),
    ("src/function/window/", "E12"), ("src/include/duckdb/function/window/", "E12"),
    ("src/storage/", "E13"), ("src/include/duckdb/storage/", "E13"),
    ("src/storage/compression/", "E14"), ("src/include/duckdb/storage/compression/", "E14"),
    ("src/storage/statistics/", "E14"), ("src/include/duckdb/storage/statistics/", "E14"),
    ("src/transaction/", "E15"), ("src/include/duckdb/transaction/", "E15"),
    ("src/execution/operator/persistent/", "E16"), ("src/include/duckdb/execution/operator/persistent/", "E16"),
    ("src/execution/operator/schema/", "E16"), ("src/include/duckdb/execution/operator/schema/", "E16"),
    ("src/execution/index/", "E17"), ("src/include/duckdb/execution/index/", "E17"),
    ("src/function/", "E18"), ("src/include/duckdb/function/", "E18"), ("extension/core_functions/scalar/", "E18"),
    ("src/function/aggregate/", "E19"), ("src/include/duckdb/function/aggregate", "E19"),
    ("extension/core_functions/aggregate/", "E19"),
    ("src/function/table/", "E20"), ("src/include/duckdb/function/table/", "E20"), ("src/function/pragma/", "E20"),
    ("src/execution/operator/csv_scanner/", "E21"), ("src/include/duckdb/execution/operator/csv_scanner/", "E21"),
    ("extension/json/", "E22"), ("extension/parquet/", "E23"),
    ("src/main/", "E24"), ("src/include/duckdb/main/", "E24"), ("src/logging/", "E24"),
    ("src/include/duckdb/logging/", "E24"), ("src/verification/", "E35"), ("src/include/duckdb/verification/", "E35"),
    ("tools/shell/", "E25"), ("extension/tpch/", "E26"), ("extension/tpcds/", "E26"),
    ("src/main/capi/", "E27"), ("src/include/duckdb/main/capi/", "E27"), ("src/function/table/arrow", "E27"),
    ("extension/icu/", "E31"), ("extension/core_functions/", "E18"),
    ("third_party/re2/", "E28"), ("third_party/zstd/", "E36"), ("third_party/lz4/", "E36"),
    ("third_party/snappy/", "E36"), ("third_party/brotli/", "E36"), ("third_party/miniz/", "E36"),
    ("third_party/utf8proc/", "E30"), ("third_party/fast_float/", "E32"), ("third_party/fmt/", "E32"),
    ("third_party/mbedtls/", "E33"), ("third_party/libpg_query/", "E05"), ("third_party/yyjson/", "E22"),
    ("third_party/thrift/", "E23"), ("third_party/parquet/", "E23"), ("third_party/fsst/", "E14"),
    ("third_party/fastpforlib/", "E14"), ("third_party/hyperloglog/", "E19"), ("third_party/tdigest/", "E19"),
    ("third_party/skiplist/", "E12"), ("third_party/pdqsort/", "E04"), ("third_party/ska_sort/", "E04"),
    ("third_party/vergesort/", "E04"), ("third_party/pcg/", "E02"), ("third_party/jaro_winkler/", "E18"),
    ("third_party/concurrentqueue/", "E09"), ("third_party/jemalloc/", "E01"), ("third_party/httplib/", "E24"),
    ("third_party/catch/", "E00"), ("third_party/imdb/", "E35"), ("third_party/snowball/", "E18"),
    ("third_party/", "E28"),
    ("test/sql/", "E35"),
]


def owner(path):
    best = ("", "?")
    for prefix, epic in OWNERS:
        if path.startswith(prefix) and len(prefix) > len(best[0]):
            best = (prefix, epic)
    return best[1]


def in_scope():
    """The upstream paths that must be covered, as (kind, path)."""
    out = []
    cpp_stems = {p.stem for p in UP.glob("src/**/*.cpp")}
    for p in sorted(UP.glob("src/**/*.cpp")):
        out.append(("file", p.relative_to(UP).as_posix()))
    for p in sorted(UP.glob("src/include/duckdb/**/*.hpp")):
        if p.stem not in cpp_stems:
            out.append(("file", p.relative_to(UP).as_posix()))
    for ext in EXTENSIONS:
        base = UP / "extension" / ext
        stems = {p.stem for p in base.rglob("*.cpp")}
        for p in sorted(base.rglob("*")):
            rel = p.relative_to(UP).as_posix()
            if not p.is_file() or any(rel.startswith(x) for x in EXT_EXCLUDE):
                continue
            if p.suffix in (".cpp", ".c", ".gram") or (p.suffix in (".hpp", ".h") and p.stem not in stems):
                out.append(("file", rel))
    for sub in ("tools/shell", "test/sqlite"):
        for p in sorted((UP / sub).rglob("*")):
            if p.is_file() and p.suffix in (".cpp", ".c", ".hpp", ".h"):
                out.append(("file", p.relative_to(UP).as_posix()))
    for p in sorted((UP / "third_party").iterdir()):
        if p.is_dir():
            out.append(("lib", p.relative_to(UP).as_posix() + "/"))
    for p in sorted((UP / "test" / "sql").iterdir()):
        if p.is_dir():
            out.append(("tests", p.relative_to(UP).as_posix() + "/"))
    return out


FIELD = re.compile(r"(Upstream|Tests):\s*(.*?)(?=\.\s|\.$|;|$)", re.S)
TOKEN = re.compile(r"[A-Za-z0-9_./*\-\[\]{}]+")


def patterns_of(desc):
    """(field, pattern) pairs named in one description."""
    found = []
    for field, body in FIELD.findall(desc):
        for tok in TOKEN.findall(body):
            tok = tok.rstrip(".")
            if "/" not in tok:
                continue
            found.append((field, tok))
    return found


_GLOBS = {}


def glob_re(pattern):
    """A path glob as a regex: `*` and `?` stay inside one directory, `**` crosses directories."""
    if pattern not in _GLOBS:
        out, i = [], 0
        while i < len(pattern):
            if pattern.startswith("**/", i):
                out.append("(?:.*/)?"); i += 3
            elif pattern.startswith("**", i):
                out.append(".*"); i += 2
            elif pattern[i] == "*":
                out.append("[^/]*"); i += 1
            elif pattern[i] == "?":
                out.append("[^/]"); i += 1
            elif pattern[i] == "[":
                j = pattern.find("]", i)
                out.append(pattern[i:j + 1] if j > i else re.escape("[")); i = (j + 1) if j > i else i + 1
            else:
                out.append(re.escape(pattern[i])); i += 1
        _GLOBS[pattern] = re.compile("".join(out) + "(?:/.*)?$")
    return _GLOBS[pattern]


def covers(pattern, path):
    if any(c in pattern for c in "*?["):
        if path.endswith("/"):  # a library or test directory: covered by a glob inside it
            return pattern.startswith(path) or bool(glob_re(pattern).match(path.rstrip("/")))
        return bool(glob_re(pattern).match(path))
    if pattern.endswith("/"):
        return path.startswith(pattern)
    if path.endswith("/"):  # a library or test directory is covered by any path inside it, or by itself
        return pattern == path.rstrip("/") or pattern.startswith(path)
    return path == pattern or path.startswith(pattern + "/")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--epic", help="only areas owned by this epic, e.g. E07")
    ap.add_argument("--check", action="store_true", help="exit 1 if anything in scope is uncovered")
    ap.add_argument("--quiet", action="store_true", help="summary only, no list of uncovered paths")
    ap.add_argument("--sizes", type=int, metavar="LINES", help="list items covering more than LINES upstream lines "
                    "(of the given --epic, or all), then exit")
    a = ap.parse_args()
    if a.sizes is not None:
        return print_sizes(a.sizes, a.epic)

    up_pats, test_pats = [], []
    bad = []
    for epic in data.EPICS:
        for seg in epic["segments"]:
            for key, title, tag, prio, desc in seg["items"]:
                for field, pat in patterns_of(desc):
                    (up_pats if field == "Upstream" else test_pats).append(pat)
                    probe = pat.split("*")[0].rstrip("/")
                    if probe and not (UP / probe).exists() and not list(UP.glob(pat)):
                        bad.append((key, pat))

    total = defaultdict(int)
    missing = defaultdict(list)
    for kind, path in in_scope():
        ep = owner(path)
        if a.epic and ep != a.epic:
            continue
        pats = test_pats if kind == "tests" else up_pats + (test_pats if kind == "lib" else [])
        total[ep] += 1
        if not any(covers(p, path) for p in pats):
            missing[ep].append(path)

    n_all = sum(total.values())
    n_miss = sum(len(v) for v in missing.values())
    print("coverage: {} of {} upstream paths covered ({} uncovered)".format(n_all - n_miss, n_all, n_miss))
    for ep in sorted(total):
        print("  {:<4} {:>5} of {:>5} covered".format(ep, total[ep] - len(missing[ep]), total[ep]))
    if not a.quiet:
        for ep in sorted(k for k, v in missing.items() if v):
            print("\n{} uncovered:".format(ep))
            for path in missing[ep]:
                print("  " + path)
    if bad:
        print("\npaths named in items that do not exist upstream:")
        for key, pat in bad:
            if not a.epic or key.split(".")[0] == a.epic:
                print("  {}: {}".format(key, pat))
    if a.check and (n_miss or bad):
        sys.exit(1)


def item_sizes():
    """Upstream lines per item: each in-scope file's lines go to the item whose pattern names it most
    specifically (a file path beats a glob beats a directory; a longer pattern beats a shorter one; on a tie,
    all the items naming it at that specificity share its lines)."""
    def specificity(pat):
        return (0 if pat.endswith("/") else 1 if any(c in pat for c in "*?[") else 2, len(pat))
    named = []
    for epic in data.EPICS:
        for seg in epic["segments"]:
            for key, title, tag, prio, desc in seg["items"]:
                for field, pat in patterns_of(desc):
                    if field == "Upstream":
                        named.append((specificity(pat), -len(named), pat, key))
    # most specific pattern first; among equals, the item that comes first in roadmap order (the porting item,
    # not a later summary or test item citing the same file)
    named.sort(reverse=True)
    lines = defaultdict(int)
    files = defaultdict(int)
    for kind, path in in_scope():
        if kind != "file":
            continue
        hits = [(spec, order, key) for spec, order, pat, key in named if covers(pat, path)]
        if not hits:
            continue
        top = max(h[0] for h in hits)
        # a file split by content into several tasks (each naming it at the same specificity) shares its lines
        owners = list(dict.fromkeys(key for spec, order, key in sorted(hits, key=lambda h: -h[1]) if spec == top))
        try:
            n = sum(1 for _ in open(UP / path, errors="replace"))
        except OSError:
            n = 0
        for key in owners:
            lines[key] += n // len(owners)
            files[key] += 1
    return lines, files


def print_sizes(limit, epic=None):
    lines, files = item_sizes()
    rows = []
    for e in data.EPICS:
        if epic and e["key"] != epic:
            continue
        for seg in e["segments"]:
            for key, title, *_ in seg["items"]:
                rows.append((lines.get(key, 0), files.get(key, 0), key, title))
    over = [r for r in rows if r[0] > limit]
    print("{} items, {} upstream lines; {} over {} lines".format(len(rows), sum(r[0] for r in rows), len(over), limit))
    for n, f, key, title in sorted(over, reverse=True):
        print("  {:>6} lines {:>4} files  {}  {}".format(n, f, key, title))
    return len(over)


if __name__ == "__main__":
    main()
