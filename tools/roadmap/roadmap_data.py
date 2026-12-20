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
  "Depends on ask A<n>"        in a description: the item uses the Loup runtime piece of ask A<n>. Loup built
                               nothing on A1-A4 alone (M-16-23 left it to us); loup-duckdb does not contribute
                               (D11), so follow-up asks ask Loup to build them: A1 tables -> A6, A2 JSON -> A7,
                               A3 codecs -> A8, A4 crypto gaps -> A9 (A5 libm; A10 packages before a release).
                               E36 tracks them, supplies test data and accepts the results
  "If ask A<n> is declined: ..."  the fallback, at p3: the piece is written here under source/lib/ (A5, A6-A9)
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
# (The 'If ask A1-A4 is declined' fallbacks were retired on 2026-12-20 and restored the same day, renamed to the
# follow-up asks A6-A9, when the user chose asking Loup over contributing; --restore reopens them on the board.)
_ASKS = ("Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). "
         "E36 now tracks the ask, supplies test data and accepts the result; ")
RETIRED = {
    "E36.6": _ASKS + "nested columns are part of ask A6 (accepted in E36.9; fallback E03.5).",
    "E36.7": _ASKS + "dictionary, run-end, decimal and temporal columns are part of ask A6 (E36.9; fallback E03.5).",
    "E36.8": _ASKS + "tables, schemas and builders are part of ask A6 (E36.9; fallback E03.5, E27.5).",
    "E36.12": _ASKS + "streaming AEAD is part of ask A9 (accepted in E36.11; fallback E33.7).",
    "E36.16": _ASKS + "streaming and JSON Pointer are part of ask A7 (E36.15; fallback E22.25).",
    "E36.20": _ASKS + "XXH64 is part of ask A8 (E36.19; fallback E29.2).",
    "E36.21": _ASKS + "zstd frame decoding is part of ask A8 (E36.19; fallback E29.12).",
    "E36.22": _ASKS + "zstd block decoding is part of ask A8 (E36.19; fallback E29.12).",
    "E36.23": _ASKS + "zstd Huffman decoding is part of ask A8 (E36.19; fallback E29.12).",
    "E36.25": _ASKS + "zstd block compression is part of ask A8 (E36.24; fallback E29.13).",
    "E36.26": _ASKS + "zstd Huffman compression is part of ask A8 (E36.24; fallback E29.13).",
    "E36.27": _ASKS + "zstd FSE and sequence coding is part of ask A8 (E36.24; fallback E29.13).",
    "E36.28": _ASKS + "zstd fast and double-fast are part of ask A8 (E36.24; fallback E29.13).",
    "E36.29": _ASKS + "zstd lazy strategies are part of ask A8 (E36.24; fallback E29.13).",
    "E36.30": _ASKS + "zstd optimal parsing is part of ask A8 (E36.24; fallback E29.13).",
    "E36.32": _ASKS + "Snappy is part of ask A8 (E36.31; fallback E29.14).",
    "E36.33": _ASKS + "Brotli's data tables are part of ask A8 (E36.31; fallback E29.15).",
    "E36.34": _ASKS + "the Brotli decoder is part of ask A8 (E36.31; fallback E29.15).",
    "E36.35": _ASKS + "the Brotli encoder is part of ask A8 (E36.31; fallback E29.15).",
    "E36.36": _ASKS + "the Brotli encoder is part of ask A8 (E36.31; fallback E29.15).",
    "E36.37": _ASKS + "the Brotli encoder is part of ask A8 (E36.31; fallback E29.15).",
    "E36.38": _ASKS + "codec conformance is E36.19, E36.24 and E36.31 (fallback E29.11-E29.15).",
}

# The retired-then-restored fallbacks: build_roadmap.py --restore reopens them on the board.
RESTORED = ["E02.30", "E03.5", "E04.29", "E13.47", "E14.17", "E18.17", "E21.34", "E22.23", "E22.24", "E22.25",
            "E23.47", "E23.48", "E23.49", "E27.5", "E29.11", "E29.12", "E29.13", "E29.14", "E29.15", "E33.7"]
