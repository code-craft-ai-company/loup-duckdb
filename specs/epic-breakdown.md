# DuckDB v1.5.6 codebase analysis and epic breakdown

Reference: `third_party/duckdb-1.5.6` (tag v1.5.6, commit 069cc9f9b5be). Line counts are C/C++
lines including headers and comments, measured 2026-12-19.

## Goal and constraints

- **A complete port of DuckDB to Loup.** This means the whole in-tree product: the engine, the
  CLI, and the in-tree extensions (JSON, Parquet, ICU, TPC-H, TPC-DS, autocomplete). Behaviour
  is judged by DuckDB's own sqllogictest suite, run unchanged.
- **The end target is Helios** (`../helios`), the Loup operating system, where at first there
  is **no libc and no C compiler**. So:
  - No FFI to C libraries, on any target. Each `third_party/` dependency the engine uses is
    reimplemented in Loup or dropped. That covers ICU, RE2, zstd, lz4, snappy, brotli, miniz,
    mbedtls, utf8proc, yyjson, Thrift, fast_float, fmt and libpg_query. jemalloc, Catch and
    httplib are dropped or replaced by Loup facilities.
  - All OS access goes through one platform layer: files, directories, memory, threads, time,
    entropy, environment. It has one backend for the host (development and testing) and one for
    Helios.
  - Extensions are linked statically. `dlopen`-based loadable extensions are out of scope until
    Helios has a loader.
- **Broadly useful pieces come from the Loup runtime** (decisions D5, D6): columnar tables, JSON
  and the common compression codecs are requested from Loup (`specs/loup-runtime.md`), and the
  epics below use them instead of porting yyjson, zstd, lz4, snappy, brotli and miniz.
- **Parser: PEG** (D3). **Files: real `.duckdb` files, byte-compatible** (D4). All decisions are
  in `specs/compatibility-target.md`.
- Development and conformance testing run on the host Linux machine first. Bringing up Helios is
  a separate epic, and it starts once the engine runs on the host platform layer.

## Size of the codebase

| Part | Lines | Notes |
| --- | ---: | --- |
| `src/` (core engine) | 465,700 | includes 146k lines of headers in `src/include` |
| `extension/` (in-tree) | ~580,000 | ICU is 437k of it, mostly the ICU library and data; TPC-DS dbgen 54k |
| `tools/shell` (CLI) | 15,600 | includes linenoise 5.3k |
| `third_party/` | ~490,000 | everything here is replaced by Loup code or dropped |
| Tests | 4,870 sqllogictest files | 4,120 under `test/sql`; runner in `test/sqlite` (4.5k lines) |

Core engine by directory: common 71.7k, execution 48.1k, storage 47.3k, function 44.9k,
main 27.3k, planner 26.4k, optimizer 21.2k, parser 16.2k, catalog 8.7k, parallel 3.3k,
transaction 2.5k, logging 1.5k, verification 0.4k (plus their headers).

## Epics

Grouped by layer and ordered roughly by dependency. "Tests" names the `test/sql/<dir>` suites
(file counts) that measure each epic.

### Foundation and platform

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E00 | **Foundation**: Loup toolchain pin, package manifest, upstream vendoring, a Loup sqllogictest runner, CI script, roadmap tooling | `test/sqlite` (4.5k) | the runner itself |
| E01 | **Platform layer**: one interface for files, directories, memory, threads, mutexes/condition variables, clocks, entropy and environment. A host backend now and a Helios backend later. Replaces jemalloc, `local_file_system`, `thread_util`, `cgroups` | `common/local_file_system`, `file_system`, `virtual_file_system`, `allocator` (~5k) | indirect |
| E02 | **Common runtime**: exceptions/ErrorData, string utilities, enums, serializer, hashing, random (PCG), checksum, gzip/pipe/compressed file systems, tree/box renderers, progress bar, encryption hooks | rest of `src/common` (~25k) | error (15), overflow (7) |

### Values and kernels

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E03 | **Core types and vectors**, built as views over Loup runtime tables where layouts agree (ask A1): LogicalType, Value, Vector (flat/constant/dictionary/sequence), DataChunk, SelectionVector, validity masks, string_t, hugeint/uhugeint, decimal, date/time/timestamp/interval, uuid, bit, blob, bignum, nested types, geometry, variant | `common/types` (25.4k) | types (433) |
| E04 | **Vectorized kernels and row layout**: vector operations, arithmetic/comparison/cast operators, row operations, TupleDataCollection, ColumnDataCollection, radix partitioning, sort infrastructure (pdqsort, ska_sort, vergesort) | ~17k | indirect |

### SQL front end

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E05 | **SQL parser**: grammar and transformer to DuckDB's AST (statements, expressions, table refs, constraints) | `third_party/libpg_query` (58k), `src/parser` (16.2k); PEG route: `extension/autocomplete` (11.4k + 37 grammar files) | parser (29), peg_parser (61), keywords |
| E06 | **Catalog**: catalogs, schemas, tables, views, sequences, macros, types, indexes, dependency manager, default views (`pg_catalog`, `information_schema`) | `src/catalog` (8.7k) | catalog (119), create (16), alter (107), pg_catalog (18) |
| E07 | **Binder and logical planner**: statements, table refs, query nodes, expressions; subquery flattening; CTEs (incl. recursive), set operations, PIVOT/UNPIVOT, generated columns | `src/planner` (26.4k) | binder (38), subquery (89), cte (62), setops (24), pivot (35), generated_columns (39) |
| E08 | **Optimizer**: ~35 passes, including filter pushdown/pullup, join order (DP + cardinality estimation), statistics propagation, rewrite rules, CSE, TopN, late materialization | `src/optimizer` (21.2k) | test/optimizer (143), optimizer (40), explain (6) |

### Execution

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E09 | **Execution core**: physical plan generator, expression executor, pipelines and meta-pipelines, task scheduler and parallelism (replaces concurrentqueue), projection/filter/scan/limit/set/helper operators | `src/execution` core (~9k), `src/parallel` (3.3k) | projection, filter, limit (11), parallelism (70) |
| E10 | **Aggregation**: grouped aggregate hash table, perfect hash aggregate, ungrouped aggregates, DISTINCT, GROUPING SETS/ROLLUP/CUBE | `operator/aggregate` (4.4k) + hash tables | aggregate (153) |
| E11 | **Joins**: hash join (incl. out-of-core), nested loop, piecewise merge, IEJoin, ASOF, perfect hash join, semi/anti/mark | `operator/join` (8.4k) | join (115) |
| E12 | **Sorting, TopN and window functions**: ORDER BY, TopN, window operator, segment trees, frames, QUALIFY (replaces skiplist) | `common/sort` (3.2k), `operator/order`, `function/window` (6.2k) | order (33), topn (21), window (78) |

### Storage and transactions

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E13 | **Storage engine**: buffer manager, block/single-file manager, metadata, row groups and column data, checkpointing, WAL and replay, temporary files and spilling to disk, ATTACH/DETACH | `src/storage` minus compression (~37k) | storage (601), attach (86), outofcore (10) |
| E14 | **Compression and statistics**: RLE, bit-packing (fastpforlib), dictionary, FSST, ALP/ALPRD, Chimp/Patas, roaring, zstd; zonemaps and column statistics | `storage/compression` (9.7k), `storage/statistics` (3.2k) | inside storage (601) |
| E15 | **Transactions and MVCC**: transaction manager, undo buffer, version info, uncommitted local storage, commit/rollback, conflict detection | `src/transaction` (2.5k) + `storage/table` version parts | transactions (70) |
| E16 | **DML and DDL execution**: INSERT, UPDATE, DELETE, ON CONFLICT, MERGE INTO, RETURNING, constraints (NOT NULL, CHECK, PK/UK/FK), CREATE/ALTER/DROP | `operator/persistent` (4.5k), `operator/schema` | insert, update (35), delete (22), upsert (46), merge (22), returning, constraints (50) |
| E17 | **Indexes**: ART index, index framework, index-backed constraints, index scans | `execution/index` (5.6k) | index (145) |

### Function library

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E18 | **Scalar functions and casts**: string, math, date/time, list/array, struct, map, union, enum, bit, blob, regex, hashing, generic; the cast system; collations; jaro-winkler | `function/scalar` (14.1k), `function/cast` (5.6k), `core_functions/scalar` (16.6k) | function (361), cast (30), collate (24) |
| E19 | **Aggregate functions**: sum/avg/min/max/count, statistical, regression, quantile/median/mode, approximate (HyperLogLog, t-digest), list/histogram, string_agg | `function/aggregate` (2k), `core_functions/aggregate` (7.2k) | aggregate |
| E20 | **Table functions, PRAGMAs, system views**: range/generate_series, unnest, `duckdb_*()` functions, PRAGMA, SUMMARIZE, glob, read_text/read_blob | `function/table` (12.9k), `function/pragma` | table_function (43), pragma (49), settings (32) |

### I/O and formats

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E21 | **CSV and multi-file I/O**: CSV sniffer and parallel scanner, CSV writer, COPY TO/FROM, EXPORT/IMPORT DATABASE, multi-file reader, hive partitioning, globbing | `operator/csv_scanner` (8.2k), `common/multi_file` (2.5k) | copy (539), export (22), copy_database (11) |
| E22 | **JSON extension**: JSON type, functions, `read_json`, on the runtime's JSON library (ask A2) | `extension/json` (10k); yyjson is replaced by the runtime | json (85) |
| E23 | **Parquet extension**: reader, writer, encodings, and a Loup Thrift compact-protocol codec | `extension/parquet` (21.9k), thrift (3.8k) | test/parquet (54), copy |

### Product surface

| # | Epic | Upstream source (lines) | Tests |
| --- | --- | --- | --- |
| E24 | **Client API and session**: Database, Connection, ClientContext, config and settings, prepared statements, query results (materialized/streaming), Appender, Relation API, profiler, logging, secrets, statically linked extension registry | `src/main` (27.3k minus capi), `src/logging` (1.5k) | prepared (36), secrets (6), logging (15), detailed_profiler |
| E25 | **Command-line shell**: the `duckdb` binary, dot commands, output modes, line editing (replaces linenoise), highlighting | `tools/shell` (15.6k) | shell tests |
| E26 | **TPC-H and TPC-DS extensions**: dbgen/dsdgen data generators and query sets, which are also the benchmark workloads | `extension/tpch` (5k), `extension/tpcds` (54k) | tpch (24), tpcds (11) |
| E27 | **Loup tables and interop**: query Loup runtime tables in place and return results as runtime tables (ask A1, like DuckDB's pandas integration); Arrow IPC and C data interface; then the C ABI and ADBC for host embedders | `main/capi` (8.7k), `common/adbc` (4.5k), `common/arrow` + arrow table function (3k) | test/api, test/arrow |

### Libraries rewritten in Loup (formerly `third_party/`)

| # | Epic | Replaces (lines) | Needed by |
| --- | --- | --- | --- |
| E28 | **Regex**: adapt the runtime's `system.regex` (RE2-style) if it runs natively and freestanding and matches RE2 syntax and errors; otherwise a Loup RE2 port | re2 | E18 (regexp_*), optimizer regex range filter, LIKE rewrites |
| E29 | **Codec integration**: wire the runtime's gzip, zstd, lz4, snappy and brotli (ask A3) into compressed file systems, storage zstd and Parquet; verify byte compatibility against the reference | replaces zstd 45k, brotli 47k, lz4 3.4k, snappy 2.5k, miniz 9k | E14 (zstd), E21 (gzip/zstd CSV), E23 (Parquet) |
| E30 | **Unicode**: normalization, case mapping, grapheme iteration, character properties, generated from Unicode data files | utf8proc 19k | E18 string functions, collations, E25 |
| E31 | **ICU replacement**: IANA tz database, TIMESTAMPTZ arithmetic, calendars, `strftime`/`strptime` with time zones, collations (CLDR/UCA), generated from upstream data files | ICU 437k (the extension's own code is 4.7k) | E18 date functions, `icu` extension behaviour, collate (24), timezone (5) |
| E32 | **Number formatting and parsing**: shortest float to string, fast float parsing, `fmt`-style formatting, `printf`/`format` functions | fast_float 2.5k, fmt 7k | E03, E18, every output path |
| E33 | **Cryptography**: MD5, SHA-1, SHA-256, HMAC, AES-GCM/CTR (database encryption), RSA signature verification (extension signing) | mbedtls 47k (subset) | E02 encryption, E18 hash functions, E13 encrypted files |

### Helios and conformance

| # | Epic | Scope | Tests |
| --- | --- | --- | --- |
| E34 | **Helios port**: Helios backend of the platform layer (E01), build profile, file and thread services, a CLI on the Helios shell, running the test suite on Helios | coordinates with `../helios` (Loup Asks / Helios Asks) | the sqllogictest suite on Helios |
| E35 | **Conformance and performance**: full sqllogictest sweep and scoreboard, query verification, fuzzer and issue corpora, benchmarks against reference DuckDB, memory/leak checks | `src/verification`, `benchmark/`, `test/fuzzer` (282), `test/issues` (221) | everything |

### Loup runtime packages built here (added 2026-12-20)

Loup answered asks A1-A3 with decision M-16-23 (D11): yes, but loup-duckdb builds them, spec PR first, as PRs to
the loup repository. The library ports that the roadmap had as "If ask A<n> is declined" fallbacks became this
epic; the fallback items were retired (`RETIRED` in `tools/roadmap/roadmap_data.py`).

| # | Epic | Builds (in the loup repository) | Needed by |
| --- | --- | --- | --- |
| E36 | **Loup runtime packages**: the contribution workflow and building against unreleased packages; the shared Arrow-compatible table package (joint spec with loup-sqlite and loup-postgresql); a glibc-compatible libm (A5) and loup.crypto's constant-time AES and streaming AEAD (loup#3479); the system.json document API; the codec package (DEFLATE identical to miniz, XXH64, zstd identical to libzstd 1.5.6, LZ4 block, Snappy raw, Brotli at quality 11) | miniz 9k, zstd 28k (decoder and compressor; zstdmt, dict and zbuff dropped), lz4 2.6k, snappy 4.3k, brotli 45k (quality-11 encoder path), mbedtls AES/GCM (behaviour reference) | E03 and E27 (tables), E02, E18 and E22 (JSON), E13, E14, E21, E23 and E29 (codecs), E13, E23 and E33 (AES), E18 (libm) |

## Decisions

Made 2026-12-19; recorded in `specs/compatibility-target.md`: PEG parser (D3), real `.duckdb`
files (D4), JSON and common codecs from the Loup runtime (D5), runtime tables (D6), static
extensions (D7), host first and then Helios (D8). Out-of-tree extensions (httpfs, fts, spatial, …)
are out of scope; `third_party/snowball` is only used by fts.

## Findings from the roadmap's first pass (2026-12-19)

Reading the upstream code to write the roadmap corrected or sharpened the breakdown:

1. **The PEG front end mostly exists upstream.** `extension/autocomplete` holds the grammar, a matcher, a
   tokenizer, `parser/peg_parser.cpp` and ~40 `transformer/transform_*.cpp` files, so E05 is a port. v1.5.6's
   default parser is still libpg_query: its results, errors and error positions are the behaviour to match.
   `test/configs/peg_parser_strict.json` runs the whole suite in strict PEG mode (one skip). libpg_query's 58k
   lines are the behavioural reference, not code to port.
2. **Byte compatibility is per storage version.** v1.5.6 reads storage versions 64–68 and writes 64 (the v1.0.0
   format) unless `storage_compatibility_version` or `ATTACH (STORAGE_VERSION ...)` asks for newer;
   serialization versions run 1–7 (`src/storage/version_map.json`).
3. **GEOMETRY and VARIANT reach beyond E03**: casts, functions, storage column data
   (`src/storage/table/geo_column_data.cpp`, `variant_column_data.cpp`, `src/storage/table/variant/`),
   statistics, Parquet shredding/GeoParquet, coordinate-system catalog entries (E06, E13, E14, E18, E23).
4. **Code generation**: upstream generates serializers, function lists, settings, enum utilities and storage
   version info from JSON (`scripts/generate_*.py`). Our generators are E00 work.
5. **Not every test runs unchanged.** 145 C++ test files (74 in `test/api`, plus `test/common`, appender, arrow,
   persistence) are ported as Loup tests (E35). Shell tests are pytest with `--shell-binary` and run unchanged
   (E25). 46 test files require httpfs and 3 sqlite_scanner: skipped as upstream skips them.
6. **The test runner needs gzip from day one**: 27 test files `unzip` `.db.gz` data, so E00 depends on ask A3 (with
   a fallback).
7. **Library placement**: skiplist is used by core_functions' windowed quantiles (E19); HyperLogLog distinct
   statistics are persisted, so E14 needs them bit-exact; pdqsort/ska_sort/vergesort serve `src/common/sort`
   (algorithms E04, framework E12).
8. **Encryption is on the critical path and Loup Lite lacks the ciphers**: database encryption (E13) and Parquet
   encryption (E23) need AES-GCM; Lite has only SHA-2/3 and BLAKE2/3 (no MD5, SHA-1, AES). A further ask to Loup.
9. **Data versions to pin**: ICU 66.1 with tzdata 2026d; utf8proc 2.9 (Unicode 15.1).
10. **The reference build** must enable json, icu, tpch, tpcds and autocomplete explicitly
    (`extension_config.cmake` loads only core_functions and parquet by default).
11. `test/configs` has ~40 alternative run configurations (verification, force_storage, vector_size_512,
    latest_storage, encryption, ...) to run in E35. Arrow IPC is not in DuckDB's tree (new work in E27). Settings
    live in `src/main` (E24), though their tests sit in `test/sql/settings`.

## Roadmap tooling

- `tools/roadmap/epics/eNN.py`: one module per epic, the source of the Link-AI board (`roadmap_data.py` lists them).
- `tools/roadmap/coverage.py`: every upstream source file, `third_party/` library and `test/sql` directory must be
  named by some item (`--check`); `--sizes 1500` lists items covering more than 1,500 upstream lines.
- `tools/roadmap/build_roadmap.py --markdown | --board [--propose WHY] | --link`.
