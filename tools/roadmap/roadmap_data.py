"""
The loup-duckdb roadmap: the source of truth for the Link-AI board of project `loup-duckdb`
and for `specs/roadmap.md`.

Shape: EPICS is a list of epics; each epic has dated segments; each segment has work items.
An item is (key, title, tag, priority, description). Keys are permanent: build_roadmap.py records
the Link-AI id of every key it creates, so a re-run creates only what is missing. Never renumber; a new item
takes the next free number in its epic, whichever segment it goes in.

Epics E00-E35 are the ones in specs/epic-breakdown.md, and E36 the Loup runtime packages built here (D11); decisions D1-D8 are in
specs/compatibility-target.md; runtime asks A1-A4 are in specs/loup-runtime.md.

Conventions (the org offers only the tags bug/feature/task/ask/epic; this roadmap uses feature and task):
  "Ask Loup: ..."              a tracking item for a request to the Loup project (status/loup-asks/)
  "Depends on ask A<n>"        in a description: the item uses the Loup runtime piece of ask A<n>. Under M-16-23
                               (D11) loup-duckdb builds A1-A4 itself in E36: A1 tables E36.s2, A2 JSON E36.s4,
                               A3 codecs E36.s5-s7, A4 crypto gaps E36.11-12; A5 libm E36.10 if Loup answers so
  "If ask A<n> is declined: ..."  the fallback, at p3: the piece is written here under source/lib/ (only A5's,
                               E18.65, remains; the A1-A4 ones are retired, see RETIRED)
Descriptions carry an `Upstream:` field (what the item ports) and a `Tests:` field (what measures it): lists of
paths relative to third_party/duckdb-1.5.6, ended by ". "; tools/roadmap/coverage.py checks that together they
cover the whole upstream tree in scope. "Done when" names the measure. For SQL behaviour that is upstream sqllogictest files passing
unchanged (run in place from third_party/duckdb-1.5.6/test); for storage and formats it is byte
compatibility with the reference DuckDB v1.5.6 build (E00.7).
"""

import importlib

F, T = "feature", "task"

# Link-AI limits a done-when item to 200 characters.
GOAL = {
    "title": "loup-duckdb: a complete DuckDB v1.5.6 port in Loup, running on Helios",
    "due": "2028-12-31",
    "why": "A memory-safe, libc-free DuckDB v1.5.6 written in Loup gives Helios and Loup programs a full analytical SQL engine "
           "that reads and writes real .duckdb files, judged by DuckDB's own unchanged test suite.",
    "done": [
        "DuckDB v1.5.6's sqllogictest suite, run unchanged by the Loup runner, passes every file the reference build passes; "
        "skips only where upstream skips (httpfs, sqlite_scanner)",
        ".duckdb files (storage v64-v68, with WAL) interchange with DuckDB v1.5.6 both ways; a deterministic workload writes "
        "byte-identical files",
        "The in-tree extensions core_functions, JSON, Parquet, ICU, TPC-H, TPC-DS and autocomplete are statically linked and pass "
        "their suites; CSV, JSON and Parquet files round-trip with the reference",
        "The `duckdb` CLI passes upstream tools/shell/tests (pytest, --shell-binary pointed at the Loup binary)",
        "No C code and no C FFI: every third_party library is replaced by Loup code or the Loup runtime (asks A1-A4), and the "
        "sqllogictest suite passes on Helios at the same rate as on the host",
        "Performance (proposed factor): TPC-H SF10 and TPC-DS SF1 total query time within 2x of reference DuckDB v1.5.6 on the "
        "same machine and thread count",
    ],
}

# One module per epic: tools/roadmap/epics/eNN.py, each defining EPIC. Listed in roadmap order.
EPICS = [importlib.import_module("epics.e{:02d}".format(n)).EPIC for n in range(37)]

# Items taken off the roadmap after they were on the board: key -> why, naming what replaces it. Their numbers stay
# used (keys are permanent); build_roadmap.py --retire resolves them on the board as wont_fix with this note.
_M1623 = "Retired 2026-12-20: Loup answered the ask with M-16-23 (yes, loup-duckdb builds it in the loup repository, D11). "
RETIRED = {
    "E02.30": _M1623 + "DEFLATE and gzip are E36.18 and E36.19 in the codec package.",
    "E03.5": _M1623 + "The table package is E36.s2; E03's adapter (E03.1, E03.4) covers the time until it ships.",
    "E04.29": _M1623 + "Kernels run over the table package's columns (E04.2, E04.28).",
    "E13.47": _M1623 + "AES-GCM comes from loup.crypto (E36.11, E36.12) through E33.6.",
    "E14.17": _M1623 + "zstd is E36.21 to E36.30 in the codec package.",
    "E18.17": _M1623 + "VARIANT/JSON casts use the system.json document API (E36.s4) through E22.2.",
    "E21.34": _M1623 + "CSV compression uses the codec package (E36.s5 to E36.s7) through E29.16.",
    "E22.23": _M1623 + "The reader is E36.14 in system.json.",
    "E22.24": _M1623 + "Mutable documents and the writer are E36.15 in system.json.",
    "E22.25": _M1623 + "Streaming NDJSON and split arrays are E36.16 in system.json.",
    "E23.47": _M1623 + "Snappy, LZ4 and Brotli are E36.31 to E36.37 in the codec package.",
    "E23.48": _M1623 + "GeoParquet metadata uses the system.json document API (E36.s4).",
    "E23.49": _M1623 + "Parquet encryption uses loup.crypto (E36.11, E36.12) through E33.6.",
    "E27.5": _M1623 + "Runtime tables are the shared table package (E36.s2); no copy-based fallback.",
    "E29.11": _M1623 + "Moved to E36.18 and E36.19 (DEFLATE in the codec package).",
    "E29.12": _M1623 + "Moved to E36.21 to E36.23 (zstd decoding in the codec package).",
    "E29.13": _M1623 + "Moved to E36.24 to E36.30 (zstd compression in the codec package).",
    "E29.14": _M1623 + "Moved to E36.31 and E36.32 (LZ4 and Snappy in the codec package).",
    "E29.15": _M1623 + "Moved to E36.33 to E36.37 (Brotli in the codec package).",
    "E33.7": _M1623 + "Constant-time and streaming AES-GCM are E36.11 and E36.12 in loup.crypto.",
}
