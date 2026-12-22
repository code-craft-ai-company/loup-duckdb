# Compatibility target and decisions

loup-duckdb is a complete port of **DuckDB v1.5.6** (tag `v1.5.6`, commit
`069cc9f9b5be`) to Loup. The upstream source used as the reference is
`third_party/duckdb-1.5.6`, fetched by `tools/fetch-upstream.sh`.

## What "compatible" means

- **SQL behaviour.** Results, errors, EXPLAIN output, settings and system views match DuckDB
  v1.5.6. The measure is DuckDB's own sqllogictest suite (`test/**/*.test`, `*.test_slow`), run
  unchanged by a Loup runner. Upstream tests are never edited; the engine is fixed instead.
- **Database files.** loup-duckdb reads and writes real `.duckdb` files: the same storage
  versions, header and block layout, metadata, row-group and column-segment format, compression
  formats, and WAL. A file written by DuckDB v1.5.6 opens in loup-duckdb, and the reverse. Checks
  are done against the reference build (`tools/build-reference.sh`, once E00 has it).
- **Data formats.** CSV, JSON and Parquet output that DuckDB v1.5.6 reads back the same way, and
  input it accepts the same way.
- **CLI.** The `duckdb` shell's dot commands, output modes and command-line options.

## Decisions

| # | Decision | Made | Consequence |
| --- | --- | --- | --- |
| D1 | Complete port of the in-tree product: engine, CLI, and the in-tree extensions (core_functions, JSON, Parquet, ICU, TPC-H, TPC-DS, autocomplete) | user, 2026-12-19 | out-of-tree extensions (httpfs, fts, spatial, …) are not in scope |
| D2 | **End target is Helios**, which at first has no libc and no C compiler. No FFI to C libraries on any target | user, 2026-12-19 | every `third_party/` library is replaced by Loup code, by the Loup runtime, or dropped. All OS access goes through `source/platform` |
| D3 | **PEG parser.** The SQL grammar is DuckDB's PEG grammar (`extension/autocomplete/grammar`), not the libpg_query Bison grammar | user, 2026-12-19 | parse results, errors and keywords must still match v1.5.6 behaviour, so the PEG grammar's gaps against libpg_query are E05 work. Dropped with it (E05.53): `third_party/libpg_query` (grammar, scanner, node types) and `src/parser/transform/helpers/nodetype_to_string.cpp`, which only names its nodes. Module headers under `source/parser` still cite those files where they are the reference for behaviour |
| D4 | **Real `.duckdb` files, byte-identical** to DuckDB v1.5.6's: the same workload gives the same bytes in .duckdb, WAL, CSV, JSON and Parquet output, not only files each side can open (byte-identical confirmed by the user 2026-12-19) | user, 2026-12-19 | E13 storage and E14 compression are exact-format work; random fields (db identifier, table sample, nonces) are pinned by a seed in a deterministic reference build (E00.47), never masked; bytes upstream never writes (the gap of an uncompacted FSST segment, block-header padding) hold old heap memory in upstream, so the reference runs with zeroed buffers (unittest --zero-initialize; found 2026-12-20) and loup-duckdb writes zeros there; zstd/DEFLATE output must equal libzstd 1.5.6 and miniz 10.0.3 (ask A3); EXPLAIN reproduces libstdc++ iteration and sort order where plans depend on it (E08.2) |
| D5 | **Broadly useful pieces belong to the Loup runtime.** JSON and the common compression codecs (gzip/deflate, zstd, lz4, snappy, brotli) are requested from Loup, not written here | user, 2026-12-19 | `specs/loup-runtime.md`; asks in `status/loup-asks/` |
| D6 | **Tables come from the Loup runtime.** A pandas-style columnar table type is requested for the Loup runtime. loup-duckdb uses it for its vectors and chunks where the layouts allow, queries runtime tables in place, and returns results as runtime tables | user, 2026-12-19 | `specs/loup-runtime.md`; E03 and E27 depend on it |
| D7 | Extensions are linked statically; no `dlopen`, no `INSTALL` from the network until Helios has a loader | lead, 2026-12-19 (follows D2) | `LOAD json` etc. succeed as no-ops for built-in extensions, as in a static DuckDB build |
| D8 | Development and conformance runs are on the host (Linux, Loup's libOS lane, no libc). The Helios backend comes after the engine runs on the host | lead, 2026-12-19 | E34 |
| D9 | **Math from the Loup runtime too**: a libm whose results equal glibc's bit for bit is asked of Loup (A5, `ak_3FT9NFEWQJTR`) | user, 2026-12-19 | E18.24 codes against `source/lib/libm`; if declined, E18.65 reuses loup-postgresql's pure-Loup libm |
| D10 | **The test runner does not wait for E28/E33**: MD5 is ported in E00 (E00.46) and the runner matches `<REGEX>:` with `system.regex` directly, moving onto E28's interface later | user, 2026-12-19 | E00.14, E00.17; E33.2 keeps only the MD5 checks |
| D11 | **We ask, we do not contribute.** Loup said yes to A1–A3 (and the A4 gaps) on condition that loup-duckdb writes them as PRs to the loup repository (M-16-23). The user decided loup-duckdb does not contribute code to loup; instead asks A6–A10 ask Loup to build them (and A5's thread was corrected the same way) | Loup maintainer 2026-12-19; user 2026-12-20 | epic E36 tracks the asks, reviews specs, supplies test data and accepts results; the 'If ask A6-A9 is declined' fallbacks port a piece under `source/lib/` if Loup declines; consumers code against adapters in `source/lib/` |
| D12 | **Only Loup code.** Every component of DuckDB is rewritten in Loup, and loup-duckdb must eventually build and test on a machine that runs nothing but Loup code (Helios): Helios is all Loup, so every tool of ours is Loup as well: no C or C++ of ours anywhere, and the build, the code generators, the test runners, the scoreboard, CI and the leak harness are Loup programs, not Python or bash | user, 2026-12-20 | only the steps that fetch, build and run upstream's C++ reference (E00.5-E00.7, E00.47, the `tools/check-*.sh` comparisons) stay on a development host; they drive upstream's own binaries (`unittest`, `duckdb`) instead of new C++ (E00.28, E01.17), and whatever a check needs from the reference is recorded there as data (E00.49) so the comparison itself runs anywhere Loup runs; upstream's pytest shell tests get a Loup port (E25.22); the Link-AI roadmap scripts are project management, not part of the product; `tools/*.sh` wrap `loup build` and `loup test` only for convenience, and anything they add (LOUPPATH, the toolchain pin) moves into Loup or a project file before E34 |

## Upstream to here

`source/` mirrors upstream `src/`: code for upstream `src/<area>/<path>.cpp` goes in
`source/<area>/<path>.loup`, and the headers in `src/include/duckdb/<area>` belong to the same
module. Additions that have no upstream directory are marked *new*.

| Upstream | Here |
| --- | --- |
| `src/catalog`, `common`, `execution`, `function`, `logging`, `main`, `optimizer`, `parallel`, `parser`, `planner`, `storage`, `transaction`, `verification` | `source/<same>` |
| `src/common/local_file_system.cpp`, `thread_util`, allocator, `cgroups` | `source/platform/` (*new*: one interface, `host/` and `helios/` backends) |
| `extension/<name>` (core_functions, json, parquet, icu, tpch, tpcds, autocomplete) | `source/extension/<name>` |
| `extension/autocomplete/grammar` (the PEG grammar, D3) | `source/parser/peg/grammar` |
| `tools/shell` | `source/shell` |
| `third_party/<lib>` that is not covered by the Loup runtime (re2 if `system.regex` cannot serve, utf8proc, ICU data, fast_float, fmt, mbedtls parts, FSST, fastpforlib, hyperloglog, tdigest, skiplist, pdqsort) | `source/lib/<name>` |
| `test/**` | run in place from `third_party/duckdb-1.5.6/test` by `tests/harness`; never copied, never edited |
| `test/sqlite` (sqllogictest runner) | `tests/harness/sqllogictest/` (Loup) |
| `benchmark/` | run in place by `tools/bench` (later) |
