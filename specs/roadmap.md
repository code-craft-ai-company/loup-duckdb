# loup-duckdb roadmap

Generated from `tools/roadmap/roadmap_data.py` by `tools/roadmap/build_roadmap.py --markdown`; do not edit by hand.
The live board is project `loup-duckdb` in Link-AI. Item ids appear once the board is built.

Conventions: `Ask Loup: ...` items track requests to the Loup project (`specs/loup-runtime.md`, `status/loup-asks/`). A description that says "Depends on ask A<n>" uses the Loup runtime piece of that ask; under Loup's decision M-16-23 (D11) loup-duckdb builds A1-A4 itself as PRs to the loup repository, in E36. Epics follow `specs/epic-breakdown.md`, decisions D1-D11 `specs/compatibility-target.md`. "Done when" is measured by upstream sqllogictest files passing unchanged, or by byte compatibility with the reference DuckDB v1.5.6 build.

## Goal: loup-duckdb: a complete DuckDB v1.5.6 port in Loup, running on Helios

Due 2028-12-31. Done when:

1. DuckDB v1.5.6's sqllogictest suite, run unchanged by the Loup runner, passes every file the reference build passes; skips only where upstream skips (httpfs, sqlite_scanner)
2. .duckdb files (storage v64-v68, with WAL) interchange with DuckDB v1.5.6 both ways; a deterministic workload writes byte-identical files
3. The in-tree extensions core_functions, JSON, Parquet, ICU, TPC-H, TPC-DS and autocomplete are statically linked and pass their suites; CSV, JSON and Parquet files round-trip with the reference
4. The `duckdb` CLI passes upstream tools/shell/tests (pytest, --shell-binary pointed at the Loup binary)
5. No C code and no C FFI: every third_party library is replaced by Loup code or the Loup runtime (asks A1-A4), and the sqllogictest suite passes on Helios at the same rate as on the host
6. Performance (proposed factor): TPC-H SF10 and TPC-DS SF1 total query time within 2x of reference DuckDB v1.5.6 on the same machine and thread count

## Epics

| Epic | Start | End | Segments | Items |
| --- | --- | --- | --- | --- |
| E00 Foundation: toolchain, upstream reference, sqllogictest runner, runtime asks | 2026-12-21 | 2027-02-26 | 6 | 49 |
| E01 Platform layer: one OS interface, host backend now, Helios later | 2026-12-28 | 2027-03-26 | 3 | 19 |
| E02 Common runtime: errors, strings, serializer, hashing, renderers | 2027-01-04 | 2027-04-16 | 7 | 41 |
| E03 Core types and vectors | 2027-01-11 | 2027-05-14 | 7 | 45 |
| E04 Vectorized kernels and row layout | 2027-02-15 | 2027-06-11 | 6 | 39 |
| E05 SQL parser: PEG grammar, engine and transformer | 2027-02-01 | 2027-08-13 | 7 | 59 |
| E06 Catalog: schemas, entries, dependencies, default views | 2027-03-01 | 2027-06-25 | 5 | 26 |
| E07 Binder and logical planner | 2027-03-15 | 2027-09-24 | 9 | 52 |
| E08 Optimizer | 2027-06-07 | 2027-12-17 | 8 | 48 |
| E09 Execution core: plan generator, expressions, pipelines, scheduler | 2027-04-05 | 2027-08-13 | 9 | 36 |
| E10 Aggregation: hash tables and aggregate operators | 2027-05-17 | 2027-09-17 | 3 | 16 |
| E11 Joins | 2027-06-01 | 2027-10-29 | 5 | 24 |
| E12 Sorting, TopN and window functions | 2027-06-14 | 2027-11-26 | 5 | 26 |
| E13 Storage engine: byte-compatible .duckdb files, WAL, buffers | 2027-05-03 | 2027-12-31 | 9 | 58 |
| E14 Compression and statistics: byte-compatible column segments | 2027-07-05 | 2028-02-25 | 7 | 32 |
| E15 Transactions and MVCC | 2027-06-07 | 2027-11-12 | 4 | 20 |
| E16 DML and DDL execution | 2027-06-21 | 2027-11-26 | 5 | 19 |
| E17 Indexes: ART and the index framework | 2027-08-02 | 2028-01-28 | 4 | 20 |
| E18 Scalar functions and casts | 2027-05-03 | 2028-01-28 | 8 | 65 |
| E19 Aggregate functions | 2027-07-05 | 2027-12-17 | 6 | 27 |
| E20 Table functions, PRAGMAs and system views | 2027-07-19 | 2027-12-17 | 5 | 18 |
| E21 CSV and multi-file I/O: reader, sniffer, writer, COPY, EXPORT | 2027-08-16 | 2028-03-31 | 8 | 34 |
| E22 JSON extension on the runtime's JSON library | 2027-10-04 | 2028-03-31 | 5 | 25 |
| E23 Parquet extension: Thrift codec, reader, writer | 2027-10-04 | 2028-05-26 | 7 | 49 |
| E24 Client API and session: database, connection, settings, extensions | 2027-04-05 | 2028-02-25 | 9 | 41 |
| E25 Command-line shell | 2027-11-01 | 2028-04-28 | 5 | 22 |
| E26 TPC-H and TPC-DS extensions | 2027-07-05 | 2028-02-25 | 3 | 24 |
| E27 Loup tables and interop: runtime tables, Arrow, C ABI | 2028-01-03 | 2028-07-28 | 4 | 26 |
| E28 Regex: system.regex adapter or a Loup RE2 | 2027-04-05 | 2027-07-16 | 3 | 12 |
| E29 Codec integration: runtime codecs into files, storage and Parquet | 2027-08-02 | 2028-01-28 | 4 | 16 |
| E30 Unicode: normalization, case mapping, graphemes (replaces utf8proc) | 2027-02-01 | 2027-05-07 | 3 | 9 |
| E31 ICU replacement: time zones, TIMESTAMPTZ, collations | 2027-08-02 | 2028-03-31 | 5 | 18 |
| E32 Number formatting and parsing (replaces fmt and fast_float) | 2027-01-18 | 2027-04-30 | 3 | 11 |
| E33 Cryptography: digests, AES for encrypted files, signatures | 2027-05-03 | 2027-08-27 | 3 | 13 |
| E34 Helios port: platform backend, CLI and the suite on Helios | 2028-03-06 | 2028-11-30 | 3 | 17 |
| E35 Conformance and performance | 2027-01-04 | 2028-12-31 | 6 | 26 |
| E36 Loup runtime packages: asks A5-A11, spec reviews, test data and acceptance | 2026-12-21 | 2028-01-14 | 7 | 17 |

## E00 Foundation: toolchain, upstream reference, sqllogictest runner, runtime asks

2026-12-21 to 2027-02-26 · `wi_XC37PGVX8TVK`

### E00.s1 · Toolchain, package and conventions (2026-12-21 to 2026-12-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.1 | Install Loup Lite 1.36.1 and pin it for the project | task | p1 | wi_8ASMB4R43KTD |
| E00.2 | Package manifest and the `duckdb` library and binary skeleton | task | p1 | wi_6ACK01S20W9E |
| E00.3 | Coding conventions and upstream-mapping rules | task | p2 | wi_76RFQTJ015EW |
| E00.4 | Continuous build-and-test program | task | p2 | wi_EH5KBVXCG980 |

- **E00.1** Loup: tools/env.sh, tools/toolchain-pin.txt. Install from the Loup releases into ~/.loup, verify SHA256SUMS and record the pinned version in CLAUDE.md and tools/toolchain-pin.txt; tools/env.sh refuses to run with another version. Done when: `loup --version` reports 1.36.1 and a hello-world .loup builds natively for the host libOS lane with no libc.

- **E00.2** Loup: loup-duckdb.lppkg, source/main/version.loup, source/shell/main.lphc. The engine library (source/) and the shell entry (source/shell), host libOS lane, no libc (D2); the version line and source id come from upstream (v1.5.6, 069cc9f9b5be). Done when: `tools/build.sh` produces build/duckdb whose `-version` line matches the reference v1.5.6 build's byte for byte.

- **E00.3** Loup: docs/conventions.md. Upstream src/<area>/<path>.cpp maps to source/<area>/<path>.loup (specs/compatibility-target.md); each module header names the upstream files it ports; module modes (host.dual for engine logic, host.native only for platform/host and entry points); naming rule for upstream classes that clash with Loup built-ins (DuckDB has its own String, and Result/Option/List are taken); where the Loup pitfalls list lives (copied rules from ../loup-postgresql/CLAUDE.md). Done when: reviewed and referenced from CLAUDE.md.

- **E00.4** Loup: tools/ci.loup. One Loup program (D12; run with `loup run`, so it works wherever Loup does, Helios included): build, unit tests (`loup test --strict tests/unit`), code-generator freshness check (E00.s5), and the sqllogictest scoreboard on the configured subset. Depends on: E00.s4. Done when: one command reproduces the status of main and exits non-zero on any regression against the previous scoreboard.

### E00.s2 · Upstream DuckDB v1.5.6 and the reference oracle (2027-01-01 to 2027-01-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.5 | tools/fetch-upstream.sh: download and verify DuckDB v1.5.6 | task | p1 | wi_Y7S5NXFX62YB |
| E00.6 | Reference DuckDB v1.5.6 build as the differential oracle (host only, never shipped) | task | p1 | wi_Y7ZAM8E27DES |
| E00.7 | Reference builds for the compile-time test configurations | task | p2 | wi_QA85Y507WGB0 |
| E00.8 | Reference baseline: which upstream tests pass on the reference | task | p1 | wi_ZYQWX7D82DE1 |
| E00.9 | Differential oracle harness | task | p2 | wi_GF9ETSCN6E1Z |
| E00.47 | Deterministic reference build for byte-identical files | task | p1 | wi_D381H5EBM85J |
| E00.49 | Recorded reference answers, so comparisons run where only Loup runs | task | p1 |  |

- **E00.5** Loup: tools/fetch-upstream.sh. Fetch tag v1.5.6 (commit 069cc9f9b5be), verify commit and archive hash, unpack into third_party/duckdb-1.5.6; idempotent; fails if the clone has local changes, since test/ and data/ are used in place and never edited. Done when: a clean checkout reproduces the tree bit for bit.

- **E00.6** Upstream: CMakeLists.txt, Makefile, test/CMakeLists.txt. Loup: tools/build-reference.sh. CMake release build of third_party/duckdb-1.5.6 with BUILD_EXTENSIONS core_functions;json;parquet;icu;tpch;tpcds;autocomplete, plus the upstream `unittest` and `benchmark_runner` binaries, into a host-only directory outside the package. Never linked into or shipped with loup-duckdb (D2). Done when: reference `duckdb`, `unittest` and `benchmark_runner` run and report v1.5.6 069cc9f9b5be.

- **E00.7** Upstream: test/configs/vector_size_512.json, test/configs/latest_storage.json, test/configs/block_verification.json. Loup: tools/build-reference.sh. Some upstream configs need a different compile, not only a config file: STANDARD_VECTOR_SIZE=512 (require vector_size, 7+5+2 files), DUCKDB_LATEST_STORAGE (require no_latest_storage, 8 files), DUCKDB_ALTERNATIVE_VERIFY (require no_alternative_verify, 50 files) and the debug/relassert build that enables vector verification. Build each variant once so the baseline (E00.8) covers them. Done when: each variant builds and its unittest runs one file.

- **E00.8** Loup: tests/compat/reference-baseline.json. Run the reference unittest over every test/**/*.test and *.test_slow (4,870 files) in the default configuration, then under each config in test/configs that the project targets, and record pass/skip(reason)/fail and wall time per file. This list defines 'passes' for the goal and for every sweep item. Depends on: E00.6, E00.7. Done when: the baseline is committed with the reference build's version line and can be regenerated with one command.

- **E00.9** Loup: tools/diff-sql. Run the same statements on the reference CLI, or read the reference's recorded answers (E00.49) where no reference runs, and on loup-duckdb; compare results, error text, EXPLAIN output and duckdb_settings(); cross-open files (.duckdb, .wal, CSV, JSON, Parquet) written by either side and report the first differing byte with its structure (block, row group, page). Used by E13, E14, E21, E22 and E23 for byte compatibility. Depends on: E00.6. Done when: it reports a first diff on a seeded corpus (test/sql/select) and a byte diff on a pair of .duckdb files.

- **E00.47** Loup: tools/reference-patches/, tools/build-reference.sh. Decided 2026-12-19: .duckdb, WAL and CSV/JSON/Parquet output is byte-identical to DuckDB v1.5.6, not only interchangeable. The random fields DuckDB writes (the 16-byte db identifier from storage version 67, the persisted reservoir table sample, encryption nonces and salts) come from RandomEngine without a fixed seed, so a second reference variant takes its seed from an environment variable. The patch is applied to a copy under $LOUP_DUCKDB_SCRATCH, never to third_party/duckdb-1.5.6, and loup-duckdb honours the same variable. Comparisons run with threads=1. Byte-identical zstd and gzip output is A3's part (frames equal to libzstd 1.5.6 and miniz 10.0.3); EXPLAIN order is E08.2's. Depends on: E00.6. Done when: two runs of one workload with one seed give identical files on the reference, and E13.55 uses it.

- **E00.49** Loup: tests/compat/reference/, tools/record-reference.loup. Helios runs only Loup code (D12), so upstream's C++ reference can never run there; what the reference knows is recorded on a development host as data instead. A Loup program drives the deterministic reference build's own binaries (duckdb, unittest; E00.47) and stores: per-file verdicts (the E00.8 baseline), per-command outcomes of every file from upstream's runner in mode output_result (names, types, values rendered by the engine, error text; values with tabs or newlines flagged; E00.28), the EXPLAIN corpus (E08.4), the files the byte-compatibility workloads write (.duckdb, WAL, CSV, JSON, Parquet; D4) and the shell outputs (E25.22). E00.9, E00.28, E08.4 and the D4 checks compare against the recording whenever no reference build is at hand; on the host they can still run the reference live, and both must agree. Recordings are regenerated by one command and are checked for staleness against the reference build's version line and patch stamp. Depends on: E00.8, E00.47. Done when: a copy of the repository with no reference build and no C++ toolchain runs E00.9 and the D4 checks from the recording with the same verdicts as the live run.

### E00.s3 · Loup sqllogictest runner: test-file format and directives (2027-01-12 to 2027-01-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.10 | Runner design: architecture and the engine interface | task | p1 | wi_G28H4EDXV9SC |
| E00.11 | Test-file reader and tokenizer | feature | p1 | wi_PRZZM8RG1PDV |
| E00.12 | Test discovery, groups and skip lists | feature | p1 | wi_9FZQ3GWB3BZ7 |
| E00.13 | Substitutions, test directories and environment variables | feature | p1 | wi_47Y7CWB1TXB6 |
| E00.14 | statement ok / error / maybe and error matching | feature | p1 | wi_YKNYJH0EQWZP |
| E00.15 | query: header, value rendering and result layouts | feature | p1 | wi_FVY9FJ03MVVW |
| E00.16 | Sort modes and value comparison | feature | p1 | wi_S18EKJFV2T0D |
| E00.17 | Hashed results and query labels | feature | p2 | wi_JNAQ8QWKYPHH |
| E00.18 | skipif/onlyif, mode, halt, hash-threshold, set and reset | feature | p2 | wi_B6321NHBNZM8 |
| E00.19 | loop, foreach, endloop and continue | feature | p1 | wi_2QVEGE9KAFNZ |
| E00.20 | concurrentloop and concurrentforeach | feature | p2 | wi_EBXS5RMFMTWG |
| E00.21 | require, require-env and test-env | feature | p1 | wi_QD0YBRJYH7XZ |
| E00.22 | load, restart, reconnect and named connections | feature | p1 | wi_5SSA31C7PA6K |
| E00.23 | sleep, unzip and tags | feature | p2 | wi_KCA9WE4HWH87 |
| E00.24 | Minimal inflate in the test harness until the codec package lands | task | p2 | wi_8S64Y2P77AAG |
| E00.25 | Test configuration files (test/configs) | feature | p2 | wi_YYXH1F5ARC8J |
| E00.26 | Failure reports and logs | feature | p2 | wi_TWVB3J5EJGPX |
| E00.46 | MD5 for the runner and the engine (RFC 1321) | feature | p1 | wi_APEXXHWS27A8 |

- **E00.10** Upstream: test/sqlite/sqllogic_test_runner.hpp, test/sqlite/sqllogic_command.hpp, test/sqlite/README.md, test/include/test_helpers.hpp, third_party/catch. Loup: tests/harness/sqllogictest/. Decide: how the runner drives an engine (an in-process Loup backend on the E24 Connection API, and a host-only backend on the reference build for validation, behind one interface: open database with config, connections by name, run SQL, materialized typed result or error); one process per test file for crash isolation; the result model the comparisons need (typed columns, values cast to VARCHAR through the engine, as upstream does). Catch (third_party/catch) is dropped: the runner is its own driver and reporter. Done when: the design note is reviewed and the interface compiles with a stub backend.

- **E00.11** Upstream: test/sqlite/sqllogic_parser.cpp, test/sqlite/sqllogic_parser.hpp. Loup: tests/harness/sqllogictest/parser.loup. Lines with \r stripped; blank or #-comment lines separate records; statement text up to a blank line or ----; expected results up to the next empty line; expected error text only for statement error/maybe (and required for them outside the original sqlite tests); whitespace tokenizing of the directive line; the rule that single-line directives must be followed by a blank or comment line; failures reported as '<file>:<line>: <message>' like upstream. Done when: all 4,870 files under third_party/duckdb-1.5.6/test tokenize with no unknown directive and the record count per file equals a reference dump.

- **E00.12** Upstream: test/sqlite/test_sqllogictest.cpp, test/unittest.cpp, scripts/get_test_list.py. Loup: tests/harness/sqllogictest/discover.loup, tests/harness/skip.json. Find every .test, .test_slow and .test_coverage under test/ (and the in-tree extensions' test dirs) with upstream's group names and the slow/coverage tags; select by path, glob, group or tag; a project skip list with a reason and owning epic per entry for files that cannot run as sqllogictest here (out-of-scope extensions are skipped by require, not listed). Working directory is the upstream root, because tests name data/... relative paths. Done when: the discovered list equals the reference unittest --list-test-names-only output.

- **E00.13** Upstream: test/helpers/test_helpers.cpp, test/helpers/test_config.cpp, test/include/test_config.hpp. Loup: tests/harness/sqllogictest/env.loup. __TEST_DIR__ (3,551 uses), {DATA_DIR} (3,116), {TEMP_DIR} (510), {TEST_DIR}, {UUID}, {TEST_NAME}, {BASE_TEST_NAME}, {TEST_NAME__NO_SLASH}, __WORKING_DIRECTORY__, __BUILD_DIRECTORY__ and ${VAR} or {VAR} for test-env variables; a fresh per-test temp directory, created and cleared like ClearTestDirectory, and deletion of database files the test created; both the raw and the substituted expected text are accepted when comparing, as upstream does. Depends on: E01. Done when: a unit test covers each keyword and the files under test/sql/copy/csv that use {DATA_DIR} resolve their paths.

- **E00.14** Upstream: test/sqlite/result_helper.cpp, test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/statement.loup. statement ok (4,620 files), error (1,662), maybe (52), debug and debug_skip; optional connection name. Error matching: substring of the error message (raw and keyword-substituted), <REGEX>: and <!REGEX>: as a full match with dot matching newlines (629 files), matched with Loup's system.regex directly through a small harness adapter (tests/harness/sqllogictest/regex.loup, full match, dot matching newlines) that moves onto E28.2 once it lands; a sweep of the 629 files lists any pattern system.regex reads differently from RE2. An internal error never satisfies statement error (TestIsInternalError, always_fail_error_messages); ignore_error_messages turns a match into a skip of the rest of the file. Depends on: E24, E00.44. Done when: on the reference backend the verdicts equal unittest for test/sql/error and test/sql/catalog.

- **E00.15** Upstream: test/sqlite/result_helper.cpp, test/sqlite/result_helper.hpp. Loup: tests/harness/sqllogictest/query.loup. query <T|I|R...> [sort|connection] [label] (3,990 files): column count from the type string; rendering each value through a VARCHAR cast in the engine, NULL, (empty) for empty strings, booleans as 1/0, NUL bytes as \0, and for the original sqlite tests floats and decimals cast to BIGINT; expected values either one per line or one row per line split on tabs, with upstream's guess rules; column-count mismatch handling and the messages that go with it; <FILE>: expected results read with read_csv (62 files; needs E21). Depends on: E03, E24. Done when: on the reference backend the verdicts equal unittest for test/sql/select and test/sql/types.

- **E00.16** Upstream: test/sqlite/result_helper.cpp. Loup: tests/harness/sqllogictest/compare.loup. nosort, rowsort/sort (row-wise, byte order of the rendered strings) and valuesort (each value independently); the default sort_style from the config with the second comparison pass; exact string comparison first, then <REGEX>: per value, then numeric comparison by casting both sides to the column's SQL type (Value::ValuesAreEqual tolerance for floats) and boolean true/false vs 1/0. Mismatch report 'Mismatch on row N, column C(index i)'. Depends on: E03. Done when: unit tests over recorded results, and the reference-backend verdicts equal unittest for test/sql/aggregate.

- **E00.17** Upstream: test/sqlite/result_helper.cpp. Loup: tests/harness/sqllogictest/hash.loup. 'N values hashing to <md5>' results (43 files): MD5 over each rendered value plus newline after sorting; hash-threshold; labels (233 files) whose hash is shared across queries and connections under a lock, reset label; mode output_hash prints instead of comparing. MD5 is the engine's own port, done early for the runner (E00.46). Depends on: E00.46. Done when: hashes equal the reference for test/sql/tpch and the label files in test/sql/join.

- **E00.18** Upstream: test/sqlite/sqllogic_test_runner.cpp. Loup: tests/harness/sqllogictest/runner.loup. skipif/onlyif on system names (duckdb; postgresql counts as ours for the original sqlite tests) and on loop variables with = <> < <= > >= joined by && (numeric for ordering, string for equality); mode skip/unskip (89 and 35 uses), output_result, output_hash, no_output, debug; halt; hash-threshold; set ignore_error_messages / always_fail_error_messages (comma lists with spaces) and set seed (runs SELECT SETSEED and forces skip_reload); reset label. Done when: unit tests per directive and the reference-backend verdicts equal unittest for test/sql/function.

- **E00.19** Upstream: test/sqlite/sqllogic_test_runner.cpp, test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/loops.loup. loop i start end (380 files), foreach (425), nested loops, commands buffered until the outer endloop and then executed; substitution of ${i} and {i} in SQL, expected results and load paths; foreach token groups <compression>, <alltypes>, <numeric>, <integral>, <signed>, <unsigned>, <all_types_columns> and !token removal, and comma-separated multi-variable foreach; continue skips the rest of the innermost iteration. Done when: the reference-backend verdicts equal unittest for test/sql/storage/compression and test/sql/types.

- **E00.20** Upstream: test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/concurrent.loup. Each iteration on its own thread with a fresh connection (on_new_connection applied), iterations shuffled, at most max_test_threads at once; only statement, query, sleep and reset label allowed inside; no nesting of parallel loops, no named connections, no restart; first failure stops the file and is reported with its iteration. 98 + 6 files. Depends on: E01, E09. Done when: test/sql/parallelism/interquery passes on the reference backend as under unittest.

- **E00.21** Upstream: test/sqlite/sqllogic_test_runner.cpp. Loup: tests/harness/sqllogictest/require.loup. require on extensions (1,225 files: parquet 415, json 171, tpch 159, autocomplete 82, icu 63, tpcds 25 are built in and present, D7; httpfs 46, sqlite_scanner 3, inet 3 are not built and skip, as on a reference build without them; unknown names fail); on build properties vector_size, exact_vector_size, block_size, 64bit, longdouble, ram, disk_space, noforcestorage, skip_reload, no_alternative_verify, no_latest_storage, no_vector_verification, no_extension_autoloading with its EXPECTED/FIXME explanation, allow_unsigned_extensions, vacuum_rebuild_indexes, notwindows, windows, notmusl, notmingw, mingw, nothreadsan, strinline; --require turning a missing requirement into a failure; require-env and test-env with the implicit env[...] tags. Depends on: E01. Done when: the skip counts per reason equal the reference baseline (E00.8).

- **E00.22** Upstream: test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/lifecycle.loup. load <path> [readonly|readwrite] [version] (705 files): delete the target unless read-only, set access_mode and serialization_compatibility, initial_db from the config; restart (373 files) keeping config options, user settings, client config, search path and the query log writer, with no_extension_load; the force-reload mode that restarts before each query when CanRestart holds (no attached databases, prepared statements, open transaction or temporary objects); reconnect re-running on_init/on_new_connection; named connections created on first use (148 files). Depends on: E24, E13. Done when: test/sql/storage/wal and test/sql/attach verdicts on the reference backend equal unittest.

- **E00.23** Upstream: test/sqlite/sqllogic_test_runner.cpp, test/sqlite/validate_tags_usage.sh, test/sqlite/tags/. Loup: tests/harness/sqllogictest/misc.loup. sleep N second(s)/milli/micro/nano; unzip <file.gz> [target|NULL] into __TEST_DIR__ (21 files, gzip through E00.24 until the codec package lands); tags declared once, before any test command, plus implicit tags (slow, coverage, env[...]); select-tag, select-tag-set, skip-tag, skip-tag-set with OR between sets and AND inside a set, selects before skips. Depends on: E00.24. Done when: test/sqlite/validate_tags_usage.sh passes against the Loup runner and the unzip files reach their first statement.

- **E00.24** Loup: tests/harness/sqllogictest/inflate.loup. A small RFC 1951/1952 decoder (stored, fixed and dynamic Huffman blocks, CRC-32 check, multi-member), used only by unzip (E00.23). The codec package (ask A8) is wanted by 2027-07, months after the runner. E29.16 removes it. Done when: E00.23 passes without the codec package.

- **E00.25** Upstream: test/helpers/test_config.cpp, test/include/test_config.hpp, test/configs/, scripts/test_config_compare.py. Loup: tests/harness/sqllogictest/config.loup. Read the 42 JSON configs (system.json is enough here): extends and inherit_skip_tests, skip_tests with reasons, settings, on_init, on_load (incl. skip), on_new_connection, on_cleanup, initial_db with {TEST_DIR}/{BASE_TEST_NAME}, force_restart, max_threads, max_test_threads, block_size, checkpoint_wal_size, statically_loaded_extensions, sort_style, skip_error_messages, test_env, select/skip tags, verify_vector, debug_initialize, storage_version, autoloading; the command-line equivalents (--force-storage, --force-reload, ...). Done when: every config loads, and the runs of force_storage.json and peg_parser_strict.json on the reference backend equal unittest --test-config.

- **E00.26** Upstream: test/sqlite/sqllogic_test_logger.cpp, test/sqlite/sqllogic_test_logger.hpp, test/sqlite/termcolor.hpp. Loup: tests/harness/sqllogictest/logger.loup. Upstream-style failure text ('Wrong result in query!', 'Query unexpectedly failed', expected vs actual tables, the SQL and file:line), ANSI colours only on a terminal, CI annotations, summarize_failures, and one machine-readable JSON record per file (status, first failing line, reason, time) for the scoreboard. Done when: a failing file prints the same report as unittest, minus colours, and its JSON record validates.

- **E00.46** Upstream: src/common/crypto/md5.cpp, src/include/duckdb/common/crypto/md5.hpp. Loup: source/common/crypto/md5.loup. Brought forward from E33 (decided 2026-12-19) because the runner's hashed results (E00.17, 43 files) need it in E00, and neither Loup Lite nor loup.crypto has MD5. DuckDB's own MD5Context (not mbedtls): streaming Add, Finish, FinishHex with ToBase16, as used by md5(), md5_number() and md5_number_lower/upper (E18.36). @mode(host.dual), so the interpreted runner and the native engine share it. Depends on: E00.1. Done when: the RFC 1321 vectors and hashes of rendered results recorded from the reference match, interpreted and native.

### E00.s4 · Runner at scale: parallel runs, validation and the scoreboard (2027-01-24 to 2027-02-03)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.27 | Parallel file runner | feature | p1 | wi_0FQTH6DBM39K |
| E00.28 | Runner validation against the reference build | task | p1 | wi_AGHCB0N13X06 |
| E00.29 | Runner self-tests | task | p2 | wi_8K2VJ25VEG4S |
| E00.30 | Compatibility scoreboard in tests/compat | task | p1 | wi_S8HE56DXV5CV |
| E00.31 | Scoreboard over the test-config matrix | task | p2 | wi_SX88BKCMV2FG |
| E00.32 | Runner performance | task | p3 | wi_D8S2Z3GZM56B |
| E00.33 | Runner leak check | task | p3 | wi_JPPBBRRDKEP8 |

- **E00.27** Upstream: scripts/run_tests_one_by_one.py. Loup: tests/harness/run.loup (the one command, no shell wrapper, D12). Run test files in parallel, one process each, with a per-file timeout, memory cap (io.proc start, timeoutMs, memoryLimit; the runner is a script until ask A11 brings io.proc to native programs, E36.39), crash detection (signal, abort, Loup panic), retries off, sharding and resume from a previous run; deterministic ordering of the report. Depends on: E01. Done when: the full suite runs on the reference backend in one command and a crashing or hanging file is reported without stopping the run.

- **E00.28** Loup: tests/harness/backend/reference.loup. No C++ (D12). The reference backend replays outcomes recorded from upstream's own runner (E00.49: copies of the test files in mode output_result, run by the reference build from its own copy of the tree), so it serves every file, named connections, restarts and concurrent loops included, and runs anywhere Loup runs. Compare the runner's verdict per file with the baseline from unittest (E00.8); every difference is a runner bug. The duckdb CLI was studied for this and set aside (no column types, errors not tied to commands; specs/sqllogictest-runner.md section 3). Depends on: E00.8, E00.49. Done when: identical pass/skip/fail lists on every recorded file in the default config.

- **E00.29** Upstream: test/sqlite/select1.test_slow, test/sqlite/select2.test_slow, test/sqlite/select3.test_slow, test/sqlite/select4.test_slow, test/sqlite/tags/. Loup: tests/unit/harness/. Unit tests for the reader, comparisons, loops and conditions; the original sqlite select tests (integer_division on, floats rendered as integers, skipif postgresql semantics) and the tag fixtures as end-to-end checks. Done when: green in CI on the reference backend.

- **E00.30** Loup: tests/compat/, tests/compat/scoreboard.loup. Dated JSON and markdown per run: pass/fail/skip per file and per test/sql/<dir> against the reference baseline, the epic each directory belongs to (specs/epic-breakdown.md), newly passing and newly failing files against the previous run, and the first failure reason grouped by message. Depends on: E00.26, E00.27. Done when: one run is recorded and its summary is posted to the project's coordination channel.

- **E00.31** Upstream: test/configs/. Loup: tests/compat/. Columns for the configs the project targets (default, force_storage, force_restart, latest_storage, block_size_16kB, vector_size_512, peg_parser_strict, verify_vector variants), each against its own reference baseline. Depends on: E00.25. Done when: the matrix is produced nightly by tools/ci.sh.

- **E00.32** Loup: tests/harness/. Measure the runner's own overhead: wall time of the full test/sql sweep on the reference backend against upstream unittest on the same machine and thread count, and the per-file start-up cost. Done when: the sweep is within 1.5x of unittest and per-file overhead is under 50 ms.

- **E00.33** Loup: tests/harness/. The runner process stays flat over a long file (the loop-heavy test/sql/storage/compression files) under tools/leakcheck. Depends on: E35. Done when: no growth per iteration is reported.

### E00.s5 · Code generators for upstream's JSON-specified sources (2027-02-04 to 2027-02-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.34 | Generator framework and freshness check | task | p1 | wi_AYY74SAVCZBY |
| E00.35 | Serialization generator | feature | p1 | wi_JM8BBNHTNVA0 |
| E00.36 | Enum utilities generator | feature | p1 | wi_SG88P164AYZS |
| E00.37 | Function list generator | feature | p1 | wi_4RB5ZCR86D4S |
| E00.38 | Settings generator | feature | p1 | wi_XD80NY4JMZEQ |
| E00.39 | Storage-info, metric and vector-size generators | feature | p2 | wi_MZH8DPPZRZAY |
| E00.40 | Extension entries generator | feature | p2 | wi_BBZ34JE3FGDS |

- **E00.34** Upstream: scripts/python_helpers.py. Loup: tools/codegen/. Loup programs (D12: a generator can be rerun on Helios) that read upstream JSON in place and write Loup modules under source/ with a header naming the JSON source and the generator; deterministic output; a --check mode regenerates into a temp tree and diffs. Upstream's Python generators are read for the behaviour to match, never run. Done when: CI fails on stale generated files.

- **E00.35** Upstream: scripts/generate_serialization.py, src/include/duckdb/storage/serialization/. Loup: tools/codegen/serialization.loup. Emit Serialize and Deserialize for the 18 JSON specs (739 members): field ids, defaults and default-skipping, pointer types, base classes with enum-switched constructors, custom implementations left to hand-written code, and fields gated by a minimum serialization version. Output goes to source/storage/serialization/ (E02.s4). Depends on: E13 (owns the shared files). Done when: generated code for types.json and parsed_expression.json compiles and round-trips against bytes written by the reference.

- **E00.36** Upstream: scripts/generate_enum_util.py, scripts/generate_enums.py, extension/json/include/json_enums.json. Loup: tools/codegen/enum_util.loup. Scan the enum declarations under src/include/duckdb (and the JSON extension's enum JSON) and emit ToString / FromString with upstream's exact string spellings and its alias table. Output: source/common/enum_util.loup (E02.s3). Done when: every enum round-trips and the strings equal the upstream enum_util.cpp.

- **E00.37** Upstream: scripts/generate_functions.py, src/function/scalar/string/functions.json, extension/core_functions/scalar/string/functions.json. Loup: tools/codegen/functions.loup. From the functions.json files under src/function and extension/core_functions: names, aliases, descriptions, examples, categories and the registration list (function_list), so that duckdb_functions() matches. Done when: the generated list has the same entries, in the same order, as upstream function_list.cpp.

- **E00.38** Upstream: scripts/generate_settings.py, scripts/settings_scripts/. Loup: tools/codegen/settings.loup. Setting classes with name, description, type, scope, default, aliases, on-set/on-reset hooks to hand-written code, in upstream order, for duckdb_settings() and SET/RESET (E24). Depends on: E24 (owns the shared files). Done when: the generated table equals upstream settings.hpp and autogenerated_settings.cpp entry by entry.

- **E00.39** Upstream: scripts/generate_storage_info.py, scripts/generate_metric_enums.py, scripts/metrics/, scripts/generate_vector_sizes.py, scripts/generate_storage_version.py. Loup: tools/codegen/storage_info.loup, tools/codegen/metrics.loup. version_map.json to the storage and serialization version tables (versions 64-68, serialization 1-7, the version-name strings); metric_type.json to the MetricType enum, groups and profiling helpers; the incremental selection vector for each supported STANDARD_VECTOR_SIZE. Depends on: E02 (owns the shared files). Done when: tables equal upstream storage_info.cpp and metric_type.cpp.

- **E00.40** Upstream: scripts/generate_extensions_function.py. Loup: tools/codegen/extension_entries.loup. The function, setting, type, copy-function and secret type lists per extension, used for "... is in the X extension" errors and autoloading. With static extensions (D7) the in-tree ones resolve directly; the out-of-tree entries (httpfs, spatial, ...) still drive the error text. Depends on: E24 (owns the shared files). Done when: the generated tables equal upstream extension_entries.hpp.

### E00.s6 · Loup runtime asks (2027-02-15 to 2027-02-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E00.41 | Ask Loup: A1 Arrow-compatible columnar tables in the runtime | task | p1 | wi_Y4AJGFXVYR7H |
| E00.42 | Ask Loup: A2 JSON library in the runtime | task | p1 | wi_SEDTC0BDZW1Z |
| E00.43 | Ask Loup: A3 compression codecs in the runtime | task | p1 | wi_CNE14J0BZD7Q |
| E00.44 | Ask Loup: confirm system.regex is native, freestanding and RE2-compatible | task | p1 | wi_6JDXG29G44AZ |
| E00.45 | Ask Loup: A4 AES-GCM in the runtime | task | p1 | wi_P7FKB6WY6CEF |
| E00.48 | Ask Loup: A5 glibc-identical libm in the runtime | task | p1 | wi_QD0H9THCNH0J |

- **E00.41** Loup: status/loup-asks/A1-runtime-tables.md. File and track ask A1 (specs/loup-runtime.md, filed 2026-12-19 as ak_04XH9802KRNA): a pandas-style table type with an Arrow-compatible layout incl. Utf8View/ListView, dictionary and run-end encodings, raw buffer access, freestanding and native on libOS. Gates E03.s1 and E27. Answered 2026-12-19 (M-16-23): yes, one Arrow-compatible table package shared with loup-sqlite and loup-postgresql, but built by us. The user chose to ask Loup to build it instead (A6, D11), tracked in E36.s2. Done when: the answer is recorded (specs/loup-runtime.md).

- **E00.42** Loup: status/loup-asks/A2-runtime-json.md. File and track ask A2 (ak_NGCBGS0FXJCM): read-only compact document, mutable document, exact numbers, duplicate-key/comment/NaN/UTF-8 options with byte offsets, streaming NDJSON, JSON Pointer. Not only E22 needs it: the core uses yyjson too (StringUtil JSON maps and errors_as_json, the JSON EXPLAIN renderer, GEOMETRY CRS PROJJSON, VARIANT to JSON, the profiler output, Arrow extension types). Answered 2026-12-19 (M-16-23): yes, a document API in system.json, but built by us; asked of Loup instead as A7 (D11), tracked in E36.s4. Done when: the answer is recorded (specs/loup-runtime.md).

- **E00.43** Loup: status/loup-asks/A3-runtime-codecs.md. File and track ask A3 (ak_N49F02WTRCVJ): DEFLATE/zlib/gzip, zstd, LZ4 (block format only), Snappy, Brotli and XXH64; one-shot and streaming, levels, output byte-identical to the reference libraries (zstd 1.5.6, miniz 10.0.3, snappy 1.2.1, brotli 1.1.0). Answered 2026-12-19 (M-16-23): yes, as a codec package that loup-duckdb writes and Loup's lead reviews (spec PR, then one PR per codec); scope corrections posted in the thread. Gates E02.s6, E14, E21, E23, E29. Asked of Loup to build instead as A8 (D11), tracked in E36.s5 to E36.s7. Done when: the answer is recorded (specs/loup-runtime.md).

- **E00.44** Loup: status/loup-asks/. The open question in specs/loup-runtime.md: does system.regex lower natively on libOS and freestanding, does it accept RE2 syntax with RE2 capture semantics, error text and the options DuckDB sets (dot_nl, case-insensitive, longest match)? Gates whether E28 is an adapter or an RE2 port, and the runner's <REGEX>: matching, which uses system.regex directly (E00.14). Done when: answered.

- **E00.45** Loup: status/loup-asks/A4-runtime-aes-gcm.md. Track ask A4 (filed 2026-12-19 as ak_WX649SEZ09JR): AES-128/192/256-GCM (NIST SP 800-38D), one-shot and streaming, AAD, constant-time tag check, native on libOS and freestanding, and confirmation that runtime.entropy() is a CSPRNG; optionally AES-CTR, SHA-256 HMAC and PBKDF2. Gates encrypted database files (E13, E33) and Parquet modular encryption (E23). Answered 2026-12-19: AES-GCM, AES-CTR, HMAC and the DRBGs exist in the loup repository's loup.crypto (Lite 1.36.1 ships only its hash and util parts); the gaps, constant-time AES and streaming AEAD (loup#3479), are ours to build as PRs to loup. MD5 is E00.46; SHA-1 and RSA verification stay E33 work. The gaps and Lite shipping are asked of Loup as A9 (D11), tracked in E36.11. Done when: the answer is recorded (specs/loup-runtime.md).

- **E00.48** Loup: status/loup-asks/A5-runtime-libm.md. File and track ask A5 (decided 2026-12-19): the C math functions DuckDB calls, with results equal bit for bit to glibc on x86-64 and AArch64, native on libOS and freestanding; offer the pure-Loup libm of loup-postgresql as a starting point. Gates E18.24 (and E14 ALP, E19, E32 through it). Done when: accepted with a version, or declined (then E18.65 applies); we ask Loup to build it, not us (D11; follow-up posted 2026-12-20). Acceptance is E36.10.

## E01 Platform layer: one OS interface, host backend now, Helios later

2026-12-28 to 2027-03-26 · `wi_ED6AN3AJY56N`

### E01.s1 · Platform interface and the file-system stack (2026-12-28 to 2027-01-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E01.1 | Design: the source/platform interface | task | p1 | wi_SGD83JT62KZY |
| E01.2 | FileSystem base class and FileHandle | feature | p1 | wi_G55BGMWP12PX |
| E01.3 | Path model | feature | p2 | wi_4X38FGZEQVY4 |
| E01.4 | Host backend: POSIX file operations | feature | p1 | wi_4739Y4T5GZW2 |
| E01.5 | Host backend: directories, listing, glob and canonical paths | feature | p1 | wi_1HE1HW16G7RT |
| E01.6 | VirtualFileSystem: protocol dispatch and compressed files | feature | p1 | wi_QSMAPT84B25T |
| E01.7 | OpenerFileSystem and external-access control | feature | p1 | wi_7D7F7B7W3SG8 |

- **E01.1** Upstream: src/include/duckdb/common/file_system.hpp, src/include/duckdb/common/local_file_system.hpp, src/include/duckdb/common/thread.hpp, src/include/duckdb/common/allocator.hpp. Loup: source/platform/platform.loup, source/platform/host/, source/platform/helios/. One interface for everything upstream takes from the OS (D2): open/read/write/pread/pwrite/truncate/fsync/stat, advisory file locks, directories and listing, memory, threads, mutexes and condition variables, clocks, entropy, environment, working directory, resource limits. Includes the error model: upstream IO Error texts embed strerror() strings, which must stay glibc's exact text on every backend, so the layer carries its own errno-to-message table. Done when: reviewed, and the FileSystem port (E01.2) compiles against it.

- **E01.2** Upstream: src/common/file_system.cpp, src/include/duckdb/common/file_open_flags.hpp, src/include/duckdb/common/file_opener.hpp, src/include/duckdb/common/open_file_info.hpp. Loup: source/common/file_system.loup. The virtual FileSystem API as a Loup class hierarchy: open flags (read, write, create, create-new, append, direct I/O, lock modes, compression, null-if-not-exists), FileHandle read/write/seek/ReadLine, JoinPath, ExtractName/BaseName/Extension, ExpandPath with ~ and the home directory setting, CreateDirectoriesRecursive, HasGlob and Glob dispatch, sub-system registration, IsRemoteFile. The Windows branches (about 180 lines) are dropped. Depends on: E02.s2. Tests: test/sql/copy/csv/csv_home_directory.test. Done when: unit tests cover every helper with upstream's outputs.

- **E01.3** Upstream: src/common/path.cpp, src/include/duckdb/common/path.hpp. Loup: source/common/path.loup. Path parsing into scheme, drive, UNC, segments; normalisation of . and ..; Join and Parent; URI schemes (file://, s3:// kept as opaque prefixes); AddSuffixToPath. Done when: unit tests with upstream's cases pass, including the file:// forms.

- **E01.4** Upstream: src/common/local_file_system.cpp. Loup: source/platform/host/local_file_system.loup. Part 1 of the file (its first 835 lines; the Windows branch, lines 836-1441, is dropped): open with O_CLOEXEC and optional O_DIRECT, read/write loops with pread/pwrite, short-read and EINTR handling, Trim via fallocate punch-hole, Truncate, FileSync (fdatasync / F_FULLFSYNC), stat into FileMetadata, the version tag (mtime and size), IsPrivateFile for secrets (0600), exclusive and shared fcntl locks with the lock-holder message (pid and process name from /proc) and IO Error texts equal to upstream's. Depends on: E01.1. Tests: test/sql/storage/storage_enable_external_access.test, test/sql/attach. Done when: platform unit tests pass and two processes contend for one .duckdb file with the reference's message.

- **E01.5** Upstream: src/common/local_file_system.cpp. Loup: source/platform/host/local_file_system.loup. Part 2 of the file (lines 1443-1844): DirectoryExists, CreateDirectory, recursive RemoveDirectory, MoveFile, ListFiles with the directory flag, Glob with *, ?, [..], ** crawling (only one ** per pattern, symlinks not followed in a crawl), results in sorted order, CanonicalizePath and MakePathAbsolute, IsPipe and FileExists. Depends on: E01.4. Tests: test/sql/copy/csv/glob, test/sql/table_function/read_text_and_blob.test. Done when: these tests produce the reference's file lists in the reference's order.

- **E01.6** Upstream: src/common/virtual_file_system.cpp, src/include/duckdb/common/virtual_file_system.hpp. Loup: source/common/virtual_file_system.loup. Dispatch to the sub-system whose CanHandleFile accepts the path, else the local file system; compression chosen by flag or auto-detected from the extension (.gz, .zst) and wrapped by the compressed file systems (E02.s6); disabled_filesystems; the file-open logging hook; error text for unknown protocols with the extension hint. Tests: test/sql/settings/test_disabled_file_systems.test, test/sql/settings/test_disabled_local_filesystem_metadata.test, test/sql/settings/test_disabled_local_filesystem_secrets.test. Done when: these pass unchanged.

- **E01.7** Upstream: src/common/opener_file_system.cpp, src/include/duckdb/common/opener_file_system.hpp. Loup: source/common/opener_file_system.loup. Every engine file access goes through the opener: enable_external_access, allowed_directories and allowed_paths (prefix rules after canonicalisation), the Permission Error texts, and the client context's file opener supplying settings and the logger. Depends on: E24. Tests: test/sql/settings/allowed_directories.test, test/sql/settings/allowed_paths.test, test/sql/settings/test_external_access_metadata.test, test/sql/settings/test_external_access_secrets.test. Done when: these pass unchanged.

### E01.s2 · Memory, threads, time and environment (2027-01-26 to 2027-02-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E01.8 | Design: memory and the allocator in Loup | task | p1 | wi_HFF77SF1VS6N |
| E01.9 | Allocator | feature | p1 | wi_8AFX6ZM2NB1Q |
| E01.10 | Design: threading model | task | p1 | wi_YYFNTZ4W06RQ |
| E01.11 | Threads, mutexes, condition variables and sleep | feature | p1 | wi_2FRCN386EDN5 |
| E01.12 | Resource limits: cgroups, memory, disk and CPU count | feature | p2 | wi_CKN2NTT9MJWC |
| E01.13 | Clocks, entropy and environment | feature | p2 | wi_7V53YP5B2M89 |
| E01.14 | Stack traces, debug symbols and Windows leftovers | task | p3 | wi_YG9KRKKKVVHF |

- **E01.8** Upstream: src/include/duckdb/common/allocator.hpp, src/include/duckdb/common/enums/memory_tag.hpp. Loup: docs/design/memory.md. DuckDB allocates raw, aligned byte buffers through an Allocator with per-tag accounting (memory_limit is enforced by the buffer manager, E13), while Loup objects are reference counted. Decide how raw buffers are represented (runtime byte buffers with typed views, shared with E03's vector design), who frees them, how allocation failure becomes an Out of Memory Error with upstream's text, and how memory used by Loup objects outside the buffer pool is accounted. Done when: the note is reviewed together with E03.s1.

- **E01.9** Upstream: src/common/allocator/allocator.cpp, src/common/allocator/allocator_standard.cpp, src/common/allocator/allocator_jemalloc.cpp, third_party/jemalloc. Loup: source/platform/allocator.loup. Allocate, reallocate and free raw buffers through the platform layer, with private data for debug tracking; allocator_jemalloc.cpp and third_party/jemalloc are dropped (Loup has its own allocator); the settings allocator_flush_threshold, allocator_bulk_deallocation_flush_threshold and allocator_background_threads keep their values and call the platform's trim/flush hooks, no-ops where the runtime has none. Depends on: E01.8. Tests: test/sql/pragma/test_memory_limit.test, test/sql/settings/block_allocator_memory.test. Done when: these pass and duckdb_memory() reports.

- **E01.10** Upstream: src/include/duckdb/common/thread.hpp, src/include/duckdb/common/mutex.hpp, src/include/duckdb/common/atomic.hpp. Loup: docs/design/threads.md. DuckDB uses std::thread, std::mutex, condition variables, atomics, lock-free queues (third_party/concurrentqueue, replaced in E09) and thread_local state. Decide the Loup equivalents on the libOS lane and freestanding; which objects may be shared between threads under Loup's reference counting; how a worker panic becomes an error of the query; and what Helios must offer (input to E34). Done when: the note is reviewed and a prototype runs N workers on a shared queue.

- **E01.11** Upstream: src/common/thread_util.cpp, src/include/duckdb/common/thread.hpp, src/include/duckdb/common/mutex.hpp, src/include/duckdb/common/atomic.hpp. Loup: source/platform/thread.loup. Thread start and join, thread ids and their string form, mutex, shared (reader-writer) mutex, condition variables with timeout, semaphores for the task scheduler, atomics, SleepMs that wakes up on query interruption (100 ms slices) and SleepMicroSeconds; the threads=1 build behaviour. Depends on: E01.10. Done when: a platform unit test runs N workers with the primitives the scheduler (E09) needs, and test/sql/settings/setting_threads.test passes.

- **E01.12** Upstream: src/common/cgroups.cpp, src/include/duckdb/common/cgroups.hpp, src/common/file_system.cpp. Loup: source/platform/host/resources.loup. cgroup v1 and v2 memory limits and CPU quota, GetAvailableMemory (physical memory or the cgroup limit), GetAvailableDiskSpace, the number of hardware threads; they drive the defaults of memory_limit (80% of available memory) and threads, and the runner's require ram / disk_space. Done when: SELECT current_setting('memory_limit'), current_setting('threads') match the reference on the same host, inside and outside a cgroup.

- **E01.13** Upstream: src/include/duckdb/common/chrono.hpp. Loup: source/platform/time.loup, source/platform/env.loup. Wall clock in microseconds (current_timestamp, transaction start time), a monotonic clock for the profiler and timeouts, the entropy source that seeds RandomEngine and UUID generation, getenv (HOME, TZ, DUCKDB_* variables, the runner's env), the working directory and its change. Depends on: E02 (owns the shared files). Done when: platform unit tests pass and test/sql/function/numeric/test_random.test passes.

- **E01.14** Upstream: src/common/stacktrace.cpp, src/include/duckdb/common/stacktrace.hpp, src/common/symbols.cpp, src/common/windows_util.cpp, src/include/duckdb/common/windows_util.hpp, src/include/duckdb/common/winapi.hpp, src/include/duckdb/common/windows.hpp, src/include/duckdb/common/windows_undefs.hpp, src/include/duckdb/common/dl.hpp. Loup: source/platform/stacktrace.loup. Internal errors carry a Loup backtrace where the runtime offers one (the text is never compared by tests); symbols.cpp exists only for LLDB and is dropped; the Windows files are dropped (no Windows target); dl.hpp is dropped (static extensions, D7). Done when: an internal error prints a backtrace on the host.

### E01.s3 · Tests, measurement and the Helios capability list (2027-02-25 to 2027-03-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E01.15 | Platform unit tests | task | p2 | wi_C11TSP7D66PG |
| E01.16 | File-system behaviour suites pass unchanged | task | p2 | wi_8XBK4Y65TH53 |
| E01.17 | I/O performance against the reference | task | p3 | wi_RQSJ27VXBE3A |
| E01.18 | Native leak check of the platform layer | task | p3 | wi_1QA5JXPKWPSC |
| E01.19 | Helios backend stub and capability matrix | task | p2 | wi_E4BA2WJ99EGM |

- **E01.15** Loup: tests/unit/platform/. Every primitive of the interface, written so the same tests run on the Helios backend later (E34): files (short reads, large offsets, locks between two handles, fsync, truncate), directories and glob ordering, threads and condition variables, clocks and entropy, the errno message table. Done when: green on the host in CI.

- **E01.16** Tests: test/sql/settings/allowed_directories.test, test/sql/settings/allowed_paths.test, test/sql/settings/test_disabled_file_systems.test, test/sql/copy/csv/glob, test/sql/copy/csv/test_copy_gzip.test, test/sql/storage/storage_enable_external_access.test. The SQL files whose behaviour is mostly the platform layer, run as a group so file-system regressions show up apart from the formats. Depends on: E21, E24. Done when: all pass under the Loup runner as on the reference.

- **E01.17** Loup: tools/bench/io. Sequential 1 GiB write and read, 4 KiB random pread over a .duckdb-sized file, and directory listing of 10,000 files, against the reference duckdb CLI doing the same reads and writes through SQL (read_blob, COPY ... TO, glob) on the same disk, no C++ (D12); plus benchmark/csv/read.benchmark end to end. Depends on: E35. Done when: raw I/O is within 1.1x of the reference and the CSV benchmark shows no platform-layer hot spot in a profile.

- **E01.18** Loup: tests/unit/platform/. A million open/read/close cycles, 10,000 thread start/join cycles and a million mutex/condition-variable round trips hold steady memory and file-descriptor counts under tools/leakcheck. Depends on: E35. Done when: no growth is reported.

- **E01.19** Loup: source/platform/helios/, docs/platform-capabilities.md. source/platform/helios compiles with explicit not-implemented stubs; the matrix lists what each primitive needs from Helios (files and locks, threads, clocks, entropy, memory limits). Input to E34. Done when: the matrix is reviewed.

## E02 Common runtime: errors, strings, serializer, hashing, renderers

2027-01-04 to 2027-04-16 · `wi_GKQP07EXJRMQ`

### E02.s1 · Loup design for the C++ foundations, containers and bit utilities (2027-01-04 to 2027-01-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.1 | Design: memory ownership and smart pointers in Loup | task | p1 | wi_8XE9THG9JBYY |
| E02.2 | Design: templates and virtual dispatch in Loup | task | p1 | wi_0DPN61E4MVE9 |
| E02.3 | Standard-library wrappers | feature | p1 | wi_RSTVB2AQXMVY |
| E02.4 | Specialised maps, sets and caches | feature | p2 | wi_ZA1PA91B8CZW |
| E02.5 | Arena containers | feature | p2 | wi_VVQBRNJ4P7GD |
| E02.6 | Numeric limits, casts and bit utilities | feature | p1 | wi_NF7AXF07SHBR |
| E02.7 | Radix key encoding | feature | p1 | wi_AP88PHE1DWC2 |

- **E02.1** Upstream: src/include/duckdb/common/unique_ptr.hpp, src/include/duckdb/common/shared_ptr.hpp, src/include/duckdb/common/shared_ptr_ipp.hpp, src/include/duckdb/common/weak_ptr_ipp.hpp, src/include/duckdb/common/enable_shared_from_this_ipp.hpp, src/include/duckdb/common/compatible_with_ipp.hpp, src/include/duckdb/common/optional_ptr.hpp, src/include/duckdb/common/optionally_owned_ptr.hpp, src/include/duckdb/common/array_ptr.hpp, src/include/duckdb/common/atomic_ptr.hpp, src/include/duckdb/common/memory_safety.hpp, src/include/duckdb/common/helper.hpp. Loup: docs/design/ownership.md, source/common/helper.loup. How unique_ptr, shared_ptr/buffer_ptr, weak_ptr, optional_ptr, reference<T> and raw pointers map onto Loup references and optionals; cycles (catalog entries, parent pointers) and who breaks them; make_uniq/make_shared_ptr and Cast<T>() downcasts; the native pitfalls already known (lists are values, bound casts of fields borrow, raise edges and lent fields). Done when: reviewed, with one worked example each from catalog, planner and execution.

- **E02.2** Upstream: src/include/duckdb/common/type_util.hpp, src/include/duckdb/common/typedefs.hpp, src/include/duckdb/common/likely.hpp, src/include/duckdb/common/enum_class_hash.hpp, src/include/duckdb/common/fast_mem.hpp. Loup: docs/design/templates.md, source/common/fast_mem.loup. DuckDB instantiates templates per physical type (executors, operators, aggregates, casts) and dispatches virtually across class hierarchies. Decide per family: generated typed Loup code (tools/codegen), generic Loup functions with a type switch outside the per-row loop, or class hierarchies; and rules for hot paths (no Result/Option per row, no closures that capture objects, typed lets). fast_mem.hpp (1,221 lines of memcpy/memcmp specialised per size) becomes runtime copy calls. Done when: reviewed, with a measured micro-benchmark of the three options on a 2,048-row add loop.

- **E02.3** Upstream: src/include/duckdb/common/algorithm.hpp, src/include/duckdb/common/array.hpp, src/include/duckdb/common/bitset.hpp, src/include/duckdb/common/deque.hpp, src/include/duckdb/common/list.hpp, src/include/duckdb/common/map.hpp, src/include/duckdb/common/pair.hpp, src/include/duckdb/common/queue.hpp, src/include/duckdb/common/set.hpp, src/include/duckdb/common/stack.hpp, src/include/duckdb/common/string.hpp, src/include/duckdb/common/swap.hpp, src/include/duckdb/common/to_string.hpp, src/include/duckdb/common/unordered_map.hpp, src/include/duckdb/common/unordered_set.hpp, src/include/duckdb/common/fstream.hpp, src/include/duckdb/original/std/, src/include/duckdb/common/shadow_forbidden_functions.hpp. Loup: source/common/. Most become Loup built-ins; what stays is behaviour that leaks to users: the bounds-checked vector and deque that raise an InternalException with upstream's text, and std::to_string/sort stability where output order depends on it. Done when: the mapping table is in docs/conventions.md and the checked containers have unit tests.

- **E02.4** Upstream: src/include/duckdb/common/case_insensitive_map.hpp, src/include/duckdb/common/string_map_set.hpp, src/include/duckdb/common/owning_string_map.hpp, src/include/duckdb/common/insertion_order_preserving_map.hpp, src/include/duckdb/common/fixed_size_map.hpp, src/include/duckdb/common/perfect_map_set.hpp, src/include/duckdb/common/reference_map.hpp, src/include/duckdb/common/index_map.hpp, src/include/duckdb/common/index_vector.hpp, src/include/duckdb/common/lru_cache.hpp, src/include/duckdb/common/named_parameter_map.hpp, src/include/duckdb/common/table_column.hpp, src/include/duckdb/common/column_index.hpp, src/include/duckdb/common/column_index_map.hpp. Loup: source/common/. Case-insensitive keys use ASCII folding like StringUtil::CIHash; insertion order is user-visible (options, struct fields, MAP literals); ColumnIndex carries nested child paths for struct projection pushdown; the LRU cache backs the external file cache. Done when: unit tests per container pass.

- **E02.5** Upstream: src/include/duckdb/common/arena_linked_list.hpp, src/include/duckdb/common/arena_stl_allocator.hpp, src/include/duckdb/common/arena_containers/. Loup: source/common/arena.loup. Linked lists, vectors, maps and pointers whose memory comes from the ArenaAllocator (E13) and is released all at once; in Loup the arena decides lifetime of raw-buffer payloads only. Used by aggregate states, ART and the CSV sniffer. Depends on: E13. Done when: unit tests pass and a 10^7-element arena list holds steady memory after Reset.

- **E02.6** Upstream: src/include/duckdb/common/limits.hpp, src/include/duckdb/common/numeric_utils.hpp, src/include/duckdb/common/bit_utils.hpp, src/include/duckdb/common/bswap.hpp, src/include/duckdb/common/optional_idx.hpp, src/include/duckdb/common/vector_size.hpp, src/include/duckdb/common/platform.hpp, src/common/constants.cpp. Loup: source/common/numeric.loup. NumericLimits for every physical type incl. hugeint; NumericCast and its "Information loss on integer cast" InternalException; count leading/trailing zeros; byte swaps; STANDARD_VECTOR_SIZE as a build parameter (2 to 4096, default 2048) so the vector_size test configs can be built; optional_idx. Loup int arithmetic is checked, so wrapping arithmetic is explicit. Done when: unit tests pass for every type.

- **E02.7** Upstream: src/include/duckdb/common/radix.hpp. Loup: source/common/radix.loup. Byte-comparable encodings of every fixed-width type (sign-bit flip, IEEE float ordering with -0 and NaN normalisation, hugeint, interval), used by ART keys and sort keys; ART keys are persisted, so the encoding is bit-exact with the reference. Done when: unit tests compare encodings with values captured from the reference for edge cases of each type.

### E02.s2 · Errors and strings (2027-01-18 to 2027-02-01)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.8 | Design: C++ exceptions as Loup errors | task | p1 | wi_CNC09CQFK1KP |
| E02.9 | Exception classes and messages | feature | p1 | wi_25R0ZYXQPF88 |
| E02.10 | ErrorData, error positions and errors_as_json | feature | p1 | wi_8XZSYBBMJFQH |
| E02.11 | printf-style message formatting | feature | p1 | wi_V3JCSFBVRM7T |
| E02.12 | StringUtil | feature | p1 | wi_MC1NYN8NGRFZ |
| E02.13 | Did-you-mean suggestions | feature | p2 | wi_FBFEACJBJV37 |
| E02.14 | Identifiers, printing, assertions and small helpers | feature | p2 | wi_DRHPTSDKSPNR |

- **E02.8** Upstream: src/include/duckdb/common/exception.hpp, src/include/duckdb/common/error_data.hpp. Loup: docs/design/errors.md. DuckDB throws typed exceptions everywhere and catches them at the client boundary into ErrorData. Decide the Loup error classes and raise points, how extra info (query position, error subtype) travels, which errors invalidate the transaction or the database (fatal, internal), where catch-and-rethrow is needed (TRY(), try_cast, statement error recovery), and the native raise-edge pitfalls. Done when: reviewed together with the binder's error paths (E07).

- **E02.9** Upstream: src/common/exception.cpp, src/common/exception/binder_exception.cpp, src/common/exception/catalog_exception.cpp, src/common/exception/conversion_exception.cpp, src/common/exception/parser_exception.cpp, src/include/duckdb/common/exception/. Loup: source/common/exception.loup. Every ExceptionType with its message prefix ('Binder Error: ', 'Catalog Error: ', 'Conversion Error: ', ...), ExceptionTypeToString/StringToExceptionType, extra info maps (position, error_subtype, name, candidates), MissingEntry with did-you-mean, OutOfMemory's extended text, InvalidatesTransaction/InvalidatesDatabase, HTTP and transaction exception classes kept for their messages. Depends on: E02.8. Tests: test/sql/error. Done when: every exception constructor has a unit test against the reference text.

- **E02.10** Upstream: src/common/error_data.cpp, src/common/complex_json.cpp, src/include/duckdb/common/complex_json.hpp. Loup: source/common/error_data.loup. Parsing a raised error into type, raw message and extra info; the final message with LINE n: and the caret under the error position; Merge and sanitising; errors_as_json output with the same keys and key order (through E02.12's JSON map writer). Tests: test/sql/settings/errors_as_json.test, test/sql/error/error_position.test. Done when: these pass unchanged.

- **E02.11** Upstream: src/common/exception_format_value.cpp, src/include/duckdb/common/exception_format_value.hpp. Loup: source/common/format.loup. ExceptionFormatValue and StringUtil::Format: %s, %d, %llu, %f, %%, widths and precision with fmt's printf semantics (E32), values of string, integer, double, hugeint and LogicalType; the "%" escaping used in error messages. Depends on: E32. Tests: test/sql/error/escape_percent_sign.test. Done when: unit tests match the reference for each specifier.

- **E02.12** Upstream: src/common/string_util.cpp. Loup: source/common/string_util.loup. Split (plain, with quotes, with parentheses), Join, Trim, Replace, ASCII Upper/Lower/Title, CI compare/hash/find, StartsWith/EndsWith, byte sizes to and from human-readable text ('1.0 GiB', KB vs KiB rules of memory_limit), URL encode/decode, file name helpers, SkipBOM, and the JSON map helpers (ParseJSONMap, ToJSONMap, ToComplexJSONMap, ValidateJSON) that upstream builds on yyjson, here on the runtime JSON library or system.json. Depends on ask A2. Tests: test/sql/settings/setting_exhaustive.test. Done when: unit tests cover every function with the reference's outputs.

- **E02.13** Upstream: src/common/string_util.cpp. Loup: source/common/string_util.loup. TopNStrings with the score threshold, LevenshteinDistance, SimilarityScore, SimilarityRating (Jaro-Winkler, E18's port of third_party/jaro_winkler) and CandidatesMessage with its exact layout ('Did you mean "x"?', the candidate list). Depends on: E18. Tests: test/sql/catalog/did_you_mean.test, test/sql/attach/attach_did_you_mean.test. Done when: these pass unchanged.

- **E02.14** Upstream: src/common/identifier.cpp, src/include/duckdb/common/sql_identifier.hpp, src/common/printer.cpp, src/common/assert.cpp, src/common/bind_helpers.cpp, src/include/duckdb/common/stack_checker.hpp, src/include/duckdb/common/profiler.hpp, src/include/duckdb/common/unicode_bar.hpp, src/include/duckdb/common/type_visitor.hpp, src/include/duckdb/common/extra_operator_info.hpp, src/include/duckdb/common/extension_type_info.hpp, src/include/duckdb/common/primitive_dictionary.hpp. Loup: source/common/. Identifier quoting; Printer to stdout/stderr through the platform layer with terminal detection; D_ASSERT as an InternalException with upstream's text; ParseColumnList and option binding helpers; the expression-depth checker (max_expression_depth error); the bar() glyphs; the type visitor; the primitive dictionary used by the Parquet writer (E23). Tests: test/sql/overflow/expression_tree_depth.test. Done when: unit tests pass and that file passes.

### E02.s3 · Enums and their string forms (2027-02-02 to 2027-02-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.15 | Enum declarations | feature | p1 | wi_3M8B9Y37V5F5 |
| E02.16 | Hand-written enum helpers: plans, expressions and statements | feature | p1 | wi_V9RTWS8ETAPT |
| E02.17 | Hand-written enum helpers: catalog, compression, date parts and HTTP status | feature | p2 | wi_FVFSR9FPX0VE |
| E02.18 | Generated enum utilities and metric types (generated) | feature | p1 | wi_KQM2YBY6XTQG |

- **E02.15** Upstream: src/include/duckdb/common/enums/. Loup: source/common/enums/. About 70 enum headers as Loup enums with upstream's numeric values where they reach disk or the wire (CatalogType, WALType, CompressionType, CheckpointType, ExpressionType, LogicalOperatorType, ...): the serializer writes those numbers. Done when: a generated check compares every enum value with upstream's.

- **E02.16** Upstream: src/common/enums/expression_type.cpp, src/common/enums/logical_operator_type.cpp, src/common/enums/physical_operator_type.cpp, src/common/enums/statement_type.cpp, src/common/enums/relation_type.cpp, src/common/enums/optimizer_type.cpp, src/common/enums/join_type.cpp. Loup: source/common/enums/. The names shown in EXPLAIN, the profiler and errors: logical and physical operator names, ExpressionType and ExpressionClass names, ExpressionType to operator text and the flip/negate of comparisons, statement types and return types with the read/write properties, relation types, optimizer names for disabled_optimizers, join type names and properties (left/right outer, inverse, build-side propagation). Tests: test/sql/settings/setting_disabled_optimizer.test. Done when: unit tests per helper pass and EXPLAIN operator names match the reference.

- **E02.17** Upstream: src/common/enums/catalog_type.cpp, src/common/enums/compression_type.cpp, src/common/enums/date_part_specifier.cpp, src/common/enums/file_compression_type.cpp, src/common/enums/http_status_code.cpp. Loup: source/common/enums/. Catalog type names both ways (duckdb_* views, errors), compression names and the list accepted by force_compression and COMPRESSION options, date part specifiers with all aliases ('yr', 'mins', 'epoch_ms', ...), file compression from name and extension, HTTP status codes and messages (kept for error texts; no HTTP client in scope). Tests: test/sql/function/date/test_extract.test. Done when: unit tests against the reference strings pass.

- **E02.18** Upstream: src/common/enum_util.cpp, src/include/duckdb/common/enum_util.hpp, src/common/enums/metric_type.cpp, src/common/enums/metric_type.json. Loup: source/common/enum_util.loup, source/common/enums/metric_type.loup. Generated, not hand-ported: enum_util.cpp (5,735 lines) comes from E00.s5's enum generator over the enum declarations, and metric_type.cpp from metric_type.json through the metric generator. Depends on: E00.s5. Done when: every enum round-trips through ToString/FromString with upstream's spellings, and metric groups equal upstream's.

### E02.s4 · Serialization (2027-02-17 to 2027-03-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.19 | Serializer and Deserializer front ends | feature | p1 | wi_DTAXVWX5F0X8 |
| E02.20 | Binary format and memory streams | feature | p1 | wi_J7AHMXG36FW2 |
| E02.21 | Design: polymorphic serialization in Loup and the deserialization context | task | p2 | wi_JWCW6TVAJCX8 |
| E02.22 | Generated serialization code (generated) | feature | p1 | wi_YS6FR3HE0HWH |
| E02.23 | FileBuffer and buffered file reader/writer | feature | p1 | wi_ZFJ9FB27JR06 |

- **E02.19** Upstream: src/common/serializer/serializer.cpp, src/include/duckdb/common/serializer/deserializer.hpp, src/include/duckdb/common/serializer/serialization_traits.hpp. Loup: source/common/serializer/. The property-level API the generated code calls: WriteProperty/ReadProperty with defaults and default-value skipping (serialize_default_values), optional and nullable properties, lists, pairs, maps and sets, unique and shared pointers, enums written as numbers or strings, the serialization_compatibility version gate (serialization versions 1-7) and the deserializer errors on unexpected field ids. The C++ trait templates become Loup overloads or generated calls (E02.2). Done when: unit tests round-trip each property kind.

- **E02.20** Upstream: src/common/serializer/binary_serializer.cpp, src/common/serializer/binary_deserializer.cpp, src/common/serializer/memory_stream.cpp, src/include/duckdb/common/serializer/encoding_util.hpp, src/include/duckdb/common/serializer/varint.hpp, src/include/duckdb/common/serializer/read_stream.hpp, src/include/duckdb/common/serializer/write_stream.hpp. Loup: source/common/serializer/. The on-disk encoding of catalog, WAL and plans (D4): u16 field ids, objects ended by 0xFFFF, LEB128 signed and unsigned varints, raw floats and hugeints, strings with a length, nested objects and lists with a count; growable memory streams and the read/write stream interfaces. Tests: test/sql/storage/wal. Done when: bytes equal the reference for a corpus of values and objects.

- **E02.21** Upstream: src/include/duckdb/common/serializer/serialization_data.hpp. Loup: docs/design/serialization.md. How Serialize/Deserialize are written for class hierarchies (a type tag then a switch to the subclass's Deserialize), how the generated code calls hand-written custom parts, and the SerializationData stack (ClientContext, catalog, types, bound parameters) that deserializers read. Depends on: E00.s5. Done when: reviewed and applied to ParsedExpression.

- **E02.22** Upstream: src/storage/serialization/, src/include/duckdb/storage/serialization/. Loup: source/storage/serialization/. Generated from the 18 JSON specs by E00.s5's serialization generator, not hand-ported (4,400 upstream lines); each file lands with the module whose classes it serializes (types and constraints first, then parsed expressions, table refs, query nodes, logical operators, table filters, storage). Depends on: E00.s5, E05, E06, E07. Tests: test/sql/storage/catalog. Done when: catalog and WAL bytes equal the reference's for the same DDL (checked with the E00.s2 oracle).

- **E02.23** Upstream: src/common/file_buffer.cpp, src/common/serializer/buffered_file_reader.cpp, src/common/serializer/buffered_file_writer.cpp. Loup: source/common/file_buffer.loup, source/common/serializer/buffered_file_io.loup. Sector-aligned buffers with the block header (checksum and, for encrypted files, the nonce/tag area), resize and memory-tag accounting; buffered sequential reader and writer with Sync and Truncate, used by the WAL, temporary files and the query log. Depends on: E01. Done when: unit tests pass and the WAL writer (E13) runs on them.

### E02.s5 · Hashing, checksums and random numbers (2027-03-03 to 2027-03-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.24 | Hash functions | feature | p1 | wi_WHHNVX5CASHV |
| E02.25 | Block checksums | feature | p1 | wi_T2VN9WTP9MR1 |
| E02.26 | Random engine (PCG) | feature | p1 | wi_EGR00FYY1WZP |

- **E02.24** Upstream: src/common/types/hash.cpp, src/include/duckdb/common/types/hash.hpp. Loup: source/common/types/hash.loup. Murmur-style 64-bit hashing of every physical type (with -0.0 and NaN normalised for floats), string hashing, CombineHash; hash() is SQL-visible and feeds partitioning, so values are bit-exact. Tests: test/sql/function/generic/hash_func.test. Done when: it passes and hashes of a value corpus equal the reference.

- **E02.25** Upstream: src/common/checksum.cpp, src/include/duckdb/common/checksum.hpp. Loup: source/common/checksum.loup. The 64-bit checksum stored in every block header (D4): the 8-byte multiply-hash loop and the tail hashing. Done when: checksums of blocks read from reference .duckdb files verify.

- **E02.26** Upstream: src/common/random_engine.cpp, src/include/duckdb/common/random_engine.hpp, third_party/pcg. Loup: source/common/random_engine.loup, source/lib/pcg/pcg32.loup. pcg32 ported (third_party/pcg is small and replaced by Loup code); seeding from entropy or setseed(); NextRandom, NextRandomInteger ranges; per-thread engines; random(), uuid(), gen_random_uuid() and SAMPLE ... REPEATABLE produce the reference's sequence for the same seed. Depends on: E01. Tests: test/sql/function/numeric/test_random.test, test/sql/function/numeric/set_seed_for_sample.test. Done when: these pass unchanged.

### E02.s6 · Compressed and pipe file systems (2027-03-18 to 2027-04-01)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.27 | Compressed file system framework | feature | p2 | wi_7ZSCAPD07WDP |
| E02.28 | Gzip file system | feature | p2 | wi_6VMT5QNFPKJ1 |
| E02.29 | Pipe file system | feature | p2 | wi_CV9WKYFSQ13X |
| E02.30 | If ask A8 is declined: DEFLATE and gzip in source/lib/deflate | feature | p3 | wi_2NJYV62VR4RB |

- **E02.27** Upstream: src/common/compressed_file_system.cpp, src/include/duckdb/common/compressed_file_system.hpp. Loup: source/common/compressed_file_system.loup. A stream wrapper over a FileHandle with a codec interface (read buffer, write buffer, flush), Reset-based seeking for re-reads, the file-size estimate, and the errors for seeking backwards in a pipe. Depends on: E01. Done when: unit tests with an identity codec pass.

- **E02.28** Upstream: src/common/gzip_file_system.cpp. Loup: source/common/gzip_file_system.loup. Gzip header parsing (FEXTRA, FNAME, FCOMMENT, FHCRC flags), multi-member streams, writing with the reference's header bytes, and the error texts ('Input is not a GZIP stream'), on the runtime DEFLATE codec instead of miniz. Depends on ask A3. Depends on: E29. Tests: test/sql/copy/csv/test_copy_gzip.test, test/sql/copy/csv/test_lineitem_gz.test, test/sql/copy/csv/test_bgzf_read.test. Done when: these pass and gzip output is byte-identical to the reference's.

- **E02.29** Upstream: src/common/pipe_file_system.cpp. Loup: source/common/pipe_file_system.loup. Reading and writing pipes and /dev/stdin, /dev/stdout (COPY ... TO '/dev/stdout'), no seeking, size unknown. Depends on: E01. Done when: the shell's stdin/stdout tests (E25) pass.

- **E02.30** Upstream: third_party/miniz. Loup: source/lib/deflate/. Inflate and deflate with the zlib and gzip containers, CRC-32 and Adler-32, multi-member gzip, byte-compatible with miniz at the levels DuckDB uses. Done when: E02.28's tests pass without the runtime codec.

### E02.s7 · Renderers, progress bar and encryption hooks (2027-04-02 to 2027-04-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E02.31 | Render tree and renderer selection | feature | p1 | wi_JTSSH20ZWAQ8 |
| E02.32 | Text tree renderer (EXPLAIN boxes) | feature | p1 | wi_J7Z1MAPQFRNW |
| E02.33 | JSON, HTML, Graphviz, YAML and Mermaid renderers | feature | p2 | wi_ZKWBW0JH44DZ |
| E02.34 | Box renderer: layout of query results | feature | p1 | wi_51X733Q36AKS |
| E02.35 | Box renderer: nested values, pretty printing and highlighting | feature | p2 | wi_N2P4SB20RV35 |
| E02.36 | Progress bar | feature | p2 | wi_MCATAW8V4CPM |
| E02.37 | Unit tests for the common runtime | task | p2 | wi_RH8FWXFS3N39 |
| E02.38 | test/sql/error passes unchanged | task | p1 | wi_XGBMQ8C0MAVG |
| E02.39 | EXPLAIN text and progress-bar suites pass unchanged | task | p2 | wi_50ERR5Q1EFYT |
| E02.40 | Performance: hashing and error paths against the reference | task | p3 | wi_F1S5QRNMD3WG |
| E02.41 | Native leak check of error and rendering paths | task | p3 | wi_QVMM861X7PZA |

- **E02.31** Upstream: src/common/render_tree.cpp, src/common/tree_renderer.cpp, src/common/tree_renderer/tree_renderer.cpp. Loup: source/common/render_tree.loup. Build the RenderTree from logical plans, physical plans and profiler nodes (names, extra info key/value pairs, estimated cardinality), and choose the renderer from explain_output and FORMAT. Depends on: E07, E09. Done when: unit tests over hand-built plans pass.

- **E02.32** Upstream: src/common/tree_renderer/text_tree_renderer.cpp. Loup: source/common/tree_renderer/text_tree_renderer.loup. The box-drawing layout: node width 29, maximum extra lines, text splitting and truncation by display width (UTF-8 widths from E30), centring, the ─ │ ┌ ┐ └ ┘ glyphs, and the wide-tree folding. Depends on: E30. Tests: test/sql/explain. Done when: EXPLAIN output is byte-identical to the reference's on test/sql/explain and on TPC-H query plans.

- **E02.33** Upstream: src/common/tree_renderer/json_tree_renderer.cpp, src/common/tree_renderer/html_tree_renderer.cpp, src/common/tree_renderer/graphviz_tree_renderer.cpp, src/common/tree_renderer/yaml_tree_renderer.cpp, src/common/tree_renderer/mermaid_tree_renderer.cpp. Loup: source/common/tree_renderer/. EXPLAIN (FORMAT json|html|graphviz|yaml|mermaid) and the profiler outputs, with upstream's key order and escaping; the JSON renderer uses yyjson upstream, here the runtime JSON writer. Depends on ask A2. Tests: test/sql/explain/test_explain.test. Done when: each format is byte-identical on that file and on a TPC-H plan.

- **E02.34** Upstream: src/common/box_renderer.cpp. Loup: source/common/box_renderer.loup. Lines 1-1000 and 2022-2325 of the file: the duckbox layout used by the shell, Relation::Print and result ToString: column widths within max_width, truncation of rows (top and bottom halves) and columns, value truncation by display width, alignment by type, NULL rendering, thousands separators and large-number summaries ('1.2 million'), the footer ('N rows (M shown)', column counts). Depends on: E30. Done when: the shell's duckbox tests (E25) pass for flat types.

- **E02.35** Upstream: src/common/box_renderer.cpp. Loup: source/common/box_renderer.loup. Lines 1000-2020 of the file: the small JSON-like parser over rendered LIST/STRUCT/MAP values, multi-line pretty printing of nested values within the column width, and syntax highlighting of nested values and NULLs. Depends on: E02.34. Done when: the shell's nested-value rendering tests (E25) pass.

- **E02.36** Upstream: src/common/progress_bar/progress_bar.cpp, src/common/progress_bar/terminal_progress_bar_display.cpp, src/common/progress_bar/unscented_kalman_filter.cpp, src/include/duckdb/common/progress_bar/progress_bar_display.hpp. Loup: source/common/progress_bar/. Progress from operator estimates, wait time before showing, the terminal display (percentage, bar glyphs, ETA) and the unscented Kalman filter for the ETA. Depends on: E09. Tests: test/sql/progress_bar. Done when: it passes and the shell shows the bar as the reference does.

- **E02.37** Loup: tests/unit/common/. Serializer round trips and byte fixtures, StringUtil, Format, radix encodings, hash and checksum vectors and PCG sequences captured from the reference, enum string round trips, renderer fixtures. Done when: green in CI.

- **E02.38** Tests: test/sql/error. 15 files: error positions, missing types, escaping, try expressions, qualified-column errors; most also need the binder (E07). Depends on: E07, E18. Done when: all 15 pass under the Loup runner as on the reference baseline.

- **E02.39** Tests: test/sql/explain, test/sql/progress_bar. 6 + 1 files; the EXPLAIN plans themselves come from E07-E09, the rendering from this epic. Depends on: E08, E09. Done when: all pass under the Loup runner.

- **E02.40** Loup: tools/bench. benchmark/micro/aggregate/simple_group.benchmark (hash-dominated) and benchmark/micro/optimizer/throwing_filter_pushdown.benchmark (an expression that may raise, on 5M rows) against the reference build. Depends on: E35. Done when: both are within 2x of the reference.

- **E02.41** Loup: tests/unit/common/. A million failing statements (raise, ErrorData, message formatting) and 100,000 EXPLAIN and box renders hold steady memory under tools/leakcheck. Depends on: E35. Done when: no growth is reported.

## E03 Core types and vectors

2027-01-11 to 2027-05-14 · `wi_N3TVH3PPWTAK`

### E03.s1 · Design: vectors and chunks over runtime tables (ask A1) (2027-01-11 to 2027-01-27)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.1 | Design: Vector, DataChunk and vector buffers over runtime tables | task | p1 | wi_98NZHDESKDE8 |
| E03.2 | Design: physical values and typed buffer access in Loup | task | p1 | wi_9SAX96XRSPFN |
| E03.3 | Columnar adapter in source/lib (pre-A1) | feature | p1 | wi_A7Z3YN69XQKV |
| E03.4 | Switch the adapter to Loup runtime tables | feature | p2 | wi_75V3K90AXVB7 |
| E03.5 | If ask A6 is declined: own Arrow-layout column buffers | feature | p3 | wi_Y385W5ZN8WXA |

- **E03.1** Upstream: src/include/duckdb/common/types/vector.hpp, src/include/duckdb/common/types/vector_buffer.hpp, src/include/duckdb/common/types/data_chunk.hpp, src/include/duckdb/common/types/arrow_string_view_type.hpp, src/include/duckdb/common/types/arrow_aux_data.hpp. Loup: docs/design/vectors.md. Map each DuckDB vector form onto the A1 table layout (specs/loup-runtime.md): flat fixed-width = primitive array, validity words = Arrow bitmap, string_t = Utf8View/BinaryView except that a long string holds a pointer where Arrow holds buffer index and offset (decide: keep pointers internally and convert at the boundary, or adopt index+offset and adapt StringVector, FSST and the row layout of E04), list_entry_t = LargeListView, struct = child arrays, dictionary = selection vector over a child, constant and sequence vectors stay DuckDB-only. Also: who owns a buffer (VectorBuffer reference counting vs runtime column ownership), zero-copy slicing, mutation of a shared buffer, the 2,048-row chunk and capacity growth, and what crosses to E27 without copies. Depends on ask A1. Depends on: E27 (owns the shared files). Done when: the note is reviewed with the Loup answer to A1 and with E04's and E13's needs.

- **E03.2** Upstream: src/include/duckdb/common/types.hpp, src/include/duckdb/common/types/datetime.hpp, src/include/duckdb/common/types/string_type.hpp, src/include/duckdb/common/hugeint.hpp, src/include/duckdb/common/uhugeint.hpp. Loup: docs/design/values.md. How int8 to int64, unsigned types, hugeint/uhugeint (two 64-bit halves), float32/float64, date_t, dtime_t, timestamp_t, interval_t and the 16-byte string_t live in Loup; reading and writing them in raw buffers by offset (typed views, little-endian, unaligned), with Loup's checked int arithmetic and the float32 widening pitfall; how hot loops avoid per-value objects. Measured on a 2,048-row typed read/write loop. Done when: reviewed and the micro-benchmark is recorded.

- **E03.3** Loup: source/lib/columnar/. The small interface the vector code is written against while A1 is open (CLAUDE.md: runtime first, adapter meanwhile): typed fixed-width buffers, validity bitmaps, string-view buffers with an overflow heap, list-view offsets and sizes, child arrays, slicing and reference counting, with a pure-Loup implementation in the Arrow layout. Depends on: E03.1, E03.2. Done when: unit tests pass natively and interpreted, and E03.s5 builds on it.

- **E03.4** Loup: source/lib/columnar/. When A1 lands, back the adapter with the runtime table type: a runtime column becomes a flat, string or list vector without copying where the layouts agree, and a DataChunk becomes a runtime table batch; conversion only where the design (E03.1) says so (long strings, constant and dictionary vectors). Depends on ask A1. Done when: the E03 unit tests and the types sweeps pass on the runtime backend with no copies on the agreed paths (checked by allocation counters).

- **E03.5** Loup: source/lib/columnar/. Keep the pure-Loup adapter implementation as the permanent one, with the Arrow-compatible layout from specs/loup-runtime.md, so E27 can still convert to Arrow cheaply. Done when: the E03 sweeps pass without the runtime table type and the adapter has no TODOs left.

### E03.s2 · Logical types (2027-01-28 to 2027-02-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.6 | LogicalType core | feature | p1 | wi_ASSCB4DKNX8N |
| E03.7 | Type combination and implicit-cast targets | feature | p1 | wi_15Y3S9KGY8VY |
| E03.8 | Extra type info and nested type accessors | feature | p1 | wi_15CTX1N9A7J9 |
| E03.9 | Type and value maps and small type helpers | feature | p2 | wi_7ED1A4S3DVD8 |

- **E03.6** Upstream: src/common/types.cpp, src/include/duckdb/common/types.hpp. Loup: source/common/types.loup. Lines 1-830 of the file: LogicalTypeId and PhysicalType with the mapping between them, GetTypeIdSize, ToString of every type (DECIMAL(18,3), STRUCT("a" INTEGER), INTEGER[3], MAP(...), UNION, ENUM, aliases, type modifiers), type hashing and equality, IsNumeric/IsIntegral/IsSigned/IsValid/IsTemplated, decimal properties, TransformStringToLogicalType. Tests: test/sql/types/type, test/sql/types/alias. Done when: these pass and typeof() of every type equals the reference.

- **E03.7** Upstream: src/common/types.cpp. Loup: source/common/types.loup. Lines 830-1420 of the file: MaxLogicalType and ForceMaxLogicalType (UNION ALL, CASE, IN lists, list literals), combining numeric, decimal, string-literal and integer-literal types, nested combination, the type scores, ApproxEqual, and LogicalType serialization. Depends on: E03.6. Tests: test/sql/types/test_typeof.test, test/sql/types/nested/list/list_aggregates.test. Done when: unit tests over every type pair match the reference's result types.

- **E03.8** Upstream: src/common/types.cpp, src/common/extra_type_info.cpp, src/include/duckdb/common/extra_type_info.hpp, src/include/duckdb/common/extra_type_info/, src/common/types/type_manager.cpp. Loup: source/common/extra_type_info.loup. Lines 1420-2078 of types.cpp: DECIMAL, string collation, LIST, STRUCT, MAP, UNION, ARRAY, ENUM (dictionary of 8, 16 or 32-bit codes), aggregate-state, ANY, integer-literal, template, VARIANT, GEOMETRY (CRS) and unbound types; ExtraTypeInfo equality and serialization (on disk), and the type manager that binds user types. Tests: test/sql/types/enum, test/sql/types/null. Done when: these pass unchanged.

- **E03.9** Upstream: src/include/duckdb/common/types/type_map.hpp, src/include/duckdb/common/types/value_map.hpp, src/include/duckdb/common/types/null_value.hpp, src/include/duckdb/common/types/double_na_equal.hpp, src/include/duckdb/common/types/sel_cache.hpp, src/include/duckdb/common/types/constraint_conflict_info.hpp. Loup: source/common/types/. Hash maps keyed by LogicalType and Value, NULL sentinels per physical type (NullValue), NaN-equal float comparison, the selection-vector cache used when slicing dictionaries, and ConflictInfo (used by E16's ON CONFLICT). Done when: unit tests pass.

### E03.s3 · Values (2027-02-15 to 2027-03-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.10 | Value construction | feature | p1 | wi_KZ7AVKCB4WEF |
| E03.11 | Value access, ToString, comparison and serialization | feature | p1 | wi_JPKQ35RDMTDS |

- **E03.10** Upstream: src/common/types/value.cpp, src/include/duckdb/common/types/value.hpp. Loup: source/common/types/value.loup. Lines 1-1165 of the file: the Value class with its type and null flag, typed constructors for every type, Minimum/Maximum/Infinity values, DECIMAL with width and scale checks, STRUCT, MAP (duplicate and NULL key errors), LIST, ARRAY, UNION, BLOB, BIT, BIGNUM, GEOMETRY, TYPE and INTERVAL values, CreateValue overloads. Done when: unit tests construct every type with the reference's errors.

- **E03.11** Upstream: src/common/types/value.cpp, src/common/value_operations/comparison_operations.cpp, src/include/duckdb/common/value_operations/value_operations.hpp. Loup: source/common/types/value.loup. Lines 1165-2444 of the file: GetValue/GetValueUnsafe per type, the typed accessors (IntegerValue::Get, StructValue::GetChildren, ...), ToString and ToSQLString (used by EXPLAIN, constraints and the catalog), equality and ordering with NULLs and NaN, DefaultCastAs/TryCastAs through the cast system (E18), and Value serialization (on disk in the catalog and WAL). Depends on: E03.10, E18. Done when: unit tests over a value corpus match the reference, including serialized bytes.

### E03.s4 · Scalar types (2027-03-05 to 2027-03-21)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.12 | HUGEINT | feature | p1 | wi_NF07TG8K9B5S |
| E03.13 | UHUGEINT and DECIMAL | feature | p1 | wi_ZBMPM6JSRKYJ |
| E03.14 | DATE and TIME | feature | p1 | wi_PJR4P2VGE9PK |
| E03.15 | TIMESTAMP and INTERVAL | feature | p1 | wi_9DB5FF8N2Y5M |
| E03.16 | string_t, String and the string heap | feature | p1 | wi_T7D0R1JBQ8VJ |
| E03.17 | BLOB and UUID | feature | p1 | wi_8P1WWD8Y1Z6H |
| E03.18 | BIT | feature | p2 | wi_RS5SY8J2X9J2 |
| E03.19 | BIGNUM | feature | p2 | wi_XWDEED7J32AG |
| E03.20 | Text formatting helpers for numbers, decimals, dates and times | feature | p1 | wi_GRRDG0HBHH8A |

- **E03.12** Upstream: src/common/types/hugeint.cpp, src/include/duckdb/common/types/hugeint.hpp. Loup: source/common/types/hugeint.loup. 128-bit signed arithmetic with overflow detection (add, sub, mul, divmod, negate, shifts, bitwise), conversion to and from every numeric type with exact rounding to and from double, ToString, the power-of-ten tables used by DECIMAL. Tests: test/sql/types/hugeint. Done when: these pass and unit tests cover the INT128 edges.

- **E03.13** Upstream: src/common/types/uhugeint.cpp, src/include/duckdb/common/types/uhugeint.hpp, src/common/types/decimal.cpp, src/include/duckdb/common/types/decimal.hpp. Loup: source/common/types/uhugeint.loup, source/common/types/decimal.loup. 128-bit unsigned arithmetic and conversions; DECIMAL ToString for the four storage widths (int16, int32, int64, hugeint) with scale, the width limits (18 and 38) and their errors. Tests: test/sql/types/uhugeint, test/sql/types/decimal. Done when: these pass unchanged.

- **E03.14** Upstream: src/common/types/date.cpp, src/common/types/time.cpp, src/include/duckdb/common/types/date.hpp, src/include/duckdb/common/types/time.hpp, src/include/duckdb/common/types/datetime.hpp, src/include/duckdb/common/types/date_lookup_cache.hpp. Loup: source/common/types/date.loup, source/common/types/time.loup. Days since epoch, the proleptic Gregorian conversions and their year cache, ISO parsing with BC/AD, special values (infinity, -infinity, epoch), the exact text of conversion errors, ISO week/year helpers; TIME, TIME_NS and TIME WITH TIME ZONE (dtime_tz_t packs micros and offset into 64 bits, on disk). Tests: test/sql/types/date, test/sql/types/time. Done when: these pass unchanged.

- **E03.15** Upstream: src/common/types/timestamp.cpp, src/common/types/interval.cpp, src/include/duckdb/common/types/timestamp.hpp, src/include/duckdb/common/types/interval.hpp. Loup: source/common/types/timestamp.loup, source/common/types/interval.loup. TIMESTAMP in microseconds plus the _S, _MS and _NS variants with their overflow errors, parsing with optional offsets and time zone names (handed to ICU, E31), formatting, infinities, current time from the platform layer; INTERVAL parsing of every unit spelling, normalisation (30-day months, 24-hour days) for comparison and hashing, ToString, arithmetic with dates and timestamps. Depends on: E01. Tests: test/sql/types/timestamp, test/sql/types/interval. Done when: these pass unchanged.

- **E03.16** Upstream: src/common/types/string_type.cpp, src/common/types/string_heap.cpp, src/include/duckdb/common/types/string_type.hpp, src/include/duckdb/common/types/string.hpp, src/include/duckdb/common/types/string_heap.hpp. Loup: source/common/types/string_type.loup. The 16-byte string_t (length, 4-byte prefix, 12 bytes inline, else a reference into a heap), prefix comparison, the arena-backed StringHeap, UTF-8 verification on insert, and DuckDB's own String class (renamed: String is a Loup built-in). Depends on: E03.1. Tests: test/sql/types/string. Done when: it passes and unit tests cover inline/out-of-line boundaries.

- **E03.17** Upstream: src/common/types/blob.cpp, src/common/types/uuid.cpp, src/include/duckdb/common/types/blob.hpp, src/include/duckdb/common/types/uuid.hpp. Loup: source/common/types/blob.loup, source/common/types/uuid.loup. BLOB text form with \x escapes and its parser and errors, base64 to and from; UUID parse (with and without dashes, braces) and format, stored as hugeint with the top bit flipped for ordering, v4 and v7 generation. Tests: test/sql/types/blob, test/sql/types/uuid. Done when: these pass unchanged.

- **E03.18** Upstream: src/common/types/bit.cpp, src/include/duckdb/common/types/bit.hpp. Loup: source/common/types/bit.loup. BITSTRING layout (padding byte then bits), parsing and printing, conversions to and from integers and blobs, bitwise and/or/xor/not/shift, bit_count, get/set bit, and the errors for mismatched lengths. Tests: test/sql/types/bit. Done when: these pass unchanged.

- **E03.19** Upstream: src/common/types/bignum.cpp, src/common/bignum.cpp, src/include/duckdb/common/types/bignum.hpp, src/include/duckdb/common/bignum.hpp. Loup: source/common/types/bignum.loup. The arbitrary-precision integer format (3-byte header with sign and length, big-endian magnitude bytes, inverted for negatives so bytes compare in order), to and from VARCHAR, double, hugeint and integers, addition for SUM. Tests: test/sql/types/bignum. Done when: these pass unchanged.

- **E03.20** Upstream: src/common/types/cast_helpers.cpp, src/include/duckdb/common/types/cast_helpers.hpp. Loup: source/common/types/cast_helpers.loup. The digit-pair tables and writers behind every VARCHAR cast and result rendering: signed/unsigned integer and hugeint/uhugeint formatting, DECIMAL with scale and leading zero, DATE with BC suffix and years beyond 9999, TIME with trimmed microseconds and nanoseconds, TIME WITH TIME ZONE offsets, INTERVAL text. Shared with E04's cast operators. Tests: test/sql/cast. Done when: unit tests match the reference text for the edges of each type.

### E03.s5 · Vectors and chunks (2027-03-22 to 2027-04-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.21 | ValidityMask and SelectionVector | feature | p1 | wi_8P91PEPZFJW1 |
| E03.22 | Vector buffers and the vector cache | feature | p1 | wi_2K707DPREJED |
| E03.23 | Vector core: flat, constant, dictionary and sequence | feature | p1 | wi_GBQSY47MGC8Y |
| E03.24 | Vector GetValue, SetValue and ToString | feature | p1 | wi_R4XVDWBFJBN4 |
| E03.25 | String, FSST, flat and constant vector helpers | feature | p1 | wi_NTD77KYYXPR4 |
| E03.26 | Nested vectors: LIST, ARRAY, STRUCT, MAP and UNION | feature | p1 | wi_1BZQJHAGTPFR |
| E03.27 | Vector serialization | feature | p1 | wi_XAEM8GPGZGSD |
| E03.28 | Vector verification and debug vector modes | feature | p2 | wi_6RMG3F08EQTP |
| E03.29 | DataChunk | feature | p1 | wi_XYC7H5C0JEWG |
| E03.30 | List segments for list-building aggregates | feature | p2 | wi_563667BY06BE |

- **E03.21** Upstream: src/common/types/validity_mask.cpp, src/common/types/selection_vector.cpp, src/include/duckdb/common/types/validity_mask.hpp, src/include/duckdb/common/types/selection_vector.hpp. Loup: source/common/types/validity_mask.loup, source/common/types/selection_vector.loup. 64-bit validity words (bit set = valid, the Arrow bits), lazy allocation, Slice/Copy/Combine, entry-wise loops that skip all-valid words; selection vectors with shared buffers, Slice and the incremental vector. Depends on: E03.3. Done when: unit tests pass, including the vector_size 512 build.

- **E03.22** Upstream: src/common/types/vector_buffer.cpp, src/common/types/vector_cache.cpp, src/common/types/vector_constants.cpp, src/include/duckdb/common/types/vector_cache.hpp. Loup: source/common/types/vector_buffer.loup. Standard, dictionary, string (with heap), FSST string, struct, list (capacity and growth), array and managed (buffer-manager pinned) buffers on the columnar adapter; the per-type VectorCache that DataChunk reuses between chunks. Depends on: E03.3. Done when: unit tests pass and a reused cache allocates nothing on the second chunk.

- **E03.23** Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 1-440 and 955-1275 of the file: construction, Reference, Reinterpret, Slice by offset and by selection (dictionary creation and selection merging with SelCache), reusable dictionaries, Initialize and Resize, Flatten of every vector type, ToUnifiedFormat and RecursiveToUnifiedFormat, Sequence. Depends on: E03.21, E03.22. Tests: test/sql/vector_types. Done when: unit tests cover each vector type transition.

- **E03.24** Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 440-955 of the file: SetValue and GetValue for every type through every vector form (incl. nested and enums), ToString and allocation-size reporting. Depends on: E03.23, E03.11. Done when: unit tests round-trip the test_all_types() values through each vector form.

- **E03.25** Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 2003-2390 of the file: FlatVector and ConstantVector null handling and ConstantVector::Reference, the zero selection vector, StringVector AddString/AddStringOrBlob/EmptyString and heap references between vectors, FSSTVector compressed strings with the decoder from E14. Depends on: E03.23, E14. Done when: unit tests pass and FSST-compressed storage scans decompress.

- **E03.26** Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 2390-2905 of the file: ListVector Reserve/Append/PushBack/consecutive child lists, ArrayVector fixed-size children, StructVector entries, MapVector keys/values and CheckMapValidity (duplicate and NULL keys with their errors), UnionVector tags and members with CheckUnionValidity. Depends on: E03.23. Tests: test/sql/types/list, test/sql/types/struct, test/sql/types/map, test/sql/types/union. Done when: unit tests pass for each accessor.

- **E03.27** Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 1275-1580 of the file: Serialize and Deserialize of a vector (validity, fixed-width data, strings, nested children, compressed serialization flag), used by the WAL, constant segments and plan serialization: bytes equal the reference's. Depends on: E03.23, E02.s4. Done when: WAL bytes for appends of every type equal the reference's (E00.s2).

- **E03.28** Upstream: src/common/types/vector.cpp, src/function/table/system/test_vector_types.cpp. Loup: source/common/types/vector.loup, source/function/table/system/test_vector_types.loup. Lines 1580-2003 of the file: Vector::Verify (UTF-8, maps, unions, variants, list offsets), the debug transforms to dictionary and nested shuffling used by the verify_vector test configs, and the test_vector_types() table function that emits each type in every vector form. Tests: test/sql/vector_types. Done when: test/sql/vector_types passes and the verify_vector configs run.

- **E03.29** Upstream: src/common/types/data_chunk.cpp. Loup: source/common/types/data_chunk.loup. Initialize from types and a cache, Reset, Reference, Move, Copy (with selection), Split and Fuse, Append, Flatten, Slice, Hash, ToUnifiedFormat, Serialize/Deserialize, Verify, ToString; capacity STANDARD_VECTOR_SIZE. Depends on: E03.23. Done when: unit tests pass and a DataChunk converts to and from a runtime table batch through the adapter.

- **E03.30** Upstream: src/common/types/list_segment.cpp, src/include/duckdb/common/types/list_segment.hpp. Loup: source/common/types/list_segment.loup. Linked segments of growing capacity per type (primitive, string, list, array, struct) that the LIST() aggregate and friends append to, then BuildListVector. Depends on: E03.26, E02.s1. Tests: test/sql/aggregate/aggregates/test_list_aggregate_function.test_slow. Done when: it passes with E19's list aggregate.

### E03.s6 · GEOMETRY and VARIANT (2027-04-09 to 2027-04-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.31 | GEOMETRY: WKB and WKT | feature | p2 | wi_0NTM8X50Z60Z |
| E03.32 | GEOMETRY: shredded (vectorized) storage form | feature | p2 | wi_NP89JHT9WAQV |
| E03.33 | GEOMETRY: legacy spatial-extension format | feature | p3 | wi_W9087C2W789Z |
| E03.34 | GEOMETRY coordinate reference systems | feature | p2 | wi_MZFF6BC38CAZ |
| E03.35 | VARIANT values and vectors | feature | p2 | wi_GG7BKTD074C6 |

- **E03.31** Upstream: src/common/types/geometry.cpp, src/include/duckdb/common/types/geometry.hpp. Loup: source/common/types/geometry.loup. Lines 1-1270 of the file: the GEOMETRY value is WKB; blob readers and writers with byte-order handling, WKT parsing (incl. Z, M, ZM and EMPTY) and printing with upstream's number formatting, WKB validation and normalisation (FromBinary strict and lax), geometry type, vertex type and extent computation. Tests: test/sql/types/geo. Done when: WKT round trips equal the reference's text for the geo test corpus.

- **E03.32** Upstream: src/common/types/geometry.cpp. Loup: source/common/types/geometry.loup. Lines 1270-2374 of the file: conversion between WKB and the shredded STRUCT/LIST layouts per geometry type (points, linestrings, polygons, multi-geometries) used by storage and Parquet geometry columns. Depends on: E03.31, E03.26. Done when: shredding round-trips the corpus bit for bit.

- **E03.33** Upstream: src/common/types/geometry.cpp. Loup: source/common/types/geometry.loup. Lines 2374-2924 of the file: reading and writing the spatial extension's older in-memory geometry format (header, bounding box as floats rounded outward) for compatibility casts. Depends on: E03.31. Done when: unit tests with blobs produced by the reference pass.

- **E03.34** Upstream: src/common/types/geometry_crs.cpp, src/include/duckdb/common/types/geometry_crs.hpp. Loup: source/common/types/geometry_crs.loup. WKT2:2019 parsing, PROJJSON parsing (yyjson upstream, here the runtime JSON library), AUTH:CODE, identifying a CRS, its serialization in the type info, and the CRS manager that resolves names through duckdb_coordinate_systems (E06). Depends on ask A2. Depends on: E06. Tests: test/sql/types/geo/geometry_crs.test. Done when: it passes unchanged.

- **E03.35** Upstream: src/common/types/variant/variant.cpp, src/common/types/variant/variant_value.cpp, src/common/types/variant/variant_value_convert.cpp, src/include/duckdb/common/types/variant.hpp, src/include/duckdb/common/types/variant_value.hpp, src/include/duckdb/common/types/variant_visitor.hpp. Loup: source/common/types/variant/. The VARIANT physical layout (keys, children, values, typed data as nested lists in a struct), the unified reader, VariantValue trees built from values and written to VARIANT vectors with key deduplication, conversion to Value and to JSON (yyjson upstream, the runtime JSON writer here). Depends on ask A2. Tests: test/sql/types/variant. Done when: unit tests round-trip values through VARIANT and the variant casts (E18) build on it.

### E03.s7 · Tests and measurement (2027-04-27 to 2027-05-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E03.36 | Unit tests for types and vectors | task | p2 | wi_EB537EDZMNNV |
| E03.37 | test_all_types() parity | task | p2 | wi_TDKNH56ZAWTT |
| E03.38 | Numeric type suites pass unchanged | task | p1 | wi_8SEHYNXKA089 |
| E03.39 | Temporal type suites pass unchanged | task | p1 | wi_JWQPHKH2E0ZJ |
| E03.40 | String, blob, bit, UUID and bignum suites pass unchanged | task | p1 | wi_2KXE3NGCTSEP |
| E03.41 | Nested type suites pass unchanged | task | p1 | wi_6W12N4ZD7EP7 |
| E03.42 | Enum, NULL, alias and type-level suites pass unchanged | task | p1 | wi_KZRAEBZNEGX4 |
| E03.43 | GEOMETRY and VARIANT suites pass unchanged | task | p2 | wi_JQV1DMWKAYWY |
| E03.44 | Performance: type conversions against the reference | task | p3 | wi_98FKMYWV6QMC |
| E03.45 | Native leak check of vectors and chunks | task | p3 | wi_VC1DFB6Z95K8 |

- **E03.36** Loup: tests/unit/types/. Value round trips per type, hugeint/uhugeint/decimal edges, date and timestamp conversions at the range limits, vector-form transitions, validity and selection operations, serialization byte fixtures captured from the reference. Done when: green in CI, also in the vector_size 512 build.

- **E03.37** Upstream: src/function/table/system/test_all_types.cpp. Loup: source/function/table/system/test_all_types.loup. The table function with the min, max and NULL row of every type (and the use_large_enum and use_large_bignum options); it seeds many suites. Tests: test/sql/types/test_all_types.test_slow. Done when: SELECT * FROM test_all_types() renders identically to the reference, row for row.

- **E03.38** Tests: test/sql/types/numeric, test/sql/types/float, test/sql/types/decimal, test/sql/types/hugeint, test/sql/types/uhugeint, test/sql/types/unsigned, test/sql/overflow. 78 files plus 7 overflow files; casts and arithmetic come from E04 and E18, float printing from E32. Depends on: E04, E18, E32. Done when: all pass under the Loup runner as on the reference baseline.

- **E03.39** Tests: test/sql/types/date, test/sql/types/time, test/sql/types/timestamp, test/sql/types/interval, test/sql/types/test_date_cast.test. 42 + 1 files. Depends on: E18, E31. Done when: all pass under the Loup runner as on the reference baseline.

- **E03.40** Tests: test/sql/types/string, test/sql/types/blob, test/sql/types/bit, test/sql/types/uuid, test/sql/types/bignum. 33 files. Depends on: E18. Done when: all pass under the Loup runner as on the reference baseline.

- **E03.41** Tests: test/sql/types/list, test/sql/types/struct, test/sql/types/map, test/sql/types/union, test/sql/types/nested, test/sql/vector_types. 203 + 2 files; many also need storage (E13), unnest (E20) and list functions (E18). Depends on: E13, E18, E20. Done when: all pass under the Loup runner as on the reference baseline.

- **E03.42** Tests: test/sql/types/enum, test/sql/types/null, test/sql/types/alias, test/sql/types/type, test/sql/types/test_null_type.test, test/sql/types/test_typeof.test, test/sql/types/test_user_type_errors_18452.test. 36 + 3 files. Depends on: E06. Done when: all pass under the Loup runner as on the reference baseline.

- **E03.43** Tests: test/sql/types/geo, test/sql/types/variant. 28 + 8 files; the variant_vector test config too. Depends on: E13, E18. Done when: all pass under the Loup runner as on the reference baseline, also under test/configs/variant_vector.json.

- **E03.44** Loup: tools/bench. benchmark/micro/cast/cast_int_string.benchmark, benchmark/micro/cast/cast_string_int.benchmark, benchmark/micro/cast/cast_date_string.benchmark, benchmark/micro/cast/cast_timestamp_string.benchmark, benchmark/micro/cast/cast_hugeint_string.benchmark, benchmark/micro/cast/cast_string_hugeint.benchmark, benchmark/micro/nulls/null_addition.benchmark, benchmark/micro/list/list_value.benchmark: they exercise vector access, validity and per-type conversion. Depends on: E35. Done when: each is within 2x of the reference build on the same machine and thread count.

- **E03.45** Loup: tests/unit/types/. 10^6 chunks created, sliced, dictionary-wrapped, flattened and reset through a VectorCache, with strings and nested types, hold steady memory under tools/leakcheck. Depends on: E35. Done when: no growth is reported.

## E04 Vectorized kernels and row layout

2027-02-15 to 2027-06-11 · `wi_KVTXC71KE7DN`

### E04.s1 · Kernel design and executors (2027-02-15 to 2027-03-05)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.1 | Design: C++ template kernels as Loup code | task | p1 | wi_TVYN0ZJA8MS1 |
| E04.2 | Design: kernels over runtime-table columns (ask A1) | task | p1 | wi_0MZVWEVZ2T1F |
| E04.3 | Unary and generic executors | feature | p1 | wi_8QJESBF89WWA |
| E04.4 | Binary, ternary, senary and septenary executors | feature | p1 | wi_XRG8C9QVDM11 |
| E04.5 | Aggregate executor | feature | p1 | wi_WFQ918ZWJQGH |
| E04.6 | Comparison, boolean and NULL vector operations | feature | p1 | wi_N6VV442JAZWX |
| E04.7 | DISTINCT FROM and nested-type comparisons | feature | p1 | wi_1M1724X5TH98 |
| E04.8 | Vector hashing | feature | p1 | wi_K1R8YPN7MXDY |
| E04.9 | Vector copy, sequences, storage conversion and the cast entry point | feature | p1 | wi_X6S3W7FZB7RN |

- **E04.1** Upstream: src/include/duckdb/common/vector_operations/. Loup: source/common/vector_operations/. Upstream instantiates every executor (UnaryExecutor<INPUT, RESULT, OP>, BinaryExecutor, the operator structs AddOperator, TryCast, Equals ...) once per physical type, so the hot loops are monomorphic. Decide how that maps to Loup: generic functions, per-physical-type code emitted by a generator (E00), or hand-written specialisations for the fixed-width types; prototype UnaryExecutor and BinaryExecutor::Select both ways and measure interpreted (host.dual) and native cost per row. Also fix the error-reporting convention for TRY kernels (no exceptions in the loop, error collected into a CastParameters-like struct). Depends on: E00, E03. Tests: test/sql/vector_types. Done when: the chosen scheme is written in the module header of source/common/vector_operations/unary_executor.loup and a native build of the prototype adds two INTEGER vectors of 2048 rows within 2x of the reference.

- **E04.2** Upstream: src/include/duckdb/common/vector_operations/. Loup: source/common/vector_operations/. Kernels read inputs through UnifiedVectorFormat (data pointer, selection vector, validity words) and write flat results. Fix how that view is taken over E03 vectors that are views of runtime column buffers (ask A1): no per-row bounds checks in the native loop, validity read as 64-bit words, string_t read in place, and how a kernel writes into a result column without reallocating. Depends on ask A1. Depends on: E03. Tests: test/sql/vector_types. Done when: E04.3 and E04.4 are written against this view and no kernel copies its input.

- **E04.3** Upstream: src/include/duckdb/common/vector_operations/unary_executor.hpp, src/include/duckdb/common/vector_operations/generic_executor.hpp, src/include/duckdb/common/vector_operations/general_cast.hpp. Loup: source/common/vector_operations/unary_executor.loup, source/common/vector_operations/generic_executor.loup. Flat, constant and dictionary inputs, with and without selection vector; the operator wrappers (standard, with-validity, generic with data pointer); adds_nulls handling; the struct-based GenericExecutor used by nested-type functions. Depends on: E03. Tests: test/sql/vector_types/struct_vector_types.test_slow, test/sql/vector_types/list_vector_types.test_slow. Done when: unit tests in tests/unit/vector_operations cover each input vector type with and without NULLs and selection vectors, and the two vector_types tests pass once E18 functions run on it.

- **E04.4** Upstream: src/include/duckdb/common/vector_operations/binary_executor.hpp, src/include/duckdb/common/vector_operations/ternary_executor.hpp, src/include/duckdb/common/vector_operations/senary_executor.hpp, src/include/duckdb/common/vector_operations/septenary_executor.hpp. Loup: source/common/vector_operations/binary_executor.loup (and siblings). Execute and ExecuteWithNulls over constant/flat/generic combinations, and Select producing true_sel and false_sel with the exact counts and order upstream gives (filters and joins depend on the order). Depends on: E03. Tests: test/sql/function/operator/test_comparison.test, test/sql/conjunction/or_comparison.test. Done when: unit tests cover every left/right vector-type combination for Execute and Select.

- **E04.5** Upstream: src/include/duckdb/common/vector_operations/aggregate_executor.hpp. Loup: source/common/vector_operations/aggregate_executor.loup. Unary and binary scatter/simple update, the constant-input shortcut (ConstantOperation with a count), Combine, Finalize, Destroy and the windowed entry points the aggregate functions (E19) and window (E12) use. Depends on: E03. Tests: test/sql/aggregate/aggregates/test_sum.test, test/sql/aggregate/aggregates/test_avg.test. Done when: sum/count/min/max of E19 are written on it and those tests pass.

- **E04.6** Upstream: src/common/vector_operations/comparison_operators.cpp, src/common/vector_operations/boolean_operators.cpp, src/common/vector_operations/null_operations.cpp, src/common/vector_operations/numeric_inplace_operators.cpp, src/include/duckdb/common/vector_operations/vector_operations.hpp, src/include/duckdb/common/operator/comparison_operators.hpp. Loup: source/common/vector_operations/comparison_operators.loup (and siblings). Comparison operator structs with the special cases (floats: NaN equal to NaN and greater than everything, intervals normalised before comparing, string_t prefix fast path), three-valued AND/OR/NOT, IS [NOT] NULL, AddInPlace. Depends on: E03. Tests: test/sql/function/operator/test_comparison.test, test/sql/function/operator/test_conjunction.test, test/sql/conjunction, test/sql/types/interval/test_interval_comparison.test, test/sql/types/float/nan_aggregate.test. Done when: those tests pass unchanged.

- **E04.7** Upstream: src/common/vector_operations/is_distinct_from.cpp. Loup: source/common/vector_operations/is_distinct_from.loup. IS [NOT] DISTINCT FROM and the Distinct*/NullsFirst comparisons for every type, including the positional comparison of STRUCT, LIST and ARRAY values (PositionComparator: definite then final pass, recursion over children with selection vectors). Ordering of nested values must equal the reference exactly (ORDER BY, min/max of lists use it). Depends on: E03. Tests: test/sql/types/struct/struct_comparison.test, test/sql/types/struct/unnamed_struct_comparison.test, test/sql/types/list/list_comparison.test, test/sql/types/list/list_comparison.test_slow, test/sql/join/inner/test_join_is_distinct.test, test/sql/aggregate/distinct/distinct_on_nulls.test. Done when: those tests pass unchanged.

- **E04.8** Upstream: src/common/vector_operations/vector_hash.cpp. Loup: source/common/vector_operations/vector_hash.loup. Hash and CombineHash for every physical type, nested types hashed element by element, NULL hash constant, constant/dictionary shortcuts. Values must be bit-identical with the reference: hash() is SQL-visible and radix partitioning (E04.24) takes partitions from these bits, which decides spill order. Depends on: E03. Tests: test/sql/function/generic/hash_func.test. Done when: hash_func.test passes and a unit test compares 10,000 hashes per type with values taken from the reference build (E00).

- **E04.9** Upstream: src/common/vector_operations/vector_copy.cpp, src/common/vector_operations/generators.cpp, src/common/vector_operations/vector_storage.cpp, src/common/vector_operations/vector_cast.cpp. Loup: source/common/vector_operations/vector_copy.loup (and siblings). VectorOperations::Copy with source/target offsets for nested vectors (list offsets rebased, validity copied bit-exactly), GenerateSequence, Write/ReadFromStorage, and TryCast/Cast entry points that call the cast function set (E18). Depends on: E03. Tests: test/sql/vector_types. Done when: unit tests copy every vector type with offsets and selection vectors and compare values.

### E04.s2 · Scalar operators: casts and checked arithmetic (2027-03-06 to 2027-03-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.10 | Numeric-to-numeric casts | feature | p1 | wi_DFAEKMX5YSHJ |
| E04.11 | String-to-number parsing casts | feature | p1 | wi_AMZFC4VFXWTP |
| E04.12 | Decimal casts | feature | p1 | wi_CVTZP4FV5VAE |
| E04.13 | Temporal, UUID, blob, bit and geometry scalar casts | feature | p1 | wi_SHSZSC8V4YRN |
| E04.14 | Values to VARCHAR | feature | p1 | wi_FNDF7GJVNE51 |
| E04.15 | Checked arithmetic operators | feature | p1 | wi_8GFYA6AJ1TGT |

- **E04.10** Upstream: src/include/duckdb/common/operator/numeric_cast.hpp, src/common/operator/cast_operators.cpp, src/include/duckdb/common/operator/cast_operators.hpp. Loup: source/common/operator/numeric_cast.loup, source/common/operator/cast_operators.loup. The bool, int8..int64, uint8..uint64, hugeint, uhugeint, float and double TryCast matrix (first third of cast_operators.cpp). Out-of-range errors carry the reference text ("Type INT64 with value 3000000000 can't be cast because the value is out of range for the destination type INT32"); float to integer rounds half away from zero; NaN and infinity rejected. Depends on: E03. Tests: test/sql/cast/float_integer_cast.test, test/sql/cast/double_float_cast.test, test/sql/cast/test_boolean_cast.test, test/sql/cast/boolean_autocast.test, test/sql/types/hugeint, test/sql/types/uhugeint, test/sql/types/unsigned. Done when: those tests pass unchanged.

- **E04.11** Upstream: src/include/duckdb/common/operator/integer_cast_operator.hpp, src/include/duckdb/common/operator/double_cast_operator.hpp, src/common/operator/cast_operators.cpp. Loup: source/common/operator/integer_cast_operator.loup, source/common/operator/double_cast_operator.loup. VARCHAR to integer types and hugeint (sign, whitespace, exponents, decimal points rounded away, underscores between digits, 0x/0b prefixes), and VARCHAR to float/double through the number parser of E32. Error text for invalid input identical ("Could not convert string 'x' to INT32"). Depends on: E03, E32. Tests: test/sql/cast/string_to_integer_decimal_cast.test, test/sql/cast/string_to_integer_exponent_cast.test, test/sql/cast/test_exponent_in_cast.test, test/sql/cast/test_try_cast.test, test/sql/cast/test_string_cast.test. Done when: those tests pass unchanged.

- **E04.12** Upstream: src/include/duckdb/common/operator/decimal_cast_operators.hpp, src/common/operator/cast_operators.cpp. Loup: source/common/operator/decimal_cast_operators.loup. Decimal to and from every numeric type and VARCHAR (the decimal sections of cast_operators.cpp): width and scale overflow errors, rounding half away from zero when scale drops, the exact power-of-ten tables, and decimal to double that rounds like the reference (divide, not multiply by the inverse). Depends on: E03. Tests: test/sql/cast/decimal_cast.test, test/sql/cast/decimal_float_cast.test, test/sql/cast/decimal_integer_cast.test, test/sql/cast/float_decimal_cast.test, test/sql/types/decimal. Done when: those tests pass unchanged.

- **E04.13** Upstream: src/common/operator/cast_operators.cpp. Loup: source/common/operator/cast_operators.loup. The remaining sections of cast_operators.cpp: date/time/time_ns/timetz/timestamp (s, ms, us, ns, tz) to each other and from VARCHAR (through E03 date/time parsers), interval, blob and bit to/from VARCHAR, UUID to/from VARCHAR and BLOB, pointer and geometry casts. The single upstream file (2,976 lines) is split over E04.10 to E04.13 by section; this item finishes it. Depends on: E03. Tests: test/sql/cast/timestamp_casts.test, test/sql/cast/timestamp_date_cast.test, test/sql/cast/test_bit_cast.test, test/sql/cast/test_string_binary_cast.test, test/sql/types/test_date_cast.test, test/sql/types/uuid. Done when: those tests pass unchanged.

- **E04.14** Upstream: src/common/operator/string_cast.cpp, src/common/operator/convert_to_string.cpp, src/include/duckdb/common/operator/string_cast.hpp, src/include/duckdb/common/operator/convert_to_string.hpp. Loup: source/common/operator/string_cast.loup. StringCast for every scalar type: integers, hugeint, floats (shortest round-trip text from E32), decimals at their scale, dates and timestamps (BC years, infinity), intervals, blobs (\xAA escapes), bits, UUIDs. Every result printed by the test suite goes through it, byte for byte. Depends on: E03, E32. Tests: test/sql/cast/test_string_cast.test, test/sql/types/float, test/sql/types/interval, test/sql/types/blob. Done when: those tests pass unchanged.

- **E04.15** Upstream: src/include/duckdb/common/operator/add.hpp, src/include/duckdb/common/operator/subtract.hpp, src/include/duckdb/common/operator/multiply.hpp, src/include/duckdb/common/operator/numeric_binary_operators.hpp, src/include/duckdb/common/operator/abs.hpp, src/include/duckdb/common/operator/negate.hpp, src/include/duckdb/common/operator/constant_operators.hpp, src/include/duckdb/common/operator/aggregate_operators.hpp, src/include/duckdb/common/operator/interpolate.hpp. Loup: source/common/operator/add.loup (and siblings). TryAdd/TrySubtract/TryMultiply for every integer width with the reference overflow text ("Overflow in addition of INT32 (2147483647 + 1)!"), hugeint/uhugeint, date/time/interval arithmetic, decimal add with width checks, abs/negate overflow. Loup integer arithmetic is checked: use explicit wrapping/overflow primitives, never rely on a trap. The function registrations (arithmetic.cpp) are E18. Depends on: E03, E18. Tests: test/sql/overflow, test/sql/function/operator/test_arithmetic.test, test/sql/function/operator/test_arithmetic_sqllogic.test, test/sql/function/operator/test_division_overflow.test, test/sql/function/operator/test_date_arithmetic.test. Done when: those tests pass unchanged.

### E04.s3 · Row layout: TupleDataCollection (2027-03-26 to 2027-04-13)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.16 | Design: row format, heap pointers and pinning in Loup | task | p1 | wi_TMW9FA81W4QE |
| E04.17 | TupleDataLayout, states, segments and iterator | feature | p1 | wi_9E42SW988YTP |
| E04.18 | TupleDataAllocator | feature | p1 | wi_QRG7FTNA72FB |
| E04.19 | TupleDataCollection: append, scan, combine | feature | p1 | wi_M1NP2K4H9EZF |
| E04.20 | Scatter and gather: fixed-size, strings and sort keys | feature | p1 | wi_TW2JEVKR7VT0 |
| E04.21 | Scatter and gather: nested types within collections | feature | p1 | wi_X1TDNKW8WQ3X |
| E04.22 | RowMatcher and row aggregate operations | feature | p1 | wi_9HM55ASBTBMJ |
| E04.23 | Block iterator over row blocks | feature | p2 | wi_KVZWES4X22AB |
| E04.24 | PartitionedTupleData and radix partitioning | feature | p1 | wi_GNT4Y0GHT808 |

- **E04.16** Upstream: src/include/duckdb/common/types/row/. Loup: source/common/types/row/. Rows are bytes in buffer-managed blocks: fixed-size part with validity bytes, column values, aggregate states and a heap pointer; strings and nested values live in heap blocks and rows store raw pointers that are recomputed when a heap block is pinned at a new address (RecomputeHeapPointers). Decide the Loup representation (byte buffers from the buffer manager, typed loads/stores at offsets, pointers as addresses or as block/offset pairs), alignment, and who owns pins, so that spilling and reloading work. Depends on: E01, E13. Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. Done when: the representation is fixed in the module header of tuple_data_layout.loup and E04.17 to E04.24 follow it.

- **E04.17** Upstream: src/common/types/row/tuple_data_layout.cpp, src/include/duckdb/common/types/row/tuple_data_states.hpp, src/common/types/row/tuple_data_segment.cpp, src/common/types/row/tuple_data_iterator.cpp. Loup: source/common/types/row/tuple_data_layout.loup (and siblings). Column offsets and widths, validity bytes, aggregate state offsets, all-constant/heap flags, sort-key layouts (SortKeyType); chunk parts, segments and the chunk iterator. Depends on: E03. Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. Done when: unit tests in tests/unit/row check offsets for every type mix against the reference layout.

- **E04.18** Upstream: src/common/types/row/tuple_data_allocator.cpp. Loup: source/common/types/row/tuple_data_allocator.loup. Row and heap blocks through the buffer manager, Build/BuildChunkPart (how many rows fit, heap overflow into new blocks), pin properties (keep everything pinned, unpin after done, destroy after done), heap-pointer recomputation, handle release, partition index tagging. Depends on: E13. Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. Done when: unit tests append past several blocks with large strings, unpin, re-pin elsewhere and read back.

- **E04.19** Upstream: src/common/types/row/tuple_data_collection.cpp. Loup: source/common/types/row/tuple_data_collection.loup. Append from DataChunks and unified formats, chunk states, cached cast vectors, Combine, Reset, parallel and sequential scans, Seek/FetchChunk, CopyRows and the Verify routines. Depends on: E03, E13. Tests: test/sql/aggregate/group/test_group_by.test. Done when: unit tests round-trip every LogicalType through append and scan.

- **E04.20** Upstream: src/common/types/row/tuple_data_scatter_gather.cpp. Loup: source/common/types/row/tuple_data_scatter_gather.loup. Heap size computation for strings, Scatter/Gather for fixed-size types and VARCHAR (inline strings stay inline, long strings copied to the heap), validity initialisation, sort-key scatter and gather (the first half of the file). Depends on: E03. Tests: test/sql/join/inner/test_join_types.test_slow. Done when: unit tests scatter and gather every fixed-size type and strings across block boundaries.

- **E04.21** Upstream: src/common/types/row/tuple_data_scatter_gather.cpp. Loup: source/common/types/row/tuple_data_scatter_gather.loup. STRUCT, LIST, ARRAY and MAP rows: within-collection heap sizes, list/array scatter with child validity, structs nested in lists, collection-in-collection, the cast-to-array gathers. The upstream file is one unit of 1,966 lines split over E04.20 and this item. Depends on: E03. Tests: test/sql/types/nested/list, test/sql/types/nested/array, test/sql/types/nested/map. Done when: grouping and joining on nested keys of those tests give reference results.

- **E04.22** Upstream: src/common/row_operations/row_matcher.cpp, src/common/row_operations/row_aggregate.cpp, src/include/duckdb/common/row_operations/row_operations.hpp. Loup: source/common/row_operations/row_matcher.loup, source/common/row_operations/row_aggregate.loup. Row-against-vector key matching for every comparison (equal, not distinct, ordering for range joins) including nested types through VectorOperations, with no-match selection output; initialise, update, combine, finalize and destroy aggregate states stored in rows. Depends on: E03. Tests: test/sql/join/inner/test_join_is_distinct.test, test/sql/aggregate/distinct/test_distinct.test. Done when: unit tests compare RowMatcher with E04.6/E04.7 results on random data of every type.

- **E04.23** Upstream: src/include/duckdb/common/types/row/block_iterator.hpp. Loup: source/common/types/row/block_iterator.loup. Random-access iterator over in-memory and external (spilled) row blocks used by the sorted-run merger (E12) and the piecewise merge and ASOF joins (E11). Depends on: E13. Tests: test/sql/join/asof/test_asof_join.test. Done when: E12 sorted runs iterate with it.

- **E04.24** Upstream: src/common/types/row/partitioned_tuple_data.cpp, src/common/radix_partitioning.cpp. Loup: source/common/types/row/partitioned_tuple_data.loup, source/common/radix_partitioning.loup. Radix bits taken from the hash (E04.8) in the same bit positions as upstream, partition selection vectors, the fixed-size partition map, Repartition to more bits, RadixPartitionedColumnData and RadixPartitionedTupleData. Depends on: E03, E13. Tests: test/sql/aggregate/group/test_group_by_large_string.test. Done when: hash aggregate (E10) and hash join (E11) partition with it and unit tests check that repartitioning keeps every row.

### E04.s4 · Columnar collections (2027-04-14 to 2027-05-03)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.25 | ColumnDataAllocator, segments and scan states | feature | p1 | wi_PC8BY99C34HM |
| E04.26 | ColumnDataCollection | feature | p1 | wi_J9FQFMESZ22C |
| E04.27 | ColumnDataConsumer, PartitionedColumnData and BatchedDataCollection | feature | p1 | wi_3PTA1RVB97M3 |
| E04.28 | ColumnDataCollection as a runtime table (ask A1) | task | p2 | wi_8Z9CC43Y91HB |
| E04.29 | If ask A6 is declined: kernels and collections over E03 buffers | task | p3 | wi_DRCJSP3K371D |

- **E04.25** Upstream: src/common/types/column/column_data_allocator.cpp, src/common/types/column/column_data_collection_segment.cpp, src/include/duckdb/common/types/column/column_data_scan_states.hpp, src/include/duckdb/common/types/column/column_data_collection_iterators.hpp. Loup: source/common/types/column/column_data_allocator.loup (and siblings). Buffer-manager, in-memory and arena allocators, block metadata, string pointer swizzling and unswizzling, vector metadata chains per column, scan states and chunk/row iterators. Depends on: E03, E13. Tests: test/sql/settings/block_allocator_memory.test. Done when: unit tests append and scan through each allocator type.

- **E04.26** Upstream: src/common/types/column/column_data_collection.cpp. Loup: source/common/types/column/column_data_collection.loup. Append with per-type copy functions (nested types, strings into the heap), scans (parallel, with column projection), Combine, FetchChunk, ResultEquals, Serialize/Deserialize, ToString. Used for materialised results, CTEs, window buffers and the sqllogictest runner itself. Depends on: E02, E03. Tests: test/sql/cte/materialized/materialized_cte_prepared.test. Done when: materialised query results (E24) are stored in it and unit tests round-trip every type.

- **E04.27** Upstream: src/common/types/column/column_data_consumer.cpp, src/common/types/column/partitioned_column_data.cpp, src/common/types/batched_data_collection.cpp. Loup: source/common/types/column/column_data_consumer.loup (and siblings). Consuming scans that free blocks as they go (used by hash join probe side), hash/radix partitioned columnar buffers (partitioned COPY, E21), batch-indexed collections for order-preserving inserts and batched results. Depends on: E03, E13. Tests: test/sql/copy/partitioned/hive_partitioned_write.test, test/sql/insert/insert_non_order_preserving.test_slow. Done when: E11 and E21 use them.

- **E04.28** Upstream: src/include/duckdb/common/types/column/. Loup: source/common/types/column/runtime_table.loup. Expose a ColumnDataCollection as a Loup runtime table and build one from a runtime table without copying the columns whose layouts agree (fixed-width, validity, Utf8View strings). This is what E27 returns as a query result. Depends on ask A1. Depends on: E03, E27. Tests: test/sql/types/test_all_types.test_slow. Done when: every type of test_all_types round-trips through a runtime table.

- **E04.29** Upstream: src/include/duckdb/common/types/column/. Loup: source/common/vector_operations/, source/common/types/column/. Write the unified-format view of E04.2 over the vector buffers E03 then owns (source/lib fallback of E03), and drop E04.28. Depends on: E03. Tests: test/sql/vector_types. Done when: E04.3 to E04.9 pass their tests on E03 buffers.

### E04.s5 · Sort primitives and sort keys (2027-05-04 to 2027-05-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.30 | pdqsort in Loup (replaces third_party/pdqsort) | feature | p2 | wi_WW9XGN3YYRYS |
| E04.31 | ska_sort radix sort in Loup (replaces third_party/ska_sort) | feature | p2 | wi_2DC010M0ZQ2H |
| E04.32 | vergesort in Loup (replaces third_party/vergesort) | feature | p2 | wi_B0V187NG6HGF |
| E04.33 | Sort key types for the row format | feature | p1 | wi_ZYG0DRCNVYR0 |
| E04.34 | create_sort_key encoding and decoding | feature | p1 | wi_4WZZDRDRD140 |

- **E04.30** Upstream: third_party/pdqsort/. Loup: source/lib/pdqsort/pdqsort.loup. pdqsort_branchless as used by src/common/sort/sorted_run_merger.cpp: same partitioning scheme, insertion sort threshold and pattern-defeating shuffles, so that equal keys end in the same order as in the reference. Depends on: E03. Tests: test/sql/order/test_order_by.test. Done when: a property test sorts random arrays identically to the C++ original (fixtures from the reference build) and E12 uses it.

- **E04.31** Upstream: third_party/ska_sort/. Loup: source/lib/ska_sort/ska_sort.loup. In-place MSD radix sort over fixed-size sort keys with the key-extraction callback sorted_run.cpp passes (byte width, skippable bytes, interruption check) and its fallback to comparison sort for small ranges. Depends on: E03. Tests: test/sql/order/test_order_large.test, test/sql/order/order_parallel_many_ties.test_slow. Done when: E12 sorted runs use it and the order of equal keys matches the reference fixtures.

- **E04.32** Upstream: third_party/vergesort/. Loup: source/lib/vergesort/vergesort.loup. Run detection over presorted input with the quicksort/insertion-sort fallbacks of detail/, as used by sorted_run.cpp and sorted_run_merger.cpp. Depends on: E03. Tests: test/sql/order/test_order_by.test. Done when: E12 uses it and the reference fixtures sort identically.

- **E04.33** Upstream: src/include/duckdb/common/sorting/sort_key.hpp, src/include/duckdb/common/sorting/sort_projection_column.hpp. Loup: source/common/sorting/sort_key.loup. Fixed-size sort keys (8, 16, 24 and 32 bytes) and variable-size keys with payload pointers, their comparison and the SortKeyType dispatch used by TupleData sort-key scatter (E04.20) and sorted runs (E12). Depends on: E03. Tests: test/sql/order/test_order_by.test. Done when: unit tests order random keys of each type like memcmp on the reference bytes.

- **E04.34** Upstream: src/function/scalar/create_sort_key.cpp. Loup: source/function/scalar/create_sort_key.loup. Byte-comparable keys for every type (DESC inverts bytes, NULLS FIRST/LAST marker bytes, strings with escaping and terminator, nested types with list delimiters), the decoder back to values, and the create_sort_key() SQL function; used by sort, window, list_sort and arg_min/arg_max(N). Keys must be byte-identical to the reference (they are SQL-visible as BLOBs). Depends on: E03, E18. Tests: test/sql/function/blob/create_sort_key.test. Done when: create_sort_key.test passes unchanged.

### E04.s6 · Unit tests, sweeps and performance (2027-05-23 to 2027-06-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E04.35 | Unit tests: executors and vector operations | task | p1 | wi_342DJJ99KESD |
| E04.36 | Unit tests: row and column collections | task | p1 | wi_YVX5A12BNWFN |
| E04.37 | Sweep: kernel-level suites pass unchanged | task | p1 | wi_RZCG5FBNBQEM |
| E04.38 | Performance: kernels against the reference | task | p2 | wi_9HK2MWFEF8SV |
| E04.39 | Performance and leak check: row and column collections | task | p2 | wi_TTMF0SZQBSN1 |

- **E04.35** Upstream: src/include/duckdb/common/vector_operations/. Loup: tests/unit/vector_operations/. Each executor and vector operation over flat, constant, dictionary and sequence inputs, with and without selection vectors and NULLs, and every TRY path; run interpreted and native. Depends on: E00. Tests: test/sql/vector_types. Done when: tests/unit/vector_operations passes on both lanes.

- **E04.36** Upstream: src/include/duckdb/common/types/row/, src/include/duckdb/common/types/column/. Loup: tests/unit/row/, tests/unit/column/. Round-trip of every LogicalType (incl. nested and long strings) through TupleDataCollection and ColumnDataCollection, spilling under a small memory_limit and reading back, partition and repartition invariants, RowMatcher against VectorOperations on the same data. Depends on: E00, E13. Tests: test/sql/types/test_all_types.test_slow. Done when: tests/unit/row and tests/unit/column pass on both lanes.

- **E04.37** Upstream: src/common/vector_operations/. Loup: source/common/vector_operations/. test/sql/overflow (7 files), test/sql/conjunction (2), test/sql/vector_types (2), test/sql/function/operator (9) and the scalar-cast files of test/sql/cast (30, shared with E18). Depends on: E09, E18. Tests: test/sql/overflow, test/sql/conjunction, test/sql/vector_types, test/sql/function/operator, test/sql/cast. Done when: every file in those directories that the reference passes, passes.

- **E04.38** Upstream: src/common/vector_operations/, src/common/operator/. Loup: source/common/vector_operations/. Run with the benchmark runner (E35) against reference DuckDB v1.5.6, same machine and threads. Depends on: E35. Tests: benchmark/micro/arithmetic/multiplications.benchmark, benchmark/micro/nulls/no_nulls_addition.benchmark, benchmark/micro/nulls/null_addition.benchmark, benchmark/micro/cast/cast_int32_int64.benchmark, benchmark/micro/cast/cast_string_int.benchmark, benchmark/micro/cast/cast_double_string.benchmark, benchmark/micro/cast/cast_decimal_double_1.benchmark, benchmark/micro/filter/choose_correct_filter_function.benchmark. Done when: each benchmark is within 2x of the reference (proposed factor) and recorded in tests/compat/perf.

- **E04.39** Upstream: src/common/types/row/, src/common/types/column/. Loup: source/common/types/row/. Collection throughput under aggregation, join and result collection, and a native leak check (tools/leakcheck, E35) of 100,000 append/scan/spill/destroy cycles. Depends on: E10, E11, E35. Tests: benchmark/micro/groupby-parallel/many_groups_large_values.benchmark, benchmark/micro/join/hashjoin_highcardinality.benchmark, benchmark/micro/result_collection/batched_stream_query.benchmark. Done when: within 2x of the reference on those benchmarks and no memory growth across the cycles.

## E05 SQL parser: PEG grammar, engine and transformer

2027-02-01 to 2027-08-13 · `wi_ZRE9RA74N5PM`

### E05.s1 · Design, tokenizer and keywords (2027-02-01 to 2027-02-27)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.1 | Design: the parsed AST in Loup | task | p1 | wi_M0C0SM63X062 |
| E05.2 | Design: PEG transformer dispatch and parse results in Loup | task | p1 | wi_T8XX7AYY38E8 |
| E05.3 | Tokenizer with libpg_query lexical behaviour | feature | p1 | wi_5AZTY33DMNED |
| E05.4 | Keyword lists, categories and identifier quoting | feature | p1 | wi_0Z9B5ZQDN5WA |

- **E05.1** Upstream: src/include/duckdb/parser/. Loup: source/parser/. The AST is four class hierarchies (ParsedExpression, TableRef, QueryNode, SQLStatement) plus ParseInfo and Constraint, each with Copy, Equals, Hash, ToString and Serialize/Deserialize. Fix in Loup: single-owner child fields for unique_ptr, Cast<T> as a checked downcast, enum-tagged dispatch where upstream switches on ExpressionClass/TableReferenceType, and class names that do not shadow Loup built-ins (Result, List, String, Option: see the loup-postgresql naming rule). Generate the field lists and the Serialize/Deserialize bodies from the upstream specs src/include/duckdb/storage/serialization/parsed_expression.json, query_node.json, tableref.json, statement.json, parse_info.json, create_info.json, constraint.json and result_modifier.json with the E00 generator, so field order and property ids match the reference. Depends on: E00, E02, E03. Tests: test/sql/parser. Done when: the generator emits the classes of E05.10 to E05.22 and a hand-written ConstantExpression and SelectNode prototype round-trips Copy/Equals/Serialize on both lanes.

- **E05.2** Upstream: extension/autocomplete/include/transformer/. Loup: source/parser/peg/transformer/. Upstream registers about 600 transform functions by grammar-rule name (REGISTER_TRANSFORM strips the "Transform" prefix) and calls them through Transform<T>, whose results are heterogeneous (expressions, statements, QualifiedName, vectors, enums registered with RegisterEnum). Fix the Loup form: rule ids assigned at grammar load, a generated dispatch table from rule id to function, a tagged transform-result value, parse results in an arena freed per statement, and a recursion-depth guard (the PEG path has no StackCheck; deep expressions must raise the max_expression_depth error, not overflow the Loup stack). Port scripts/generate_peg_transformer.py as a check that every rule has a transform, an enum mapping or an explicit exclusion. Depends on: E00. Tests: test/sql/parser/expression_depth_limit.test, test/sql/overflow/expression_tree_depth.test. Done when: the dispatch prototype transforms SELECT 1 and the rule check runs in tools/peg.

- **E05.3** Upstream: extension/autocomplete/tokenizer.cpp, extension/autocomplete/include/tokenizer.hpp, extension/autocomplete/include/parser/special_string_utils.hpp, third_party/libpg_query/scan.l. Loup: source/parser/peg/tokenizer.loup. String forms ('', E'' with backslash escapes, N'', X'', B'', U&'' and dollar quotes with tags), quoted identifiers with doubled quotes, -- and nested /* */ comments, numbers (digit separators, exponents, leading dot, trailing junk), multi-character operators (::, ->>, **, //, <=>, ^@) and statement splitting on semicolons. Each token keeps its byte offset (error positions). scan.l is the reference for every case the PEG tokenizer handles differently. Depends on: E02. Tests: test/sql/parser/digit_separators.test, test/sql/parser/dollar_quotes_internal_issue2224.test, test/sql/peg_parser/parser/dollar_quoted.test, test/sql/peg_parser/parser/scientific_notation.test, test/sql/peg_parser/transformer/special_string.test, test/sql/keywords/escaped_quotes_expressions.test. Done when: those tests pass and unit tests in tests/unit/parser give the token streams of scan.l for its edge cases.

- **E05.4** Upstream: extension/autocomplete/keyword_helper.cpp, extension/autocomplete/include/keyword_helper.hpp, src/parser/keyword_helper.cpp, third_party/libpg_query/include/parser/kwlist.hpp. Loup: source/parser/keyword_helper.loup, source/parser/peg/keyword_helper.loup. Keyword categories (reserved, unreserved, column name, type/function name) from extension/autocomplete/grammar/keywords and checked equal to libpg_query's kwlist, which v1.5.6 still reports through duckdb_keywords(); KeywordHelper::RequiresQuotes/WriteOptionallyQuoted, used by every ToString, must quote exactly as upstream (case, reserved words, non-identifier characters). Depends on: E02. Tests: test/sql/keywords, test/sql/parser/unreserved_keyword_casing.test, test/sql/peg_parser/parser/support_unreserved_keywords.test. Done when: duckdb_keywords() equals the reference row for row and those tests pass.

### E05.s2 · PEG grammar and matcher (2027-02-28 to 2027-03-27)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.5 | PEG grammar sources in the tree | feature | p1 | wi_FG7C00XBW934 |
| E05.6 | Generated inlined grammar and keyword maps (generated) | feature | p1 | wi_18MSW53XQA7C |
| E05.7 | PEG grammar loader | feature | p1 | wi_J3A1HDVCX47A |
| E05.8 | Matcher combinators, match state and parse results | feature | p1 | wi_0JPAAY0QEAKJ |
| E05.9 | Matcher token classes: identifiers, literals, operators | feature | p1 | wi_993ZEK77QMFH |

- **E05.5** Upstream: extension/autocomplete/grammar/statements/*.gram. Loup: source/parser/peg/grammar/. Copy the 37 grammar files and the keyword lists verbatim (D3); every later change for libpg_query parity (E05.50) is kept as a recorded patch against upstream so the diff stays reviewable. Depends on: E00. Tests: test/sql/peg_parser/parser. Done when: the files are in the tree with a check that reports any divergence from upstream outside the recorded patches.

- **E05.6** Upstream: extension/autocomplete/inline_grammar.py, extension/autocomplete/include/inlined_grammar.gram, extension/autocomplete/include/inlined_grammar.hpp, extension/autocomplete/keyword_map.cpp. Loup: tools/codegen/inline_grammar.loup, source/parser/peg/inlined_grammar.loup, source/parser/peg/keyword_map.loup. Generated code: port inline_grammar.py to a Loup generator (D12) that emits the merged grammar text as a Loup constant and the four keyword sets as Loup tables, with its validation (a keyword in exactly one list). Nothing in these outputs is written by hand. Depends on: E00. Tests: test/sql/keywords. Done when: the generated grammar text equals upstream inlined_grammar.gram byte for byte (before local patches) and regenerating is part of tools/build.sh.

- **E05.7** Upstream: extension/autocomplete/parser/peg_parser.cpp, extension/autocomplete/include/parser/peg_parser.hpp. Loup: source/parser/peg/peg_parser.loup. Parse the grammar text into rules: rule references, quoted literals (case-insensitive keywords), regex character classes (<[a-z_]i[a-z0-9_]i*>), parameterised rules (List(D), Parens(D)), grouping, ?, *, + and negative lookahead (parsed, then ignored by the matcher as upstream does). Errors in the grammar name the rule. Loaded once per process. Depends on: E05.6. Tests: test/sql/peg_parser/parser. Done when: the loaded rule set equals upstream's (rule names and token sequences dumped and compared).

- **E05.8** Upstream: extension/autocomplete/matcher.cpp, extension/autocomplete/include/matcher.hpp, extension/autocomplete/include/transformer/parse_result.hpp. Loup: source/parser/peg/matcher.loup, source/parser/peg/parse_result.loup. Keyword, List, Optional, Choice and Repeat matchers with ordered choice and backtracking, MatchState (token index, max token index reached: the error position), suggestion collection for autocomplete, MatcherFactory building matchers from rules (recursive rules cached before expansion, parameter substitution, keyword and rule overrides), the parse-result node kinds and their allocator. No memoisation upstream: measure worst cases (E05.58) before adding any. Depends on: E05.7. Tests: test/sql/parser/giant_query.test_slow, test/sql/peg_parser/peg_syntax_error.test. Done when: every statement of test/sql/peg_parser matches to the same parse tree shape as upstream (rule names dumped by both builds).

- **E05.9** Upstream: extension/autocomplete/matcher.cpp. Loup: source/parser/peg/matcher.loup. IdentifierMatcher and ReservedIdentifierMatcher (keyword categories decide what may be a column, type, function or table name; quoted identifiers; preserve_identifier_case), StringLiteralMatcher, NumberLiteralMatcher, OperatorMatcher and ArithmeticOperatorMatcher, and the typed name matchers (CatalogName, SchemaName, TableName, ColumnName, TypeName, ScalarFunctionName, PragmaName, SettingName, CopyOptionName) that also drive autocomplete. Depends on: E05.4. Tests: test/sql/peg_parser/parser/support_unreserved_keywords.test, test/sql/peg_parser/parser/struct_identifier.test, test/sql/peg_parser/parser/custom_operator.test, test/sql/settings/setting_preserve_identifier_case.test. Done when: those tests pass.

### E05.s3 · Parsed AST classes (2027-03-28 to 2027-04-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.10 | ParsedExpression base, iterator and expression utilities | feature | p1 | wi_EXY1FH4EM9VJ |
| E05.11 | Expression classes: operators, references and constants | feature | p1 | wi_JM14RMCAYGD6 |
| E05.12 | Expression classes: functions, windows, lambdas, star, subquery, type | feature | p1 | wi_82S7FGG0T9G7 |
| E05.13 | Query nodes, CTEs and result modifiers | feature | p1 | wi_DW6DMQ6T5ETS |
| E05.14 | Table references | feature | p1 | wi_HJATYBADJSMV |
| E05.15 | PivotRef | feature | p1 | wi_9WKGQYFSCZ40 |
| E05.16 | Statements: SELECT, DML and COPY | feature | p1 | wi_9RH0VDXXEBZA |
| E05.17 | Statements: DDL, utility and transaction | feature | p1 | wi_MS3GM81GBX7N |
| E05.18 | Column definitions, column lists and constraints | feature | p1 | wi_YQXGFNQYQ5K6 |
| E05.19 | CREATE parse infos | feature | p1 | wi_YWXAEETJTX1B |
| E05.20 | ALTER parse infos | feature | p1 | wi_MARPC340AKCD |
| E05.21 | Other parse infos | feature | p1 | wi_C5ZXWDVJ4PAS |
| E05.22 | Qualified names and error context | feature | p1 | wi_MND45JJXTJMB |
| E05.23 | Unit tests: every AST class round-trips | task | p1 | wi_H6K6NGN8ZYN7 |

- **E05.10** Upstream: src/parser/base_expression.cpp, src/parser/parsed_expression.cpp, src/parser/parsed_expression_iterator.cpp, src/parser/expression_util.cpp, src/include/duckdb/parser/expression_map.hpp, src/include/duckdb/parser/base_expression.hpp, src/include/duckdb/parser/parsed_expression.hpp, src/include/duckdb/parser/expression/list.hpp. Loup: source/parser/parsed_expression.loup (and siblings). IsAggregate/IsWindow/HasSubquery, Equals and Hash (alias and query_location excluded exactly as upstream), ListEquals/SetEquals, the child enumerators over expressions, table refs and query-node modifiers that the binder and macro expansion use, the expression map. Depends on: E05.1. Tests: test/sql/parser/test_columns.test. Done when: unit tests in tests/unit/parser cover Equals/Hash/enumeration for every expression class.

- **E05.11** Upstream: src/parser/expression/between_expression.cpp, src/parser/expression/case_expression.cpp, src/parser/expression/cast_expression.cpp, src/parser/expression/collate_expression.cpp, src/parser/expression/columnref_expression.cpp, src/parser/expression/comparison_expression.cpp, src/parser/expression/conjunction_expression.cpp, src/parser/expression/constant_expression.cpp, src/parser/expression/default_expression.cpp, src/parser/expression/operator_expression.cpp, src/parser/expression/parameter_expression.cpp, src/parser/expression/positional_reference_expression.cpp, src/include/duckdb/parser/expression/operator_expression.hpp. Loup: source/parser/expression/. Constructors, Copy, Equals, ToString and serialization for each. The ToString templates live in the headers (operator_expression.hpp prints IN lists, array slices, struct extraction and unary operators); they also serve the bound expressions (E07), so port them generically. Output must equal upstream byte for byte: views, macros and query verification reparse it. Depends on: E05.10. Tests: test/sql/parser/test_operator_precedence.test, test/sql/parser/indirection.test. Done when: unit tests round-trip each class through ToString, the parser and Equals.

- **E05.12** Upstream: src/parser/expression/function_expression.cpp, src/parser/expression/lambda_expression.cpp, src/parser/expression/lambdaref_expression.cpp, src/parser/expression/star_expression.cpp, src/parser/expression/subquery_expression.cpp, src/parser/expression/type_expression.cpp, src/parser/expression/window_expression.cpp, src/include/duckdb/parser/expression/function_expression.hpp, src/include/duckdb/parser/expression/window_expression.hpp. Loup: source/parser/expression/. FunctionExpression ToString (operators printed infix, DISTINCT, ORDER BY inside aggregates, FILTER, export_state), window ToString with frames, EXCLUDE, IGNORE NULLS and named windows, lambda (both arrow and Python-style syntax), star with EXCLUDE/REPLACE/RENAME and COLUMNS(), subquery types (EXISTS, ANY, ALL, scalar), TypeExpression for parameterised types. Depends on: E05.10. Tests: test/sql/parser/star_expression.test, test/sql/peg_parser/parser/window_function.test, test/sql/peg_parser/parser/lambda_functions.test. Done when: unit tests round-trip each class through ToString, the parser and Equals.

- **E05.13** Upstream: src/parser/query_node.cpp, src/parser/query_node/select_node.cpp, src/parser/query_node/set_operation_node.cpp, src/parser/query_node/recursive_cte_node.cpp, src/parser/query_node/cte_node.cpp, src/parser/query_node/statement_node.cpp, src/parser/result_modifier.cpp, src/include/duckdb/parser/common_table_expression_info.hpp, src/include/duckdb/parser/group_by_node.hpp, src/include/duckdb/parser/query_node/list.hpp. Loup: source/parser/query_node/, source/parser/result_modifier.loup. SelectNode with grouping sets, QUALIFY, sample and the FROM-first forms; set operations (UNION BY NAME, ALL/DISTINCT); recursive CTE with USING KEY; CTE maps with MATERIALIZED flags; LIMIT, LIMIT PERCENT, ORDER and DISTINCT ON modifiers; ToString that prints them back in the upstream order. Depends on: E05.10. Tests: test/sql/parser/from_first.test, test/sql/peg_parser/parser/recursive.test. Done when: unit tests round-trip each class.

- **E05.14** Upstream: src/parser/tableref.cpp, src/parser/tableref/basetableref.cpp, src/parser/tableref/joinref.cpp, src/parser/tableref/subqueryref.cpp, src/parser/tableref/table_function.cpp, src/parser/tableref/expressionlistref.cpp, src/parser/tableref/emptytableref.cpp, src/parser/tableref/column_data_ref.cpp, src/parser/tableref/delimgetref.cpp, src/parser/tableref/bound_ref_wrapper.cpp, src/parser/tableref/showref.cpp, src/parser/tableref/at_clause.cpp, src/include/duckdb/parser/tableref/table_function_ref.hpp, src/include/duckdb/parser/tableref/list.hpp. Loup: source/parser/tableref/. Aliases with column aliases, sample clauses, joins (NATURAL, USING, ASOF, POSITIONAL, LATERAL, SEMI/ANTI), VALUES lists, table functions WITH ORDINALITY, AT (VERSION/TIMESTAMP), SHOW/DESCRIBE refs, ColumnDataRef for relations. Depends on: E05.10. Tests: test/sql/parser/join_alias.test, test/sql/parser/table_at_clause.test. Done when: unit tests round-trip each class.

- **E05.15** Upstream: src/parser/tableref/pivotref.cpp. Loup: source/parser/tableref/pivotref.loup. PIVOT and UNPIVOT table references: pivot columns with IN lists, enum-sourced pivots, GROUP BY, INCLUDE NULLS, unpivot names; ToString in both the SQL-standard and the simplified DuckDB forms. Depends on: E05.10. Tests: test/sql/peg_parser/parser/pivot_statement.test, test/sql/pivot/optional_pivots.test. Done when: unit tests round-trip every pivot form.

- **E05.16** Upstream: src/parser/statement/select_statement.cpp, src/parser/statement/insert_statement.cpp, src/parser/statement/update_statement.cpp, src/parser/statement/delete_statement.cpp, src/parser/statement/merge_into_statement.cpp, src/parser/statement/copy_statement.cpp, src/parser/statement/copy_database_statement.cpp. Loup: source/parser/statement/. INSERT (OR REPLACE/IGNORE, BY NAME, DEFAULT VALUES, ON CONFLICT targets and actions, RETURNING), UPDATE with FROM, DELETE with USING, MERGE INTO actions, COPY in both directions with options; ToString and Copy for each. Depends on: E05.13, E05.14. Tests: test/sql/peg_parser/parser/insert_statement.test, test/sql/peg_parser/parser/merge_into.test. Done when: unit tests round-trip each statement.

- **E05.17** Upstream: src/parser/statement/alter_statement.cpp, src/parser/statement/attach_statement.cpp, src/parser/statement/call_statement.cpp, src/parser/statement/create_statement.cpp, src/parser/statement/detach_statement.cpp, src/parser/statement/drop_statement.cpp, src/parser/statement/execute_statement.cpp, src/parser/statement/explain_statement.cpp, src/parser/statement/export_statement.cpp, src/parser/statement/extension_statement.cpp, src/parser/statement/load_statement.cpp, src/parser/statement/multi_statement.cpp, src/parser/statement/pragma_statement.cpp, src/parser/statement/prepare_statement.cpp, src/parser/statement/relation_statement.cpp, src/parser/statement/set_statement.cpp, src/parser/statement/transaction_statement.cpp, src/parser/statement/update_extensions_statement.cpp, src/parser/statement/vacuum_statement.cpp, src/include/duckdb/parser/statement/logical_plan_statement.hpp, src/include/duckdb/parser/statement/list.hpp, src/include/duckdb/parser/sql_statement.hpp. Loup: source/parser/statement/. SQLStatement base (query text, stmt_location/length, named parameter map) and the remaining statement kinds with ToString and Copy. Depends on: E05.10. Tests: test/sql/peg_parser/transformer/statement_length.test. Done when: unit tests round-trip each statement.

- **E05.18** Upstream: src/parser/column_definition.cpp, src/parser/column_list.cpp, src/parser/constraint.cpp, src/parser/constraints/check_constraint.cpp, src/parser/constraints/foreign_key_constraint.cpp, src/parser/constraints/not_null_constraint.cpp, src/parser/constraints/unique_constraint.cpp, src/include/duckdb/parser/constraints/list.hpp. Loup: source/parser/column_definition.loup, source/parser/constraints/. Logical vs physical column indexes (generated columns have no storage), name map with case-insensitive lookup, defaults, compression and comments; CHECK, NOT NULL, UNIQUE/PRIMARY KEY (by index or by name) and FOREIGN KEY with its primary/foreign sides; ToString as used by duckdb_tables().sql. Depends on: E05.10. Tests: test/sql/peg_parser/parser/create_table.test, test/sql/peg_parser/parser/support_optional_not_null_constraint.test. Done when: unit tests round-trip each class.

- **E05.19** Upstream: src/parser/parsed_data/create_info.cpp, src/parser/parsed_data/create_table_info.cpp, src/parser/parsed_data/create_view_info.cpp, src/parser/parsed_data/create_index_info.cpp, src/parser/parsed_data/create_macro_info.cpp, src/parser/parsed_data/create_schema_info.cpp, src/parser/parsed_data/create_sequence_info.cpp, src/parser/parsed_data/create_type_info.cpp, src/parser/parsed_data/create_secret_info.cpp, src/parser/parsed_data/create_function_info.cpp, src/parser/parsed_data/create_scalar_function_info.cpp, src/parser/parsed_data/create_aggregate_function_info.cpp, src/parser/parsed_data/create_table_function_info.cpp, src/parser/parsed_data/create_pragma_function_info.cpp, src/parser/parsed_data/create_copy_function_info.cpp, src/parser/parsed_data/create_collation_info.cpp, src/parser/parsed_data/create_coordinate_system_info.cpp. Loup: source/parser/parsed_data/. Every CreateInfo with Copy and ToString (CREATE TABLE/VIEW/INDEX/MACRO/SEQUENCE/TYPE ToString is what duckdb_tables(), duckdb_views(), duckdb_indexes() and EXPORT DATABASE print), OR REPLACE/IF NOT EXISTS/TEMPORARY flags, view column aliases and the view binding check in CreateViewInfo::FromSelect. Depends on: E05.18. Tests: test/sql/catalog/view/test_view_sql.test, test/sql/export/export_database.test. Done when: unit tests round-trip each info and those tests pass once E06 and E16 run them.

- **E05.20** Upstream: src/parser/parsed_data/alter_info.cpp, src/parser/parsed_data/alter_table_info.cpp, src/parser/parsed_data/alter_scalar_function_info.cpp, src/parser/parsed_data/alter_table_function_info.cpp, src/parser/parsed_data/alter_database_info.cpp. Loup: source/parser/parsed_data/alter_info.loup (and siblings). The ALTER family: rename table/view/column/field, add/drop column and struct field, set default, set/drop NOT NULL, change type with USING, add/drop constraint, SET/RESET partitioned and sorted by, SET COMMENT, sequence options, function overload additions, database rename; ToString for each (the WAL stores some of them). Depends on: E05.18. Tests: test/sql/peg_parser/parser/alter.test, test/sql/peg_parser/transformer/alter_statement.test. Done when: unit tests round-trip each alter kind.

- **E05.21** Upstream: src/parser/parsed_data/attach_info.cpp, src/parser/parsed_data/detach_info.cpp, src/parser/parsed_data/comment_on_column_info.cpp, src/parser/parsed_data/copy_info.cpp, src/parser/parsed_data/drop_info.cpp, src/parser/parsed_data/extra_drop_info.cpp, src/parser/parsed_data/exported_table_data.cpp, src/parser/parsed_data/load_info.cpp, src/parser/parsed_data/parse_info.cpp, src/parser/parsed_data/pragma_info.cpp, src/parser/parsed_data/sample_options.cpp, src/parser/parsed_data/transaction_info.cpp, src/parser/parsed_data/vacuum_info.cpp, src/include/duckdb/parser/parsed_data/bound_pragma_info.hpp, src/include/duckdb/parser/parsed_data/copy_database_info.hpp, src/include/duckdb/parser/parsed_data/show_select_info.hpp, src/include/duckdb/parser/parsed_data/update_extensions_info.hpp. Loup: source/parser/parsed_data/. ATTACH options, DROP (CASCADE, IF EXISTS, secret storage), COPY options with format and partitioning, LOAD/INSTALL with repository and version, PRAGMA, sample options (method, seed, percentage), transaction modes, VACUUM/ANALYZE, COMMENT ON COLUMN, EXPORT table data; ToString where upstream has one. Depends on: E05.10. Tests: test/sql/peg_parser/transformer/attach_statement.test, test/sql/peg_parser/transformer/drop_statement.test, test/sql/peg_parser/parser/sample.test. Done when: unit tests round-trip each info.

- **E05.22** Upstream: src/parser/qualified_name.cpp, src/include/duckdb/parser/qualified_name_set.hpp, src/parser/query_error_context.cpp. Loup: source/parser/qualified_name.loup, source/parser/query_error_context.loup. Parsing and printing of dotted catalog.schema.name strings with quoting; QueryErrorContext::Format, which renders "LINE n: ..." with the caret under the error position and truncates long lines exactly as upstream (every positioned error of every epic goes through it). Depends on: E05.4. Tests: test/sql/parser/test_long_error.test, test/sql/error/error_position.test. Done when: those tests pass and unit tests compare Format output with reference strings.

- **E05.23** Upstream: src/parser/. Loup: tests/unit/parser/. For each class of E05.10 to E05.22: Copy is deep and Equals to the original, Hash agrees with Equals, ToString reparses to an Equal tree, Serialize/Deserialize (binary) round-trips. Depends on: E05.10. Tests: test/sql/parser. Done when: tests/unit/parser passes on both lanes and lists no class without a test.

### E05.s4 · PEG transformer: core, expressions and queries (2027-04-25 to 2027-05-21)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.24 | Transformer state: parameters, pivots, windows, locations | feature | p1 | wi_JHW9ZEKYCZRH |
| E05.25 | Transformer factory: rule registry, enums and entry point | feature | p1 | wi_Y6JSE6W6M8NR |
| E05.26 | Transformer: identifiers, types and literals | feature | p1 | wi_TSWM3NY6NBFP |
| E05.27 | Transformer: operators and precedence | feature | p1 | wi_JRB3FA7Q0S0P |
| E05.28 | Transformer: column references, parameters and indirection | feature | p1 | wi_F4C6BWVPQ2XZ |
| E05.29 | Transformer: function calls, aggregates and windows | feature | p1 | wi_9M5X3YB5YW9V |
| E05.30 | Transformer: CASE, CAST, subqueries, lambdas and star expressions | feature | p1 | wi_59PZ185SNA4R |
| E05.31 | Transformer: SELECT core, VALUES and set operations | feature | p1 | wi_FMV8EC94P436 |
| E05.32 | Transformer: FROM clause, joins and table functions | feature | p1 | wi_NWPAKNRCW4KF |
| E05.33 | Transformer: ORDER/LIMIT, GROUP BY, HAVING, QUALIFY, WITH and SAMPLE | feature | p1 | wi_DY6TSKP2GQM8 |

- **E05.24** Upstream: extension/autocomplete/transformer/peg_transformer.cpp, extension/autocomplete/include/ast/*.hpp, src/parser/transformer.cpp, src/include/duckdb/parser/transformer.hpp. Loup: source/parser/peg/transformer/peg_transformer.loup. Prepared parameters ($1, ?, $name) with the mixing errors, the pivot entries collected while transforming and turned into CREATE TYPE ... AS ENUM statements (CreatePivotStatement), named WINDOW lookup, query_location on expressions and table refs, and the small AST helper structs; src/parser/transformer.cpp (the libpg_query transformer) is the behavioural reference. Depends on: E05.2, E05.13. Tests: test/sql/peg_parser/parser/prepare_statement.test, test/sql/parser/position_prepare.test. Done when: those tests pass.

- **E05.25** Upstream: extension/autocomplete/transformer/peg_transformer_factory.cpp, extension/autocomplete/include/transformer/peg_transformer.hpp, extension/autocomplete/include/transformer/transform_result.hpp, extension/autocomplete/include/transformer/transform_enum_result.hpp. Loup: source/parser/peg/transformer/peg_transformer_factory.loup. Transform(tokens): run the root matcher, raise "syntax error at or near" at the furthest token reached, then dispatch rule by rule; the registry of every transform function and enum mapping per grammar file (generated per E05.2). Depends on: E05.2, E05.8. Tests: test/sql/peg_parser/transformer/peg_transformer.test. Done when: the rule check of E05.2 reports no rule without a transform.

- **E05.26** Upstream: extension/autocomplete/transformer/transform_common.cpp, src/parser/transform/helpers/transform_typename.cpp, src/parser/transform/helpers/transform_alias.cpp, src/parser/transform/expression/transform_constant.cpp, src/parser/transform/expression/transform_interval.cpp. Loup: source/parser/peg/transformer/transform_common.loup. Type names with modifiers and array bounds (INT[3][], DECIMAL(18,3), TIMESTAMP WITH TIME ZONE, STRUCT/MAP/UNION/ROW, SETOF), number literals (integer widths, hugeint, decimals, exponents, the width at which a literal becomes DECIMAL or DOUBLE as in libpg_query), string literals, INTERVAL literals with units and the YEAR TO MONTH forms. Depends on: E05.25. Tests: test/sql/peg_parser/parser/type.test, test/sql/peg_parser/parser/scientific_notation.test, test/sql/types/interval, test/sql/types/decimal. Done when: every type and literal of those tests transforms to the reference AST (E05.56).

- **E05.27** Upstream: extension/autocomplete/transformer/transform_expression.cpp, src/parser/transform/expression/transform_operator.cpp, src/parser/transform/expression/transform_bool_expr.cpp, src/parser/transform/expression/transform_boolean_test.cpp, src/parser/transform/expression/transform_is_null.cpp. Loup: source/parser/peg/transformer/transform_expression.loup. The precedence levels of expression.gram: OR/AND/NOT, IS [NOT] (NULL, TRUE, DISTINCT FROM), comparisons, BETWEEN/IN/LIKE/ILIKE/GLOB/SIMILAR TO with ESCAPE, ANY/ALL, custom and qualified OPERATOR(), JSON and list operators, bitwise, + -, * / // %, ^ and **, COLLATE, unary prefix operators; the AST must equal libpg_query's (which operators become functions, how NOT IN and chained comparisons are built). Depends on: E05.25. Tests: test/sql/parser/test_operator_precedence.test, test/sql/parser/division_operator_precedence.test, test/sql/peg_parser/transformer/unary_expression.test, test/sql/peg_parser/parser/collate.test. Done when: those tests pass and their expressions transform to the reference AST.

- **E05.28** Upstream: extension/autocomplete/transformer/transform_expression.cpp, src/parser/transform/expression/transform_columnref.cpp, src/parser/transform/expression/transform_param_ref.cpp, src/parser/transform/expression/transform_positional_reference.cpp, src/parser/transform/expression/transform_array_access.cpp. Loup: source/parser/peg/transformer/transform_expression.loup. Qualified column references with reserved-word qualification, #n positional references, parameters, list/struct/map literals, subscripts and slices with steps, dot access versus function chaining (x.f() is a method call), struct field access on expressions. Depends on: E05.25. Tests: test/sql/parser/indirection.test, test/sql/peg_parser/parser/list_slices.test, test/sql/peg_parser/parser/struct_identifier.test, test/sql/peg_parser/parser/map.test, test/sql/peg_parser/parser/empty_map.test, test/sql/peg_parser/parser/named_parameters.test. Done when: those tests pass.

- **E05.29** Upstream: extension/autocomplete/transformer/transform_expression.cpp, src/parser/transform/expression/transform_function.cpp, src/parser/transform/expression/transform_coalesce.cpp, src/parser/transform/expression/transform_grouping_function.cpp. Loup: source/parser/peg/transformer/transform_expression.loup. Function calls with schema qualification, DISTINCT, ORDER BY in arguments, WITHIN GROUP, FILTER, IGNORE/RESPECT NULLS, named arguments (:= and =>), OVER with PARTITION/ORDER/frames (ROWS, RANGE, GROUPS, EXCLUDE), named windows; the special forms TRIM, EXTRACT, POSITION, SUBSTRING, NULLIF, COALESCE, GROUPING, ROW, TRY, and the libpg_query errors for misuse ("RESPECT/IGNORE NULLS is not supported for non-window functions", "Unknown ordered aggregate"). Depends on: E05.25. Tests: test/sql/peg_parser/parser/window_function.test, test/sql/peg_parser/parser/ignore_nulls.test, test/sql/peg_parser/parser/dotted_functions.test, test/sql/parser/function_chaining.test, test/sql/peg_parser/transformer/trim.test, test/sql/parser/test_value_functions.test. Done when: those tests pass.

- **E05.30** Upstream: extension/autocomplete/transformer/transform_expression.cpp, src/parser/transform/expression/transform_case.cpp, src/parser/transform/expression/transform_cast.cpp, src/parser/transform/expression/transform_subquery.cpp, src/parser/transform/expression/transform_lambda.cpp, src/parser/transform/expression/transform_multi_assign_reference.cpp, src/parser/transform/expression/transform_expression.cpp. Loup: source/parser/peg/transformer/transform_expression.loup. CASE (simple and searched), CAST/TRY_CAST/:: chains, typed literals (DATE '...'), EXISTS/ANY/ALL/ARRAY subqueries, lambdas (x -> e and lambda x: e), *, COLUMNS(*), COLUMNS(lambda), *COLUMNS unpacking with EXCLUDE/REPLACE/RENAME, multi-column SET (a, b) = (..). The upstream PEG file transform_expression.cpp (2,840 lines) is one unit split over E05.27 to E05.30. Depends on: E05.25. Tests: test/sql/parser/star_expression.test, test/sql/parser/test_columns.test, test/sql/parser/test_columns_lists.test, test/sql/parser/test_columns_order.test, test/sql/parser/test_columns_unpacked.test, test/sql/parser/test_columns_where.test, test/sql/parser/columns_aliases.test, test/sql/parser/switch_case.test, test/sql/peg_parser/parser/support_try.test, test/sql/peg_parser/parser/select_star.test, test/sql/peg_parser/parser/array_subquery.test. Done when: those tests pass.

- **E05.31** Upstream: extension/autocomplete/transformer/transform_select.cpp, src/parser/transform/statement/transform_select.cpp, src/parser/transform/statement/transform_select_node.cpp. Loup: source/parser/peg/transformer/transform_select.loup. SELECT lists with aliases (including colon aliases), DISTINCT/DISTINCT ON, FROM-first, WHERE, VALUES with and without brackets, TABLE t, set-operation chains with UNION/EXCEPT/INTERSECT [ALL|DISTINCT] [BY NAME] and their precedence, trailing commas, parenthesised selects. Depends on: E05.25. Tests: test/sql/parser/from_first.test, test/sql/parser/trailing_commas.test, test/sql/parser/values_list_without_brackets.test, test/sql/peg_parser/parser/colon_alias.test, test/sql/setops. Done when: those tests pass.

- **E05.32** Upstream: extension/autocomplete/transformer/transform_select.cpp, src/parser/transform/tableref/transform_base_tableref.cpp, src/parser/transform/tableref/transform_from.cpp, src/parser/transform/tableref/transform_join.cpp, src/parser/transform/tableref/transform_subquery.cpp, src/parser/transform/tableref/transform_table_function.cpp, src/parser/transform/tableref/transform_tableref.cpp. Loup: source/parser/peg/transformer/transform_select.loup. Base tables with catalog/schema qualification and AT clauses, joins of every kind and their associativity, LATERAL, table functions with named parameters and WITH ORDINALITY, subqueries in FROM, replacement-scan strings (FROM 'file.csv'). Depends on: E05.25. Tests: test/sql/parser/join_alias.test, test/sql/parser/table_at_clause.test, test/sql/peg_parser/parser/nested_join.test, test/sql/peg_parser/parser/with_ordinality.test. Done when: those tests pass.

- **E05.33** Upstream: extension/autocomplete/transformer/transform_select.cpp, src/parser/transform/helpers/transform_cte.cpp, src/parser/transform/helpers/transform_groupby.cpp, src/parser/transform/helpers/transform_orderby.cpp, src/parser/transform/helpers/transform_sample.cpp. Loup: source/parser/peg/transformer/transform_select.loup. ORDER BY ALL and NULLS FIRST/LAST, LIMIT/OFFSET in both orders with percentages and the "LIMIT #,#" error, GROUP BY ALL/ROLLUP/CUBE/GROUPING SETS with the same unfolding, HAVING, QUALIFY, WINDOW clause, WITH [RECURSIVE] with MATERIALIZED and USING KEY and the "Duplicate CTE name" error, USING SAMPLE and TABLESAMPLE with REPEATABLE. The upstream PEG file transform_select.cpp (1,845 lines) is one unit split over E05.31 to E05.33. Depends on: E05.25. Tests: test/sql/peg_parser/parser/sample.test, test/sql/peg_parser/parser/recursive.test, test/sql/cte, test/sql/sample. Done when: those tests pass.

### E05.s5 · PEG transformer: statements (2027-05-22 to 2027-06-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.34 | Transformer: PIVOT and UNPIVOT | feature | p1 | wi_GAEZE4V3ET92 |
| E05.35 | Transformer: INSERT, UPDATE, DELETE and ON CONFLICT | feature | p1 | wi_3MGHSHXYPM76 |
| E05.36 | Transformer: MERGE INTO | feature | p1 | wi_NSWP45JSAX47 |
| E05.37 | Transformer: COPY, COPY DATABASE, EXPORT and IMPORT | feature | p1 | wi_RFBKTTMWESAH |
| E05.38 | Transformer: CREATE TABLE, CREATE TABLE AS and constraints | feature | p1 | wi_43CFNPNBMG6Y |
| E05.39 | Transformer: CREATE VIEW, SCHEMA, SEQUENCE, TYPE and INDEX | feature | p1 | wi_WE1AMX7VW582 |
| E05.40 | Transformer: CREATE MACRO/FUNCTION and CREATE SECRET | feature | p1 | wi_54B0MNK2BN8M |
| E05.41 | Transformer: ALTER statements | feature | p1 | wi_1JSDZKVNW2YZ |
| E05.42 | Transformer: DROP, COMMENT ON, ATTACH, DETACH and USE | feature | p1 | wi_M8TNV52XKB6W |
| E05.43 | Transformer: SET/RESET, PRAGMA, CALL, LOAD/INSTALL and UPDATE EXTENSIONS | feature | p1 | wi_HK4SR2S8ECG2 |
| E05.44 | Transformer: PREPARE/EXECUTE/DEALLOCATE, EXPLAIN, DESCRIBE/SHOW/SUMMARIZE | feature | p1 | wi_Y8JGEA9BQ064 |
| E05.45 | Transformer: transactions, CHECKPOINT, VACUUM and ANALYZE | feature | p1 | wi_N8CKJA5TXVW5 |

- **E05.34** Upstream: extension/autocomplete/transformer/transform_pivot.cpp, src/parser/transform/statement/transform_pivot_stmt.cpp, src/parser/transform/tableref/transform_pivot.cpp. Loup: source/parser/peg/transformer/transform_pivot.loup. PIVOT/UNPIVOT statements and table refs, PIVOT without IN (enum types generated per E05.24), the standard and simplified syntaxes, INCLUDE/EXCLUDE NULLS. Depends on: E05.24, E05.15. Tests: test/sql/peg_parser/parser/pivot_statement.test, test/sql/pivot. Done when: those tests pass.

- **E05.35** Upstream: extension/autocomplete/transformer/transform_insert.cpp, extension/autocomplete/transformer/transform_update.cpp, extension/autocomplete/transformer/transform_delete.cpp, src/parser/transform/statement/transform_insert.cpp, src/parser/transform/statement/transform_upsert.cpp, src/parser/transform/statement/transform_update.cpp, src/parser/transform/statement/transform_delete.cpp. Loup: source/parser/peg/transformer/transform_insert.loup (and siblings). INSERT OR REPLACE/IGNORE, BY NAME/POSITION, column lists, DEFAULT VALUES, ON CONFLICT (cols) WHERE ... DO UPDATE SET/NOTHING, RETURNING, UPDATE ... FROM, DELETE ... USING, the "Qualified column names in UPDATE .. SET not supported" error. Depends on: E05.31. Tests: test/sql/peg_parser/parser/insert.test, test/sql/peg_parser/parser/insert_statement.test, test/sql/peg_parser/parser/on_conflict.test, test/sql/peg_parser/parser/update_statement.test, test/sql/peg_parser/parser/delete_from.test, test/sql/peg_parser/transformer/delete_statement.test. Done when: those tests pass.

- **E05.36** Upstream: extension/autocomplete/transformer/transform_merge_into.cpp, src/parser/transform/statement/transform_merge_into.cpp. Loup: source/parser/peg/transformer/transform_merge_into.loup. USING source, ON or USING condition, WHEN [NOT] MATCHED [BY SOURCE|TARGET] [AND cond] THEN UPDATE/DELETE/INSERT (by name, star, values)/ERROR/DO NOTHING, RETURNING. Depends on: E05.35. Tests: test/sql/peg_parser/parser/merge_into.test, test/sql/merge. Done when: those tests pass.

- **E05.37** Upstream: extension/autocomplete/transformer/transform_copy.cpp, extension/autocomplete/transformer/transform_export.cpp, extension/autocomplete/transformer/transform_import.cpp, src/parser/transform/statement/transform_copy.cpp, src/parser/transform/statement/transform_copy_database.cpp, src/parser/transform/statement/transform_export.cpp, src/parser/transform/statement/transform_import.cpp. Loup: source/parser/peg/transformer/transform_copy.loup. COPY table/query TO/FROM with the generic option list and the legacy PostgreSQL forms (DELIMITER AS, NULL AS, FORCE QUOTE, ENCODING, PARTITION_BY), format taken from the file extension, COPY FROM DATABASE (SCHEMA|DATA), EXPORT DATABASE options, IMPORT DATABASE. Depends on: E05.31. Tests: test/sql/peg_parser/parser/copy_expression.test, test/sql/export, test/sql/copy_database. Done when: those tests pass.

- **E05.38** Upstream: extension/autocomplete/transformer/transform_create_table.cpp, src/parser/transform/statement/transform_create_table.cpp, src/parser/transform/statement/transform_create_table_as.cpp, src/parser/transform/constraint/transform_constraint.cpp. Loup: source/parser/peg/transformer/transform_create_table.loup. Column definitions (types, DEFAULT, generated columns VIRTUAL/STORED, COLLATE with the "Only VARCHAR columns can have collations" error, compression), column and table constraints, FK actions, ON COMMIT, CTAS WITH [NO] DATA, PARTITIONED BY/SORTED BY options, OR REPLACE/IF NOT EXISTS/TEMPORARY. Depends on: E05.26. Tests: test/sql/peg_parser/parser/create_table.test, test/sql/peg_parser/parser/support_optional_not_null_constraint.test, test/sql/create. Done when: those tests pass.

- **E05.39** Upstream: extension/autocomplete/transformer/transform_create_view.cpp, extension/autocomplete/transformer/transform_create_schema.cpp, extension/autocomplete/transformer/transform_create_sequence.cpp, extension/autocomplete/transformer/transform_create_type.cpp, extension/autocomplete/transformer/transform_create_index.cpp, src/parser/transform/statement/transform_create_view.cpp, src/parser/transform/statement/transform_create_schema.cpp, src/parser/transform/statement/transform_create_sequence.cpp, src/parser/transform/statement/transform_create_type.cpp, src/parser/transform/statement/transform_create_index.cpp. Loup: source/parser/peg/transformer/transform_create_view.loup (and siblings). Views with column aliases and RECURSIVE, schemas with catalog, sequence options with the "should be passed at most once" errors, ENUM/struct/alias types including AS ENUM (SELECT ...), indexes with USING, expressions and WITH options. Depends on: E05.26. Tests: test/sql/peg_parser/parser/index.test, test/sql/peg_parser/parser/create_type.test, test/sql/catalog/sequence, test/sql/catalog/view, test/sql/types/enum/standalone_enum.test. Done when: those tests pass.

- **E05.40** Upstream: extension/autocomplete/transformer/transform_create_macro.cpp, extension/autocomplete/transformer/transform_create_secret.cpp, src/parser/transform/statement/transform_create_function.cpp, src/parser/transform/statement/transform_secret.cpp. Loup: source/parser/peg/transformer/transform_create_macro.loup, source/parser/peg/transformer/transform_create_secret.loup. Scalar and table macros with overloads, default parameters and typed parameters; CREATE [PERSISTENT] SECRET with IN storage and expression options. Depends on: E05.26. Tests: test/sql/peg_parser/parser/create_macro.test, test/sql/catalog/function, test/sql/secrets/create_secret_expression.test. Done when: those tests pass.

- **E05.41** Upstream: extension/autocomplete/transformer/transform_alter.cpp, src/parser/transform/statement/transform_alter_table.cpp, src/parser/transform/statement/transform_alter_sequence.cpp, src/parser/transform/statement/transform_alter_database.cpp, src/parser/transform/statement/transform_rename.cpp. Loup: source/parser/peg/transformer/transform_alter.loup. ALTER TABLE/VIEW/SCHEMA/DATABASE/SEQUENCE, multi-command ALTER TABLE turned into a multi-statement the way upstream does (and the "Only one ALTER command per statement is supported" error where it applies), struct field paths, SET/RESET options. Depends on: E05.38. Tests: test/sql/peg_parser/parser/alter.test, test/sql/peg_parser/transformer/alter_statement.test, test/sql/alter. Done when: those tests pass.

- **E05.42** Upstream: extension/autocomplete/transformer/transform_drop.cpp, extension/autocomplete/transformer/transform_comment.cpp, extension/autocomplete/transformer/transform_attach.cpp, extension/autocomplete/transformer/transform_detach.cpp, extension/autocomplete/transformer/transform_use.cpp, src/parser/transform/statement/transform_drop.cpp, src/parser/transform/statement/transform_comment_on.cpp, src/parser/transform/statement/transform_attach.cpp, src/parser/transform/statement/transform_detach.cpp, src/parser/transform/statement/transform_use.cpp. Loup: source/parser/peg/transformer/transform_drop.loup (and siblings). DROP of every entry kind with CASCADE/RESTRICT and secrets FROM storage, COMMENT ON table/view/column/macro/sequence/type/index, ATTACH [OR REPLACE] [IF NOT EXISTS] with options, DETACH, USE db[.schema]. Depends on: E05.26. Tests: test/sql/peg_parser/transformer/drop_statement.test, test/sql/peg_parser/transformer/attach_statement.test, test/sql/peg_parser/parser/attach_or_replace.test, test/sql/peg_parser/parser/use_statement.test, test/sql/peg_parser/transformer/use_statement.test, test/sql/catalog/comment_on.test. Done when: those tests pass.

- **E05.43** Upstream: extension/autocomplete/transformer/transform_set.cpp, extension/autocomplete/transformer/transform_pragma.cpp, extension/autocomplete/transformer/transform_call.cpp, extension/autocomplete/transformer/transform_load.cpp, src/parser/transform/statement/transform_set.cpp, src/parser/transform/statement/transform_pragma.cpp, src/parser/transform/statement/transform_call.cpp, src/parser/transform/statement/transform_load.cpp. Loup: source/parser/peg/transformer/transform_set.loup (and siblings). SET [SESSION|GLOBAL|LOCAL|VARIABLE] x = / TO, RESET, PRAGMA name, PRAGMA name(args), PRAGMA name=value (rewritten to SET where upstream does), CALL, LOAD/INSTALL/FORCE INSTALL with FROM and VERSION, UPDATE EXTENSIONS. Depends on: E05.26. Tests: test/sql/peg_parser/transformer/set_statement.test, test/sql/peg_parser/transformer/call_statement.test, test/sql/peg_parser/transformer/load_statement.test, test/sql/peg_parser/parser/load_extension.test, test/sql/peg_parser/transformer/update_extensions.test. Done when: those tests pass.

- **E05.44** Upstream: extension/autocomplete/transformer/transform_prepare.cpp, extension/autocomplete/transformer/transform_execute.cpp, extension/autocomplete/transformer/transform_deallocate.cpp, extension/autocomplete/transformer/transform_explain.cpp, extension/autocomplete/transformer/transform_describe.cpp, src/parser/transform/statement/transform_prepare.cpp, src/parser/transform/statement/transform_explain.cpp, src/parser/transform/statement/transform_show.cpp, src/parser/transform/statement/transform_show_select.cpp. Loup: source/parser/peg/transformer/transform_prepare.loup (and siblings). PREPARE with parameter handling, EXECUTE with positional and named values, DEALLOCATE [PREPARE], EXPLAIN [ANALYZE] with options and FORMAT, DESCRIBE/SHOW tables/all tables/a query, SUMMARIZE. Depends on: E05.31. Tests: test/sql/peg_parser/parser/prepare_statement.test, test/sql/peg_parser/parser/show_table.test, test/sql/show_select, test/sql/explain. Done when: those tests pass.

- **E05.45** Upstream: extension/autocomplete/transformer/transform_transaction.cpp, extension/autocomplete/transformer/transform_checkpoint.cpp, extension/autocomplete/transformer/transform_vacuum.cpp, extension/autocomplete/transformer/transform_analyze.cpp, src/parser/transform/statement/transform_transaction.cpp, src/parser/transform/statement/transform_checkpoint.cpp, src/parser/transform/statement/transform_vacuum.cpp. Loup: source/parser/peg/transformer/transform_transaction.loup (and siblings). BEGIN/START TRANSACTION [READ ONLY|READ WRITE], COMMIT/END, ROLLBACK/ABORT, [FORCE] CHECKPOINT [db], VACUUM [ANALYZE] [table (cols)], ANALYZE. Depends on: E05.26. Tests: test/sql/peg_parser/transformer/transaction_statement.test, test/sql/peg_parser/parser/analyze_vacuum.test, test/sql/vacuum. Done when: those tests pass.

### E05.s6 · Parser entry points and libpg_query parity (2027-06-19 to 2027-07-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.46 | Parser::ParseQuery on the PEG parser | feature | p1 | wi_PDC51XYXMYKR |
| E05.47 | Tokenize for highlighting, keyword API and the Parse* helpers | feature | p1 | wi_JZ6AVW1W7JNR |
| E05.48 | Syntax errors: text and position as the default v1.5.6 parser | feature | p1 | wi_J5XVCS8HS0QT |
| E05.49 | Parser-level semantic errors of the libpg_query grammar | feature | p1 | wi_RYVHM95EYW55 |
| E05.50 | Close the PEG grammar gaps against the reference default parser | feature | p1 | wi_69N5FXQKGKNM |
| E05.51 | Autocomplete extension: sql_auto_complete and the PEG table functions | feature | p2 | wi_C2QY6KW80X8Y |
| E05.52 | Parser extension hooks for in-tree use | feature | p3 | wi_EMY6FYGCXSJX |
| E05.53 | libpg_query and its transformer are not ported | task | p2 | wi_64CGJ96V4R1Z |

- **E05.46** Upstream: src/parser/parser.cpp, src/include/duckdb/parser/parser_options.hpp, src/include/duckdb/parser/parser_extension.hpp. Loup: source/parser/parser.loup. The PEG parser is the only parser (D3): ParseQuery strips Unicode spaces outside strings and comments, tokenizes, splits statements, transforms each and assembles stmt_location/stmt_length, the per-statement query text and CreateInfo.sql as both upstream paths do; empty statements are skipped. allow_parser_override_extension (default/fallback/strict) is accepted and reported like v1.5.6, and every value parses with the PEG parser. Depends on: E05.25. Tests: test/sql/parser/invisible_spaces.test, test/sql/peg_parser/parser/invisible_space.test, test/sql/peg_parser/transformer/statement_length.test, test/sql/peg_parser/enable_peg_parser.test. Done when: those tests pass.

- **E05.47** Upstream: src/parser/parser.cpp, src/include/duckdb/parser/simplified_token.hpp, src/include/duckdb/parser/tokens.hpp. Loup: source/parser/parser.loup. Parser::Tokenize and TokenizeError (SimplifiedToken stream the shell highlighter uses, E25), Parser::KeywordList and IsKeyword (duckdb_keywords(), E20, and KeywordHelper), and ParseExpressionList, ParseOrderList, ParseGroupByList, ParseUpdateList, ParseValuesList, ParseColumnList and ParseColumnDefinition used by the Relation API (E24), default macros (E06) and create_sort_key (E04): all on the PEG tokenizer and grammar instead of libpg_query. Depends on: E05.46. Tests: test/sql/keywords, test/sql/function/autocomplete. Done when: token categories for the shell tests equal the reference and the helpers pass their E24 tests.

- **E05.48** Upstream: third_party/libpg_query/scan.l, third_party/libpg_query/grammar/grammar.y. Loup: source/parser/peg/transformer/peg_transformer_factory.loup. v1.5.6 reports libpg_query's errors: "syntax error at or near X", "syntax error at end of input", "unterminated quoted string", "unterminated /* comment", "zero-length delimited identifier", trailing junk after numbers, at the byte position libpg_query gives, rendered by QueryErrorContext (E05.22). The PEG error token (furthest token reached) differs in places; map those cases. pg_err_pos_reset.test is the one test upstream skips in strict PEG mode; here it must pass. Depends on: E05.25, E05.22. Tests: test/sql/peg_parser/peg_syntax_error.test, test/sql/parser/test_long_error.test, test/sql/parser/pg_err_pos_reset.test, test/sql/error/incorrect_sql.test, test/sql/error/error_position.test. Done when: those tests pass and the differential run of E05.50 shows no error text or position difference.

- **E05.49** Upstream: third_party/libpg_query/grammar/statements/, third_party/libpg_query/grammar/grammar.cpp. Loup: source/parser/peg/transformer/. The grammar actions and src/parser/transform raise errors the PEG transformer must raise identically: "SELECT clause without selection list", "Expected a constant as type modifier", "Array size must be greater than 0", "Duplicate CTE name", "Start/Increment/Minvalue/Maxvalue/Owned by value should be passed at most once", "PIVOT statements without explicit IN clauses ...", "Unsupported comparison". List every ParserException of both sources and check each with a test statement. Depends on: E05.30, E05.45. Tests: test/sql/parser, test/sql/peg_parser. Done when: the list is in tests/unit/parser with one statement per error and all agree with the reference.

- **E05.50** Upstream: extension/autocomplete/grammar/statements/*.gram. Loup: source/parser/peg/grammar/. Run every statement of the suite (test/sql, test/extension, test/issues, test/fuzzer, test/optimizer) through the reference with its default parser and through loup-duckdb, compare accept/reject, error text and the AST (E05.56); fix grammar and transformer. Upstream CI runs the strict PEG config (test/configs/peg_parser_strict.json) with only core_functions and autocomplete loaded, so tests that require json, parquet, icu, tpch or tpcds have never been parsed by PEG upstream: expect gaps there. Depends on: E00, E05.48. Tests: test/sql/parser, test/sql/peg_parser, test/sql/json, test/sql/tpch, test/sql/tpcds. Done when: no statement in the suite differs from the reference default parser.

- **E05.51** Upstream: extension/autocomplete/autocomplete_extension.cpp, extension/autocomplete/include/autocomplete_extension.hpp. Loup: source/extension/autocomplete/autocomplete_extension.loup. sql_auto_complete(): suggestions from the matcher plus catalog names, types, settings, pragmas, functions and file names, ranked and cased like upstream; check_peg_parser(), enable_peg_parser() and disable_peg_parser(); statically linked, LOAD autocomplete a no-op (D7). The shell (E25) uses it for tab completion. Depends on: E05.9, E06, E20. Tests: test/sql/function/autocomplete. Done when: test/sql/function/autocomplete (22 files) passes unchanged.

- **E05.52** Upstream: src/include/duckdb/parser/parser_extension.hpp, src/parser/statement/extension_statement.cpp. Loup: source/parser/parser_extension.loup. ParserExtension parse_function/plan_function/parser_override with ExtensionStatement and the split-and-retry path of ParseQuery, kept for statically linked extensions. Depends on: E05.46. Tests: test/extension/loadable_parser_override.test. Done when: an in-tree test extension parses a custom statement through the hooks.

- **E05.53** Upstream: third_party/libpg_query/, src/parser/transform/helpers/nodetype_to_string.cpp. Loup: none. Record that libpg_query (Bison grammar, scanner, node types) and the code that walks its nodes are dropped under D3; src/parser/transform/ stays the behavioural reference, cited next to each PEG transformer item. NodetypeToString only names libpg_query nodes in "not implemented" errors that the PEG path cannot reach. Depends on: E05.50. Tests: test/sql/parser. Done when: no module under source/ refers to libpg_query.

### E05.s7 · Tests, differential oracle and performance (2027-07-17 to 2027-08-13)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E05.54 | Unit tests: tokenizer, grammar loader, matcher and transformer | task | p1 | wi_5VWVJBPE2QBJ |
| E05.55 | Sweep: test/sql/parser, test/sql/peg_parser and test/sql/keywords pass unchanged | task | p1 | wi_Q6HHNV09KNT8 |
| E05.56 | AST oracle: parse results equal the reference | task | p1 | wi_QJH5MDEQHHM6 |
| E05.57 | Parser fuzz parity | task | p2 | wi_F39ZHCWE26GG |
| E05.58 | Performance: parse and transform time against the reference | task | p2 | wi_N8PZEWQTJ45A |
| E05.59 | Leak check: parsing in a long-running process | task | p2 | wi_495BVEBQBJ4T |

- **E05.54** Upstream: extension/autocomplete/. Loup: tests/unit/parser/. Token streams for every scan.l edge case, rule-level matcher tests (accept, reject, furthest position), transformer tests per grammar file, and the rule-coverage check of E05.2 in CI. Depends on: E00. Tests: test/sql/peg_parser. Done when: tests/unit/parser passes on both lanes.

- **E05.55** Upstream: src/parser/. Loup: source/parser/. test/sql/parser (29 files), test/sql/peg_parser (61) and test/sql/keywords (2). The require autocomplete and call enable_peg_parser() lines of the peg_parser tests must succeed (static extension, D7). Depends on: E07, E09. Tests: test/sql/parser, test/sql/peg_parser, test/sql/keywords. Done when: every file the reference passes, passes.

- **E05.56** Loup: tools/oracle/ast_diff. For SELECT statements compare loup-duckdb's serialized AST with the reference's json_serialize_sql() (it only serialises SELECT); for other statements compare what the reference exposes (duckdb_views().sql, duckdb_tables().sql, duckdb_functions() macro text, EXPLAIN of the bound plan) and run query verification (ToString, Copy and Serialize round-trips, E35) on loup-duckdb. Uses the differential harness of E00. Depends on: E00, E22, E35. Tests: test/sql/parser, test/sql/peg_parser, test/sql/select. Done when: the oracle runs over the whole suite and reports per statement.

- **E05.57** Upstream: third_party/libpg_query/. Loup: tools/oracle/parse_fuzz. Feed the fuzzer corpora and mutated suite statements to the reference default parser and to loup-duckdb; compare accept/reject, error class, text and position. Depends on: E05.56. Tests: test/fuzzer/sqlsmith, test/fuzzer/afl, test/fuzzer/duckfuzz, test/fuzzer/pedro, test/fuzzer/public. Done when: no differences on the corpora, and none in 10^6 mutated statements.

- **E05.58** Upstream: extension/autocomplete/. Loup: source/parser/peg/. Time tokenize + match + transform over the 22 TPC-H and 99 TPC-DS query texts, a 10,000-row VALUES list and the giant query, against the reference default (libpg_query) parser; find backtracking blow-ups (the matcher has no memoisation). Depends on: E35. Tests: test/sql/parser/giant_query.test_slow, benchmark/micro/view/many_values.benchmark, benchmark/tpch, benchmark/tpcds. Done when: total parse time is within 2x of the reference (proposed factor) and no statement of the suite takes more than 10x its reference time.

- **E05.59** Upstream: extension/autocomplete/transformer/. Loup: source/parser/. Parse and transform every statement of test/sql 100 times in one native process under tools/leakcheck (E35), including statements that fail; parse-result arenas, matcher state and ASTs must be released. Depends on: E35. Tests: test/sql/parser. Done when: no memory growth between the 10th and the 100th pass.

## E06 Catalog: schemas, entries, dependencies, default views

2027-03-01 to 2027-06-25 · `wi_VV6AT0E69CWG`

### E06.s1 · Design and catalog core (2027-03-01 to 2027-03-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E06.1 | Design: catalog object model, version chains and locking in Loup | task | p1 | wi_52JHP3P3YBJV |
| E06.2 | CatalogEntry base and lookup structures | feature | p1 | wi_EA588N39C2SA |
| E06.3 | CatalogSet: MVCC versioned entries | feature | p1 | wi_7A21Q07DZ8KH |
| E06.4 | Catalog: lookup over the search path, errors and extension hints | feature | p1 | wi_Y6VX2GWKHKTJ |
| E06.5 | DuckCatalog and the entry retriever | feature | p1 | wi_FRXFH957NHKC |
| E06.6 | Search path, USE and schema settings | feature | p1 | wi_SJPB2DGZN5G1 |

- **E06.1** Upstream: src/include/duckdb/catalog/. Loup: source/catalog/. Entries form a class hierarchy with virtual dispatch (CatalogEntry, InCatalogEntry, StandardEntry, SchemaCatalogEntry/DuckSchemaEntry, TableCatalogEntry/DuckTableEntry, ...). Each name holds a version chain: the newest entry owns its predecessor (child) and points back to its parent, a cycle under Loup reference counting; dropped and altered versions must stay alive until no transaction can see them, and the binder and plans hold references across that time. Fix: who owns versions, how back-links are kept without cycles (index or weak reference), how entries are referenced from plans, and the catalog_lock / CatalogSet mutexes on the E01 platform primitives. Depends on: E01, E15. Tests: test/sql/catalog/drop_create_rollback.test. Done when: the decisions are in the module header of source/catalog/catalog_set.loup and a prototype create/alter/drop/rollback cycle frees every version natively.

- **E06.2** Upstream: src/catalog/catalog_entry.cpp, src/include/duckdb/catalog/standard_entry.hpp, src/include/duckdb/catalog/catalog_entry_map.hpp, src/catalog/entry_lookup_info.cpp, src/catalog/catalog_transaction.cpp, src/catalog/similar_catalog_entry.cpp, src/include/duckdb/catalog/catalog_entry/list.hpp, src/include/duckdb/catalog/catalog_entry/table_column_type.hpp. Loup: source/catalog/catalog_entry.loup (and siblings). Entry fields (oid, timestamp, deleted, temporary, internal, comment, tags, dependencies), GetInfo/ToSQL/Copy/AlterEntry defaults and their "not supported" errors, the case-insensitive entry map, EntryLookupInfo, CatalogTransaction, and the similarity score behind "Did you mean". Depends on: E06.1, E05. Tests: test/sql/catalog/did_you_mean.test, test/sql/catalog/case_insensitive_operations.test. Done when: those tests pass.

- **E06.3** Upstream: src/catalog/catalog_set.cpp. Loup: source/catalog/catalog_set.loup. CreateEntry/AlterEntry/RenameEntry/DropEntry as new versions, visibility by transaction id and start time, write-write conflicts with the reference message ("Catalog write-write conflict on create with \"x\""), commit and undo hooks called by the undo buffer (E15), CommitDrop, cleanup, default-entry generation on first lookup, Scan variants and ownership changes. Depends on: E06.2, E15. Tests: test/sql/catalog/drop_create_rollback.test, test/sql/catalog/test_if_not_exists.test, test/sql/catalog/dependencies/test_concurrent_drop.test, test/sql/catalog/dependencies/test_concurrent_alter.test, test/sql/catalog/dependencies/test_concurrent_rename.test_slow, test/sql/catalog/dependencies/test_concurrent_schema_creation.test. Done when: those tests pass and unit tests interleave transactions over one name.

- **E06.4** Upstream: src/catalog/catalog.cpp. Loup: source/catalog/catalog.loup. GetEntry/TryLookupEntry across catalogs and schemas of the search path, the Create* forwarding functions, DropEntry and Alter, ambiguity and default-table checks, and the error texts: "Table with name x does not exist!" plus "Did you mean" candidates from every schema, and CreateMissingEntryException with extension hints ("... but it exists in the json extension"). With static extensions (D7) the hint text still matches the reference for out-of-tree names, and in-tree names never need autoloading. Depends on: E06.3, E06.6. Tests: test/sql/catalog/test_catalog_errors.test, test/sql/catalog/test_extension_suggestion.test, test/sql/catalog/test_querying_from_detached_catalog.test, test/sql/catalog/issue_9459.test. Done when: those tests pass.

- **E06.5** Upstream: src/catalog/duck_catalog.cpp, src/catalog/catalog_entry_retriever.cpp. Loup: source/catalog/duck_catalog.loup, source/catalog/catalog_entry_retriever.loup. DuckCatalog::Initialize (main schema, the default schemas, system and temp catalogs), CreateSchema and DropSchema, scans, size and storage hand-off to E13; CatalogEntryRetriever with its callback that records dependencies while binding. Depends on: E06.4, E13. Tests: test/sql/catalog/test_schema.test, test/sql/catalog/test_standard_schema.test, test/sql/catalog/test_unicode_schema.test. Done when: those tests pass.

- **E06.6** Upstream: src/catalog/catalog_search_path.cpp. Loup: source/catalog/catalog_search_path.loup. Parsing of search_path values with quoting and catalog.schema entries, implicit temp/system/main entries, USE, SET schema/search_path validation errors, GetCatalogsForSchema, preserve_identifier_case. Depends on: E06.2. Tests: test/sql/catalog/test_set_search_path.test, test/sql/catalog/test_set_schema.test, test/sql/settings/set_schema_temp_main.test, test/sql/settings/drop_set_schema.test, test/sql/settings/setting_preserve_identifier_case.test, test/sql/catalog/case_insensitive_using.test. Done when: those tests pass.

### E06.s2 · Catalog entries (2027-03-24 to 2027-04-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E06.7 | Schema entries | feature | p1 | wi_WZQNJX89EN54 |
| E06.8 | Table entries and generated-column dependencies | feature | p1 | wi_021DADAY80TJ |
| E06.9 | DuckTableEntry: ALTER TABLE on the catalog side | feature | p1 | wi_K99J3KQ7Y0Z8 |
| E06.10 | View, sequence and type entries | feature | p1 | wi_BVNTZJG6NJ68 |
| E06.11 | Macro and function entries | feature | p1 | wi_37PGCEEM7AZH |
| E06.12 | Index entries | feature | p1 | wi_VFJAN6RQ4KDB |
| E06.13 | Coordinate system entries | feature | p3 | wi_Y29KY3QR3WGT |

- **E06.7** Upstream: src/catalog/catalog_entry/schema_catalog_entry.cpp, src/catalog/catalog_entry/duck_schema_entry.cpp. Loup: source/catalog/catalog_entry/duck_schema_entry.loup. One CatalogSet per entry kind, create with ON CONFLICT (error, ignore, replace) and the "already exists" texts, foreign-key bookkeeping on the referenced table when a table with FKs is created or dropped, lookup with similar-entry search, drop with type check ("Existing object x is of type Table, trying to drop type View"). Depends on: E06.3. Tests: test/sql/catalog/test_schema_conflict.test, test/sql/create/create_or_replace.test, test/sql/alter/rename_schema. Done when: those tests pass.

- **E06.8** Upstream: src/catalog/catalog_entry/table_catalog_entry.cpp, src/catalog/catalog_entry/column_dependency_manager.cpp. Loup: source/catalog/catalog_entry/table_catalog_entry.loup, source/catalog/catalog_entry/column_dependency_manager.loup. Columns and constraints, ToSQL/ColumnsToSQL (what duckdb_tables().sql and EXPORT DATABASE print, with quoting and constraint order), primary key lookup, virtual and rowid columns, update-constraint binding hooks; dependencies between generated columns and the errors when dropping or renaming a referenced column. Depends on: E06.2, E05. Tests: test/sql/catalog/table, test/sql/catalog/test_quoted_column_name.test, test/sql/catalog/test_incorrect_table_creation.test, test/sql/generated_columns. Done when: those tests pass.

- **E06.9** Upstream: src/catalog/catalog_entry/duck_table_entry.cpp. Loup: source/catalog/catalog_entry/duck_table_entry.loup. Each alter produces a new table entry over new or shared storage: rename table/column, add/drop column and struct field, set/drop default, set/drop NOT NULL, change type with USING, add primary key, add/drop foreign key, set comment, partitioned/sorted-by options; constraint index remapping after a dropped column, dependency checks, rollback and commit hooks. Storage changes are E13/E16. Depends on: E06.8, E13, E16. Tests: test/sql/alter/add_col, test/sql/alter/drop_col, test/sql/alter/rename_col, test/sql/alter/alter_type, test/sql/alter/alter_col, test/sql/alter/default, test/sql/alter/struct, test/sql/alter/list, test/sql/alter/map, test/sql/alter/add_pk, test/sql/alter/rename_table. Done when: those directories pass.

- **E06.10** Upstream: src/catalog/catalog_entry/view_catalog_entry.cpp, src/catalog/catalog_entry/sequence_catalog_entry.cpp, src/catalog/catalog_entry/type_catalog_entry.cpp. Loup: source/catalog/catalog_entry/view_catalog_entry.loup (and siblings). Views: stored query, aliases, names and types bound at creation and refreshed for dependent views, ToSQL. Sequences: nextval/currval state under transactions (usage recorded for the WAL), INCREMENT/MIN/MAX/START/CYCLE and the overflow errors ("nextval: reached maximum value of sequence"). Types: user types and enums with ToSQL. Depends on: E06.2, E15. Tests: test/sql/catalog/view, test/sql/catalog/sequence, test/sql/alter/rename_view, test/sql/types/test_user_type_errors_18452.test, test/sql/types/type. Done when: those tests pass.

- **E06.11** Upstream: src/catalog/catalog_entry/macro_catalog_entry.cpp, src/include/duckdb/catalog/catalog_entry/scalar_macro_catalog_entry.hpp, src/include/duckdb/catalog/catalog_entry/table_macro_catalog_entry.hpp, src/catalog/catalog_entry/scalar_function_catalog_entry.cpp, src/catalog/catalog_entry/aggregate_function_catalog_entry.cpp, src/catalog/catalog_entry/table_function_catalog_entry.cpp, src/catalog/catalog_entry/pragma_function_catalog_entry.cpp, src/catalog/catalog_entry/copy_function_catalog_entry.cpp, src/include/duckdb/catalog/catalog_entry/function_entry.hpp, src/include/duckdb/catalog/catalog_entry/collate_catalog_entry.hpp. Loup: source/catalog/catalog_entry/macro_catalog_entry.loup (and siblings). Scalar and table macros with overloads and ToSQL, function entries holding function sets (with the AlterInfo that adds overloads), descriptions/examples metadata for duckdb_functions(), collations. Depends on: E06.2, E18. Tests: test/sql/catalog/function. Done when: test/sql/catalog/function (32 files) passes.

- **E06.12** Upstream: src/catalog/catalog_entry/index_catalog_entry.cpp, src/catalog/catalog_entry/duck_index_entry.cpp. Loup: source/catalog/catalog_entry/duck_index_entry.loup. Index info (type, constraint type, expressions, column ids, options), ToSQL, the link to the storage index (E17) and its cleanup on drop and rollback. Depends on: E06.2, E17. Tests: test/sql/create/create_index_on_issue_13643.test, test/sql/create/create_using_index.test, test/sql/index/create_index_options.test. Done when: those tests pass.

- **E06.13** Upstream: src/include/duckdb/catalog/catalog_entry/coordinate_system_catalog_entry.hpp, src/catalog/default/default_coordinate_systems.cpp. Loup: source/catalog/catalog_entry/coordinate_system_catalog_entry.loup. Built-in coordinate reference systems used by GEOMETRY CRS (E03) and the duckdb_coordinate_systems() table function. Depends on: E03, E20, E05. Tests: test/sql/types/geo. Done when: duckdb_coordinate_systems() equals the reference row for row.

### E06.s3 · Dependencies (2027-04-16 to 2027-05-09)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E06.14 | Dependency model and dependency entries | feature | p1 | wi_S7E63CW39SHQ |
| E06.15 | DependencyManager | feature | p1 | wi_J4X4F35Z1R18 |

- **E06.14** Upstream: src/include/duckdb/catalog/dependency.hpp, src/catalog/dependency_list.cpp, src/catalog/dependency_catalog_set.cpp, src/catalog/catalog_entry/dependency/dependency_entry.cpp, src/catalog/catalog_entry/dependency/dependency_subject_entry.cpp, src/catalog/catalog_entry/dependency/dependency_dependent_entry.cpp. Loup: source/catalog/dependency_list.loup, source/catalog/catalog_entry/dependency/. Dependencies stored as catalog entries under mangled names (type, schema, name), subject and dependent sides with flags (blocking, automatic, ownership), the logical dependency list collected while binding. Depends on: E06.3. Tests: test/sql/catalog/dependencies/test_schema_dependency.test. Done when: unit tests create, scan and remove both sides of a dependency.

- **E06.15** Upstream: src/catalog/dependency_manager.cpp. Loup: source/catalog/dependency_manager.loup. AddObject, DropObject with CASCADE (and RESTRICT errors whose text lists the dependents exactly as upstream: "Cannot drop entry x because there are entries that depend on it"), AlterObject (rename and re-point), ownership (ALTER SEQUENCE OWNED BY), reordering for checkpoints, scan for duckdb_dependencies(). Depends on: E06.14. Tests: test/sql/catalog/dependencies, test/sql/catalog/comment_on_dependencies.test. Done when: test/sql/catalog/dependencies (25 files) passes.

### E06.s4 · Default objects (2027-05-10 to 2027-06-01)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E06.16 | Default generator, schemas and system views | feature | p1 | wi_V14XDQ9G4AGP |
| E06.17 | Default types and type-modifier binding | feature | p1 | wi_88Z1R6CB7MKV |
| E06.18 | Default macros and table macros | feature | p1 | wi_TN85RB9NJXHE |

- **E06.16** Upstream: src/catalog/default/default_generator.cpp, src/catalog/default/default_schemas.cpp, src/catalog/default/default_views.cpp. Loup: source/catalog/default/default_views.loup (and siblings). Lazily created pg_catalog and information_schema schemas and the views in them, kept as the upstream SQL text verbatim (sqlite_master, duckdb_* views, pg_class, pg_attribute, ... information_schema.columns); they bind through E07 when first looked up. Depends on: E06.5, E05. Tests: test/sql/pg_catalog, test/sql/catalog/information_schema_read_only.test. Done when: test/sql/pg_catalog passes.

- **E06.17** Upstream: src/catalog/default/default_types.cpp. Loup: source/catalog/default/default_types.loup. Built-in type names and aliases (INT4, BPCHAR, STRING, ...) resolved through the catalog, with the bind functions for modifiers: DECIMAL width/scale defaults and errors, VARCHAR(n) ignored length, TIMESTAMP precision variants, GEOMETRY CRS, ENUM/STRUCT/MAP/UNION constructors. Depends on: E03, E06.5. Tests: test/sql/types/decimal, test/sql/types/test_typeof.test, test/sql/types/alias. Done when: those tests pass.

- **E06.18** Upstream: src/catalog/default/default_functions.cpp, src/catalog/default/default_table_functions.cpp. Loup: source/catalog/default/default_functions.loup, source/catalog/default/default_table_functions.loup. The built-in SQL macros (pg_catalog compatibility functions, list helpers, ...) and table macros kept as upstream SQL text, parsed with Parser::ParseExpressionList (E05) on first use, with their named-parameter defaults. Depends on: E06.5, E05. Tests: test/sql/pg_catalog/system_functions.test, test/sql/catalog/function/information_schema_macro.test. Done when: duckdb_functions() lists the same macros with the same definitions as the reference.

### E06.s5 · Persistence, catalog features and measures (2027-06-02 to 2027-06-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E06.19 | COMMENT ON, temporary objects and OID stability | feature | p2 | wi_2SJR07GBSR6H |
| E06.20 | Catalog serialization for checkpoints and the WAL | feature | p1 | wi_A6623G9DH4Z5 |
| E06.21 | Unit tests: catalog sets, dependencies and search path | task | p1 | wi_YMFP7K7E54T9 |
| E06.22 | Sweep: test/sql/catalog passes unchanged | task | p1 | wi_FECZT1RAWG2G |
| E06.23 | Sweep: test/sql/pg_catalog passes unchanged | task | p1 | wi_QBS3BE2RV1CN |
| E06.24 | Sweep: test/sql/alter and test/sql/create, catalog side | task | p2 | wi_5BQGTYEETRYT |
| E06.25 | Performance: catalog-heavy workloads | task | p2 | wi_2NEGH1EFSFDN |
| E06.26 | Leak check: DDL in long-running sessions | task | p2 | wi_S2AF6WC1KDQB |

- **E06.19** Upstream: src/include/duckdb/catalog/catalog_entry.hpp, src/include/duckdb/catalog/catalog_set.hpp. Loup: source/catalog/catalog_entry.loup. Comments on every entry kind and on columns through SetCommentInfo/SetColumnCommentInfo, the temp catalog and its visibility, OIDs that stay the same across ALTER and checkpoints as upstream assigns them. Depends on: E06.9, E06.10. Tests: test/sql/catalog/comment_on.test, test/sql/catalog/comment_on_column.test, test/sql/catalog/comment_on_extended.test, test/sql/catalog/comment_on_pg_description.test, test/sql/catalog/test_alter_oid_stability.test, test/sql/catalog/test_temporary.test, test/sql/pragma/test_show_tables_temp_views.test. Done when: those tests pass.

- **E06.20** Upstream: src/storage/serialization/serialize_create_info.cpp, src/storage/serialization/serialize_constraint.cpp, src/storage/serialization/serialize_dependency.cpp, src/include/duckdb/storage/serialization/create_info.json, src/include/duckdb/storage/serialization/constraint.json, src/include/duckdb/storage/serialization/dependency.json. Loup: source/catalog/. Every entry kind turns into the CreateInfo the checkpoint and WAL write (GetInfo) and back, in the field order of the generated serializers (E02), for each serialization version the storage versions 64 to 68 use; catalog bytes in a checkpoint equal the reference's. Depends on: E02, E13. Tests: test/sql/storage/catalog, test/sql/catalog/comment_on_wal.test. Done when: those tests pass and a checkpointed catalog with one entry of each kind is byte-identical to the reference file (E13 checker).

- **E06.21** Upstream: src/catalog/. Loup: tests/unit/catalog/. Visibility and conflicts of CatalogSet across interleaved transactions (create/alter/drop/rollback), dependency graph cascades and blocked drops, search-path parsing round trips, entry version cleanup. Depends on: E00, E15. Tests: test/sql/catalog/dependencies. Done when: tests/unit/catalog passes on both lanes.

- **E06.22** Upstream: src/catalog/. Loup: source/catalog/. All 119 files of test/sql/catalog, including dependencies (25), function (32), sequence (7), table (10) and view (14). Depends on: E07, E09, E16. Tests: test/sql/catalog. Done when: every file the reference passes, passes.

- **E06.23** Upstream: src/catalog/default/. Loup: source/catalog/default/. All 18 files, including sqlalchemy.test and the slow pg_proc test. Depends on: E20. Tests: test/sql/pg_catalog. Done when: every file the reference passes, passes.

- **E06.24** Upstream: src/catalog/catalog_entry/. Loup: source/catalog/catalog_entry/. test/sql/alter (107 files) and test/sql/create (16) together with E16, which owns the execution side. Depends on: E16. Tests: test/sql/alter, test/sql/create. Done when: every file the reference passes, passes.

- **E06.25** Upstream: src/catalog/. Loup: source/catalog/. ALTER TABLE ADD COLUMN in a loop, creating and looking up 10,000 tables and views, and binder lookups of wide schemas, against the reference. Depends on: E35. Tests: benchmark/micro/catalog/add_column_empty.benchmark, test/sql/catalog/table/test_many_columns.test. Done when: within 2x of the reference (proposed factor).

- **E06.26** Upstream: src/catalog/. Loup: source/catalog/. Native leak check (tools/leakcheck, E35) of 10,000 create/alter/drop cycles with rollbacks and concurrent readers: old versions, dependency entries and default entries are freed once no transaction can see them. Depends on: E35. Tests: test/sql/catalog/dependencies/test_concurrent_alter.test. Done when: no memory growth between cycle 1,000 and cycle 10,000.

## E07 Binder and logical planner

2027-03-15 to 2027-09-24 · `wi_FDQNK3JV5J7G`

### E07.s1 · Loup design, planner entry, binder core and bindings (2027-03-15 to 2027-04-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.1 | Design: bound expression and logical operator trees in Loup | task | p1 | wi_AFK6P49YY51M |
| E07.2 | Design: binder object graph, container order and recursion limits | task | p1 | wi_QN0PSYV9C99Q |
| E07.3 | Planner entry and Binder core | feature | p1 | wi_V7J4Q8D57MXP |
| E07.4 | BindContext, bindings and column lookup | feature | p1 | wi_WRY7TZNDQJ2M |

- **E07.1** Upstream: src/include/duckdb/planner/expression.hpp, src/include/duckdb/planner/logical_operator.hpp, src/include/duckdb/planner/logical_operator_visitor.hpp, src/include/duckdb/planner/expression_iterator.hpp. Loup: source/planner/expression.loup, source/planner/logical_operator.loup. Decide how the C++ class trees (Expression with ExpressionClass/ExpressionType and Cast<T>, LogicalOperator with virtual ResolveTypes/GetColumnBindings/ParamsToString) become Loup classes, and how unique_ptr trees are rewritten in place: upstream replaces a child through a unique_ptr<Expression>& slot (VisitReplace, EnumerateChildren), while Loup lists are values that must be stored back and natively a downcast of a field is a borrow that dies when the field is overwritten. Also Copy() (deep copy), Equals and Hash (used by CSE and expression maps, so Hash must equal upstream where iteration order depends on it), and reference<>/optional_ptr pointers into trees. Depends on: E02, E03. Done when: a design note in specs/ is accepted and a prototype (BoundColumnRef, BoundFunction, LogicalFilter, LogicalProjection with a replace-in-place visitor) passes unit tests in tests/unit/planner/ both under loup test and natively.

- **E07.2** Upstream: src/include/duckdb/planner/binder.hpp, src/include/duckdb/planner/bind_context.hpp, src/include/duckdb/planner/table_binding.hpp. Loup: source/planner/binder.loup. Binders form a parent chain (shared_ptr<Binder>, child binders per subquery, CTE bind states shared between binders, correlated columns moved up the chain); map that onto Loup ownership without cycles. List every place the binder iterates an unordered or case-insensitive container whose order is user-visible (BindContext using_columns, star expansion selected_set, TableBinding name_map, candidate lists in errors) and reproduce the libstdc++ order there (the reference is a Linux libstdc++ build). Deep recursion: Binder::IncreaseDepth and ExpressionBinder::StackCheck raise "Max expression depth limit of %lld exceeded. Use "SET max_expression_depth TO x" to increase the maximum expression depth." at the same depth as upstream, and the Loup stack must not overflow first. Depends on: E02, E06. Tests: test/sql/parser/expression_depth_limit.test, test/sql/parser/giant_query.test_slow. Done when: the design note is accepted and both tests pass.

- **E07.3** Upstream: src/planner/planner.cpp, src/planner/binder.cpp, src/include/duckdb/planner/bound_statement.hpp, src/include/duckdb/planner/bound_tokens.hpp, src/include/duckdb/planner/logical_tokens.hpp, src/include/duckdb/planner/extension_callback.hpp, src/include/duckdb/planner/planner_extension.hpp. Loup: source/planner/planner.loup, source/planner/binder.loup. Planner::CreatePlan (binding phase timing for the profiler, PARAMETER_NOT_RESOLVED gives one "unknown" column, operator-extension fallback, CheckTreeDepth, DecorrelateIndependent), PrepareSQLStatement, statement properties (read/modified databases, requires valid transaction, return type, always_require_rebind), Binder::Bind dispatch per statement/node/tableref, table index generation, bound views, replacement-scan registry and BindReturning. Depends on: E05, E06, E07.1, E07.2. Tests: test/sql/binder/separate_schema_tables.test, test/sql/binder/table_view_alias.test. Done when: SELECT over tables and views plans with the same names, types and statement properties as the reference.

- **E07.4** Upstream: src/planner/bind_context.cpp, src/planner/table_binding.cpp, src/planner/binding_alias.cpp, src/include/duckdb/planner/column_binding.hpp, src/include/duckdb/planner/column_binding_map.hpp. Loup: source/planner/bind_context.loup, source/planner/table_binding.loup. Table, entry, dummy (macro/lambda) and CTE bindings; catalog.schema.table aliases; USING column sets; positional references (#1); generated-column expansion; virtual columns (rowid); ambiguity and not-found errors with "Candidate bindings" and did-you-mean suggestions, which must match upstream text and order. Depends on: E07.3. Tests: test/sql/binder/test_case_insensitive_binding.test, test/sql/binder/missing_column_error.test, test/sql/binder/alias_qualification_errors.test, test/sql/catalog/case_insensitive_binder.test, test/sql/catalog/did_you_mean.test, test/sql/select/test_schema_reference.test. Done when: the named tests pass unchanged.

### E07.s2 · Bound expressions and logical operators (2027-04-05 to 2027-04-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.5 | Bound expressions: base, references, operators, expression iterator | feature | p1 | wi_F9368YM554ZW |
| E07.6 | Bound expressions: functions, aggregates, windows, casts, lambdas, nullability | feature | p1 | wi_5321NGV5Q23F |
| E07.7 | LogicalOperator base, visitor and deep copy | feature | p1 | wi_KBHMA448E9J4 |
| E07.8 | Logical operators: scans, joins, aggregates, ordering, set operations, CTEs | feature | p1 | wi_KJ1QRFC5A0FH |
| E07.9 | Logical operators: DML, DDL and utility | feature | p1 | wi_P3A2M99A0CDC |
| E07.10 | Plan verification: serializer round trip and verification configs | task | p1 | wi_S4T5F0PSZSW9 |

- **E07.5** Upstream: src/planner/expression.cpp, src/planner/expression_iterator.cpp, src/planner/expression/bound_between_expression.cpp, src/planner/expression/bound_case_expression.cpp, src/planner/expression/bound_columnref_expression.cpp, src/planner/expression/bound_comparison_expression.cpp, src/planner/expression/bound_conjunction_expression.cpp, src/planner/expression/bound_constant_expression.cpp, src/planner/expression/bound_expanded_expression.cpp, src/planner/expression/bound_expression.cpp, src/planner/expression/bound_operator_expression.cpp, src/planner/expression/bound_parameter_expression.cpp, src/planner/expression/bound_reference_expression.cpp, src/planner/expression/bound_subquery_expression.cpp, src/planner/expression/bound_unnest_expression.cpp, src/include/duckdb/planner/expression/bound_default_expression.hpp, src/include/duckdb/planner/expression/bound_parameter_data.hpp, src/include/duckdb/planner/expression/list.hpp. Loup: source/planner/expression/. Each class with ToString (the text EXPLAIN prints, e.g. "(a + 1)", "#0", "CAST(...)"), Equals, Hash, Copy, IsFoldable/IsVolatile/CanThrow/IsScalar, and the generated (de)serializers from E02; ExpressionIterator child enumeration and replacement for every class. Depends on: E07.1, E02. Tests: test/sql/explain/test_explain.test. Done when: unit tests in tests/unit/planner/ show ToString, Hash and Equals equal to recorded upstream values for every class, and Copy is Equals to the original.

- **E07.6** Upstream: src/planner/expression/bound_function_expression.cpp, src/planner/expression/bound_aggregate_expression.cpp, src/planner/expression/bound_window_expression.cpp, src/planner/expression/bound_cast_expression.cpp, src/planner/expression/bound_lambda_expression.cpp, src/planner/expression/bound_lambdaref_expression.cpp, src/planner/expression_nullability.cpp. Loup: source/planner/expression/. Function and aggregate expressions carry bind data and must (de)serialize through the function serializer; BoundCastExpression::AddCastToType decides when a cast is elided, when TRY_CAST is kept and how parameters get their type; window frames (ROWS/RANGE/GROUPS, EXCLUDE, ORDER BY arguments) print and compare exactly; NotNullExpressionAnalyzer (used by top-N window elimination). Depends on: E07.5, E18. Tests: test/sql/explain/test_explain.test. Done when: unit tests in tests/unit/planner/ pass and EXPLAIN text for function, cast and window expressions equals the reference on the E08 parity corpus.

- **E07.7** Upstream: src/planner/logical_operator.cpp, src/planner/logical_operator_visitor.cpp, src/planner/logical_operator_deep_copy.cpp. Loup: source/planner/logical_operator.loup, source/planner/logical_operator_visitor.loup. Column bindings and projection maps (MapBindings/MapTypes), ResolveOperatorTypes, estimated cardinality printed as "~N rows", ParamsToString for EXPLAIN, the visitor (VisitOperatorExpressions per operator type, VisitReplace for each bound expression class) and the deep copy that assigns fresh table indexes (used by the common-subplan and CTE optimizers). Depends on: E07.1, E07.5. Tests: test/sql/explain/test_explain.test. Done when: unit tests in tests/unit/planner/ cover visitor replacement and deep copy, and logical EXPLAIN of the explain tests matches the reference.

- **E07.8** Upstream: src/planner/operator/logical_get.cpp, src/planner/operator/logical_aggregate.cpp, src/planner/operator/logical_any_join.cpp, src/planner/operator/logical_column_data_get.cpp, src/planner/operator/logical_comparison_join.cpp, src/planner/operator/logical_cross_product.cpp, src/planner/operator/logical_cteref.cpp, src/planner/operator/logical_delim_get.cpp, src/planner/operator/logical_distinct.cpp, src/planner/operator/logical_dummy_scan.cpp, src/planner/operator/logical_empty_result.cpp, src/planner/operator/logical_expression_get.cpp, src/planner/operator/logical_filter.cpp, src/planner/operator/logical_join.cpp, src/planner/operator/logical_limit.cpp, src/planner/operator/logical_materialized_cte.cpp, src/planner/operator/logical_order.cpp, src/planner/operator/logical_positional_join.cpp, src/planner/operator/logical_projection.cpp, src/planner/operator/logical_recursive_cte.cpp, src/planner/operator/logical_sample.cpp, src/planner/operator/logical_set_operation.cpp, src/planner/operator/logical_top_n.cpp, src/planner/operator/logical_unconditional_join.cpp, src/planner/operator/logical_unnest.cpp, src/planner/operator/logical_window.cpp, src/include/duckdb/planner/operator/logical_cte.hpp, src/include/duckdb/planner/operator/list.hpp. Loup: source/planner/operator/. LogicalGet is the hard one: column_ids vs projection_ids, virtual columns, table filters, the hand-written (de)serialization that re-binds the table function, and ParamsToString "Table:", "Projections:", "Filters:". Set operations are n-ary (bound_children). Join conditions, mark index, duplicate-eliminated columns and delim flipping print exactly. Depends on: E07.7, E07.s8. Tests: test/sql/explain/test_explain_table_scan.test, test/sql/explain/test_explain.test. Done when: every operator here resolves types and bindings like upstream and logical EXPLAIN on the E08 parity corpus is byte-identical.

- **E07.9** Upstream: src/planner/operator/logical_copy_database.cpp, src/planner/operator/logical_copy_to_file.cpp, src/planner/operator/logical_create.cpp, src/planner/operator/logical_create_index.cpp, src/planner/operator/logical_create_table.cpp, src/planner/operator/logical_delete.cpp, src/planner/operator/logical_export.cpp, src/planner/operator/logical_extension_operator.cpp, src/planner/operator/logical_insert.cpp, src/planner/operator/logical_merge_into.cpp, src/planner/operator/logical_pragma.cpp, src/planner/operator/logical_prepare.cpp, src/planner/operator/logical_reset.cpp, src/planner/operator/logical_set.cpp, src/planner/operator/logical_simple.cpp, src/planner/operator/logical_update.cpp, src/planner/operator/logical_vacuum.cpp, src/include/duckdb/planner/operator/logical_create_secret.hpp, src/include/duckdb/planner/operator/logical_execute.hpp, src/include/duckdb/planner/operator/logical_explain.hpp, src/include/duckdb/planner/operator_extension.hpp. Loup: source/planner/operator/. COPY TO keeps its bind data and file options through (de)serialization; LogicalUpdate binds the extra columns needed for index and constraint checks (BindExtraColumns); LogicalVacuum carries the column list for ANALYZE; the extension operator hook stays available for built-in extensions only (D7). Depends on: E07.7. Tests: test/sql/explain/explain_all_statements.test. Done when: EXPLAIN of every statement kind in explain_all_statements.test matches the reference.

- **E07.10** Loup: source/planner/planner.loup. Planner::VerifyPlan serializes and deserializes every SELECT plan when verify_serializer is on (NOT_IMPLEMENTED is tolerated, other errors are not), with the generated serialize_logical_operator, serialize_expression and serialize_table_filter code from E02; LogicalOperator::Verify checks Copy/Equals/Hash consistency for every expression. Run the binder-owned suites under test/configs/enable_verification.json (which also runs the E35 statement verifiers). Depends on: E02, E07.8, E07.9, E35. Tests: test/sql/binder, test/sql/subquery, test/sql/cte, test/sql/setops, test/sql/pivot. Done when: those directories pass unchanged with verify_serializer on and under test/configs/enable_verification.json, with exactly the upstream skip list.

### E07.s3 · Expression binding (2027-04-27 to 2027-05-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.11 | ExpressionBinder core and clause binders | feature | p1 | wi_ZZGER22F1AYQ |
| E07.12 | Column references, struct dot paths and SQL value functions | feature | p1 | wi_9VVMMERDTKVM |
| E07.13 | Operators, comparisons, CASE, BETWEEN, casts, COLLATE, type expressions | feature | p1 | wi_100TGGVH6279 |
| E07.14 | Function call binding and overload resolution | feature | p1 | wi_X0JWP2QDPPJX |
| E07.15 | Implicit cast cost rules | feature | p1 | wi_SZPB4GEV76PJ |
| E07.16 | SELECT-list, GROUP BY, HAVING and QUALIFY binders | feature | p1 | wi_NMNFWKSEKXQ5 |
| E07.17 | Aggregate and window expression binding | feature | p1 | wi_X96PBPAEQA9F |
| E07.18 | Star expansion: *, COLUMNS(), EXCLUDE, REPLACE, RENAME, unpacked *COLUMNS | feature | p1 | wi_XDJPB8W0NMJ9 |
| E07.19 | Macros and lambdas | feature | p1 | wi_YGJJ21K89XC5 |
| E07.20 | UNNEST binding | feature | p1 | wi_4TPJ5W47KTBY |
| E07.21 | Parameters and prepared statements | feature | p1 | wi_VJKQHNFK4VH3 |

- **E07.11** Upstream: src/planner/expression_binder.cpp, src/planner/expression_binder/where_binder.cpp, src/planner/expression_binder/constant_binder.cpp, src/planner/expression_binder/check_binder.cpp, src/planner/expression_binder/alter_binder.cpp, src/planner/expression_binder/column_alias_binder.cpp, src/planner/expression_binder/insert_binder.cpp, src/planner/expression_binder/update_binder.cpp, src/planner/expression_binder/returning_binder.cpp, src/planner/expression_binder/relation_binder.cpp, src/planner/expression_binder/try_operator_binder.cpp, src/planner/expression_binder/index_binder.cpp. Loup: source/planner/expression_binder.loup, source/planner/expression_binder/. BindExpression dispatch, correlated-column fallback to parent binders (depth), error combination (CombineMissingColumns picks which error wins when several binders fail), NULL-type exchange to INTEGER for results, and the per-clause restrictions with their exact messages ("WHERE clause cannot contain aggregates!", "aggregate functions are not allowed in check constraints" and the rest). Depends on: E07.4, E07.5. Tests: test/sql/binder/alias_qualification_where.test, test/sql/binder/alias_where_side_effects.test, test/sql/binder/test_null_type_propagation.test, test/sql/binder/column_ref_as_alias.test. Done when: the named tests pass unchanged.

- **E07.12** Upstream: src/planner/binder/expression/bind_columnref_expression.cpp, src/planner/binder/expression/bind_positional_reference_expression.cpp. Loup: source/planner/binder/expression/bind_columnref_expression.loup. QualifyColumnName with many dots (catalog.schema.table.column.field... resolved against bindings, then struct_extract), implicit struct packing of a table alias (SELECT t FROM t), SQL value functions (current_date, current_timestamp, user and others) when no column matches, lambda parameter shadowing, and select-list alias references in WHERE/GROUP BY. Depends on: E07.11. Tests: test/sql/binder/test_implicit_struct_pack.test, test/sql/binder/test_alias.test, test/sql/select/test_multi_column_reference.test, test/sql/select/test_positional_reference.test, test/sql/parser/test_value_functions.test, test/sql/binder/test_postitional_ref_order_binding.test. Done when: the named tests pass unchanged.

- **E07.13** Upstream: src/planner/binder/expression/bind_between_expression.cpp, src/planner/binder/expression/bind_case_expression.cpp, src/planner/binder/expression/bind_cast_expression.cpp, src/planner/binder/expression/bind_collate_expression.cpp, src/planner/binder/expression/bind_comparison_expression.cpp, src/planner/binder/expression/bind_conjunction_expression.cpp, src/planner/binder/expression/bind_constant_expression.cpp, src/planner/binder/expression/bind_operator_expression.cpp, src/planner/binder/expression/bind_type_expression.cpp, src/planner/collation_binding.cpp. Loup: source/planner/binder/expression/, source/planner/collation_binding.loup. Comparison type resolution (BoundComparisonExpression::BindComparison: string literal vs number, integer literal types, decimal widths), collation propagation into comparisons and IN, COALESCE/IN operator typing, IS [NOT] DISTINCT FROM, GROUPING() and the collation callbacks (nocase, noaccent, ICU from E31). Depends on: E07.11, E18. Tests: test/sql/collate (24), test/sql/binder/integer_literal_binding.test, test/sql/binder/string_literal_binding.test, test/sql/binder/test_in_with_collate.test, test/sql/binder/similar_to.test, test/sql/binder/not_similar_to.test, test/sql/cast. Done when: the named binder tests and test/sql/collate pass unchanged (collations that need ICU once E31 is in).

- **E07.14** Upstream: src/function/function_binder.cpp, src/planner/binder/expression/bind_function_expression.cpp. Loup: source/function/function_binder.loup, source/planner/binder/expression/bind_function_expression.loup. BindFunctionFromArguments picks the overload with the lowest total implicit-cast cost and reports "Could not choose a best candidate function" / "No function matches the given name and argument types" with the candidate list exactly as upstream; varargs, ANY, templated and NULL arguments; bind and bind_expression callbacks; function chaining (x.f()); schema-qualified functions; json arrow operators vs lambdas. Depends on: E07.11, E07.15, E18. Tests: test/sql/binder/function_chaining_19035.test, test/sql/binder/test_function_chaining_alias.test, test/sql/parser/function_chaining.test, test/sql/function/generic. Done when: the named tests pass unchanged and error text for failed overloads equals the reference.

- **E07.15** Upstream: src/function/cast_rules.cpp. Loup: source/function/cast_rules.loup. ImplicitCast cost tables per source/target type (numeric ladders, VARCHAR literal casts, DECIMAL width rules, nested types, ENUM, the old_implicit_casting setting); costs are SQL-visible through overload resolution and can_cast_implicitly. Depends on: E03. Tests: test/sql/function/generic/can_cast_implicitly.test, test/sql/binder/old_implicit_cast.test, test/sql/binder/old_implicit_cast_template.test. Done when: a unit test in tests/unit/planner/ compares the full source x target cost matrix with one dumped from the reference build, and the named tests pass.

- **E07.16** Upstream: src/planner/expression_binder/base_select_binder.cpp, src/planner/expression_binder/select_binder.cpp, src/planner/expression_binder/select_bind_state.cpp, src/planner/expression_binder/projection_binder.cpp, src/planner/expression_binder/group_binder.cpp, src/planner/expression_binder/having_binder.cpp, src/planner/expression_binder/qualify_binder.cpp, src/planner/expression_binder/aggregate_binder.cpp. Loup: source/planner/expression_binder/. Group references by alias, by position and by expression; "column must appear in the GROUP BY clause or be used in an aggregate function"; HAVING without GROUP BY; QUALIFY over windows; aliases reused inside the same select list (incremental aliases). Depends on: E07.11. Tests: test/sql/binder/alias_qualification_group_by.test, test/sql/binder/alias_qualification_having.test, test/sql/binder/alias_qualification_qualify.test, test/sql/binder/alias_qualification_select_projection.test, test/sql/binder/group_by_incremental_alias.test, test/sql/binder/group_by_qualification.test, test/sql/binder/test_having_alias.test, test/sql/binder/test_select_clause_alias.test, test/sql/binder/column_value_alias_group.test, test/sql/binder/duplicate_alias.test. Done when: the named tests pass unchanged.

- **E07.17** Upstream: src/planner/binder/expression/bind_aggregate_expression.cpp, src/planner/binder/expression/bind_window_expression.cpp. Loup: source/planner/binder/expression/. Aggregates: DISTINCT, FILTER, ORDER BY arguments (dropped when the aggregate is order-insensitive or functionally dependent on the groups), percentile fractions negated for DESC, nested-aggregate and aggregate-in-WHERE errors. Windows: return type per window function, RANGE frame type checks, IGNORE NULLS, EXCLUDE, DISTINCT/ORDER BY arguments in windowed aggregates, window inside aggregate errors. Depends on: E07.16, E19, E12. Tests: test/sql/aggregate (with E19), test/sql/window (with E12). Done when: every binder error in test/sql/aggregate and test/sql/window matches upstream text.

- **E07.18** Upstream: src/planner/binder/expression/bind_star_expression.cpp, src/planner/binder/expression/bind_unpacked_star_expression.cpp. Loup: source/planner/binder/expression/bind_star_expression.loup. COLUMNS with a regex (regexp_full_match semantics, \1 renames through RE2 Extract), with a lambda, with a list; * SIMILAR TO; qualified t.*; struct.*; star in WHERE (BindWhereStarExpression); unpacked *COLUMNS inside function arguments. Depends on: E07.4, E28. Tests: test/sql/parser/test_columns.test, test/sql/parser/test_columns_lists.test, test/sql/parser/test_columns_order.test, test/sql/parser/test_columns_prepared.test, test/sql/parser/test_columns_unpacked.test, test/sql/parser/test_columns_where.test, test/sql/parser/columns_aliases.test, test/sql/parser/columns_issue9867.test, test/sql/parser/star_expression.test, test/optimizer/union_exclude.test. Done when: the named tests pass unchanged.

- **E07.19** Upstream: src/planner/binder/expression/bind_macro_expression.cpp, src/planner/binder/query_node/bind_table_macro_node.cpp, src/planner/binder/expression/bind_lambda.cpp. Loup: source/planner/binder/expression/, source/planner/binder/query_node/bind_table_macro_node.loup. Macro expansion with default and named parameters, overloaded macros, recursion detection, table macros; lambda binding with captures and index parameter, both arrow syntax (deprecated, warns) and lambda x: syntax; DummyBinding for parameters. Depends on: E07.14, E06. Tests: test/sql/catalog/function, test/sql/function/list/lambdas, test/sql/subquery/lateral/lateral_join_macro.test. Done when: test/sql/catalog/function and test/sql/function/list/lambdas pass unchanged.

- **E07.20** Upstream: src/planner/binder/expression/bind_unnest_expression.cpp. Loup: source/planner/binder/expression/bind_unnest_expression.loup. UNNEST and unlist in the select list with recursive := true and max_depth, struct unnesting into columns, nested UNNEST levels, "UNNEST not supported here" errors, and the interaction with aggregates (unnest of an aggregate result). Depends on: E07.16. Tests: test/sql/types/struct/unnest_struct.test, test/sql/types/struct/unnest_column_names.test, test/sql/types/nested/unnest_range_plan.test, test/sql/subquery/scalar/test_unnest_subquery.test. Done when: the named tests pass unchanged.

- **E07.21** Upstream: src/planner/binder/expression/bind_parameter_expression.cpp, src/planner/binder/statement/bind_prepare.cpp, src/planner/binder/statement/bind_execute.cpp, src/planner/bound_parameter_map.cpp. Loup: source/planner/bound_parameter_map.loup, source/planner/binder/statement/. Positional ($1, ?) and named ($name) parameters, type inference from context and its failure (PARAMETER_NOT_RESOLVED), rebind when a parameter type changes, EXECUTE with fewer/more values errors, PREPARE of every statement kind. Depends on: E07.3, E24. Tests: test/sql/prepared (36). Done when: test/sql/prepared passes unchanged.

### E07.s4 · Table references (2027-05-18 to 2027-06-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.22 | Base tables, views, replacement scans and AT clause | feature | p1 | wi_SHPRMB8DZNPP |
| E07.23 | Table functions, named parameters and table in-out functions | feature | p1 | wi_0HC32NVM70V5 |
| E07.24 | VALUES lists, SHOW, DESCRIBE and SUMMARIZE | feature | p1 | wi_4190ZJJPGB5G |
| E07.25 | Joins: USING, NATURAL, LATERAL, POSITIONAL, ASOF, SEMI/ANTI and join planning | feature | p1 | wi_YKF4WPFVWMYP |
| E07.26 | PIVOT and UNPIVOT | feature | p1 | wi_JXNAQ1SGXWVV |

- **E07.22** Upstream: src/planner/binder/tableref/bind_basetableref.cpp, src/planner/binder/tableref/bind_subqueryref.cpp, src/planner/binder/tableref/bind_emptytableref.cpp, src/planner/binder/tableref/bind_bound_table_ref.cpp, src/planner/binder/tableref/bind_column_data_ref.cpp, src/planner/binder/tableref/bind_delimgetref.cpp, src/include/duckdb/planner/tableref/bound_at_clause.hpp, src/include/duckdb/planner/tableref/list.hpp. Loup: source/planner/binder/tableref/. Catalog lookup through the search path, CTE names shadowing tables, views bound in their own binder with recursion detection and column aliases, replacement scans (a file path as a table name becomes read_csv/read_parquet/read_json; extension autoload is a no-op for static extensions, D7), "Table with name x does not exist!" with suggestions, AT (VERSION/TIMESTAMP) clause. Depends on: E07.4, E06. Tests: test/sql/catalog/view, test/sql/binder/order_by_view.test, test/sql/select/test_select_qualified_view.test, test/sql/parser/table_at_clause.test, test/sql/cte/cte_with_replacement_scan.test. Done when: the named tests pass unchanged.

- **E07.23** Upstream: src/planner/binder/tableref/bind_table_function.cpp, src/planner/binder/tableref/bind_named_parameters.cpp, src/planner/expression_binder/table_function_binder.cpp. Loup: source/planner/binder/tableref/bind_table_function.loup. Literal parameters folded to constants, named parameters type-checked ("Invalid named parameter"), table-parameter functions taking a subquery, in-out functions, return names deduplicated, table macros reached through a function call, column aliases on the result. Depends on: E07.22, E20. Tests: test/sql/table_function (with E20). Done when: binder errors in test/sql/table_function match upstream and the directory passes once E20 provides the functions.

- **E07.24** Upstream: src/planner/binder/tableref/bind_expressionlistref.cpp, src/planner/binder/tableref/bind_showref.cpp, src/planner/binder/statement/bind_summarize.cpp. Loup: source/planner/binder/tableref/, source/planner/binder/statement/bind_summarize.loup. VALUES type unification across rows (MaxLogicalType per column; the "VALUES lists must all be the same length" check is in the E05 transformer), DESCRIBE/SHOW of a query or table with its fixed column set, SUMMARIZE rewritten into an aggregate query over UNNEST (approx_unique, avg, std, q25/q50/q75, null_percentage). Depends on: E07.22. Tests: test/sql/show_select (10), test/sql/cte/cte_describe.test, test/sql/parser/values_list_without_brackets.test. Done when: the named tests pass unchanged.

- **E07.25** Upstream: src/planner/binder/tableref/bind_joinref.cpp, src/planner/binder/tableref/plan_joinref.cpp, src/planner/expression_binder/lateral_binder.cpp, src/include/duckdb/planner/tableref/bound_joinref.hpp. Loup: source/planner/binder/tableref/. USING/NATURAL column sets with the primary binding per join type (COALESCE for FULL), duplicate USING columns, lateral detection, CreateJoin splitting conditions into comparison/any joins, pushing single-side filters into children, ON TRUE/FALSE elimination, ASOF needing one inequality, correlated conditions. Depends on: E07.4, E07.8. Tests: test/sql/join/natural, test/sql/join/positional, test/sql/join/semianti, test/sql/binder/test_alias_map_in_subquery.test, test/sql/catalog/case_insensitive_using.test, test/optimizer/using_optimizer.test, test/sql/parser/join_alias.test. Done when: the named tests pass unchanged (execution of the joins is E11).

- **E07.26** Upstream: src/planner/binder/tableref/bind_pivot.cpp, src/planner/operator/logical_pivot.cpp, src/include/duckdb/planner/tableref/bound_pivotref.hpp. Loup: source/planner/binder/tableref/bind_pivot.loup. PIVOT through filtered aggregates below pivot_filter_threshold and through list aggregates plus LogicalPivot above it, pivot_limit ("Pivot column limit of %llu exceeded"), ENUM-driven IN lists, multiple pivots, column naming rules (value_aggregate), UNPIVOT with INCLUDE NULLS, multiple value columns, COLUMNS(*) in the unpivot list. Depends on: E07.27, E05. Tests: test/sql/pivot (35), benchmark/pivot/unpivot_struct_input.benchmark. Done when: test/sql/pivot passes unchanged.

### E07.s5 · Query nodes (2027-06-09 to 2027-06-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.27 | SELECT node binding and planning | feature | p1 | wi_2NWVSYQ2DCGC |
| E07.28 | Result modifiers: ORDER BY, LIMIT, OFFSET, LIMIT PERCENT, DISTINCT ON | feature | p1 | wi_V53DJYZP7G95 |
| E07.29 | Set operations and UNION BY NAME | feature | p1 | wi_SK5WBMGPQQR8 |

- **E07.27** Upstream: src/planner/binder/query_node/bind_select_node.cpp, src/planner/binder/query_node/plan_select_node.cpp, src/planner/binder/query_node/plan_query_node.cpp, src/planner/binder/query_node/bind_statement_node.cpp, src/planner/binder/statement/bind_select.cpp, src/include/duckdb/planner/query_node/bound_select_node.hpp, src/include/duckdb/planner/bound_query_node.hpp, src/include/duckdb/planner/query_node/list.hpp. Loup: source/planner/binder/query_node/. Clause order (FROM, WHERE, GROUP BY incl. GROUP BY ALL and grouping sets, HAVING, windows, QUALIFY, select list, modifiers), the projection/aggregate/window table indexes, SAMPLE clauses, unnest planning, the "SELECT list is empty after resolving * expressions!" and DISTINCT ON checks, and the plan shape (filter, aggregate, window, unnest, projection, prune) that the optimizer then sees. Depends on: E07.16, E07.22. Tests: test/sql/select (9), test/sql/sample/table_samples, test/sql/binder/test_string_alias.test, test/sql/binder/alias_error_10057.test. Done when: the named tests pass unchanged and unoptimized logical EXPLAIN (explain_output=all) matches the reference on the E08 parity corpus.

- **E07.28** Upstream: src/planner/bound_result_modifier.cpp, src/planner/expression_binder/order_binder.cpp. Loup: source/planner/bound_result_modifier.loup, source/planner/expression_binder/order_binder.loup. ORDER BY ALL, by position, by alias and by expression (extra projected columns), collation-aware ordering, LIMIT/OFFSET as constants or expressions (non-constant LIMIT becomes an expression), percentages, "ORDER BY non-integer literal has no effect" setting, and DISTINCT ON targets. Depends on: E07.27. Tests: test/sql/binder/alias_qualification_order_by.test, test/sql/collate/collate_order_by_alias.test, test/sql/limit (with E09), test/sql/order (with E12). Done when: binder errors in test/sql/order and test/sql/limit match upstream and the named binder tests pass.

- **E07.29** Upstream: src/planner/binder/query_node/bind_setop_node.cpp, src/planner/binder/query_node/plan_setop.cpp, src/include/duckdb/planner/query_node/bound_set_operation_node.hpp. Loup: source/planner/binder/query_node/. N-ary UNION/EXCEPT/INTERSECT with ALL, result type unification and casts pushed into children (CastLogicalOperatorToTypes), BY NAME matching with NULL fill, ORDER BY over set operations by alias or position, alias gathering for the result names. Depends on: E07.27, E07.28. Tests: test/sql/setops (24). Done when: test/sql/setops passes unchanged.

### E07.s6 · Subqueries, CTEs and generated columns (2027-06-30 to 2027-07-21)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.30 | Subquery binding and planning | feature | p1 | wi_1TEW50DBXSFY |
| E07.31 | Dependent join flattening (decorrelation) | feature | p1 | wi_X0P8J14AS4YC |
| E07.32 | CTEs: non-recursive, materialized and lazily bound | feature | p1 | wi_K7A3EPBJ59MW |
| E07.33 | Recursive CTEs, USING KEY and correlated recursion | feature | p1 | wi_9VPQ94FHEGBC |
| E07.34 | Generated columns | feature | p2 | wi_DMD94K4341VZ |

- **E07.30** Upstream: src/planner/binder/expression/bind_subquery_expression.cpp, src/planner/binder/query_node/plan_subquery.cpp, src/planner/subquery/has_correlated_expressions.cpp, src/planner/subquery/rewrite_correlated_expressions.cpp, src/planner/joinside.cpp, src/planner/operator/logical_dependent_join.cpp, src/include/duckdb/planner/subquery/recursive_dependent_join_planner.hpp. Loup: source/planner/subquery/, source/planner/binder/query_node/plan_subquery.loup. Uncorrelated scalar (with the scalar_subquery_error_on_multiple_rows setting), EXISTS, ANY/ALL/IN as mark joins; correlated subqueries as dependent joins with or without duplicate elimination (PerformDuplicateElimination per type); LATERAL joins; JoinSide classification. Depends on: E07.25, E07.8. Tests: test/sql/subquery/scalar, test/sql/subquery/any_all, test/sql/subquery/exists, test/sql/subquery/table, test/sql/subquery/test_offset.test. Done when: the named directories pass unchanged.

- **E07.31** Upstream: src/planner/subquery/flatten_dependent_join.cpp. Loup: source/planner/subquery/flatten_dependent_join.loup. Push the dependent join down through every operator kind (filter, projection, aggregate with grouping sets and COUNT(*) fix-up, cross product, comparison/any/ASOF joins by side, LIMIT/OFFSET via row_number windows, window, set operations, DISTINCT, expression get, materialized and recursive CTEs, CTE refs), delim join conditions and DecorrelateIndependent for plans with independent subqueries; error "not supported" cases verbatim. Depends on: E07.30. Tests: test/sql/subquery/complex, test/sql/subquery/lateral, test/sql/subquery/test_neumann.test. Done when: the named tests pass unchanged and the decorrelated plans (logical EXPLAIN, unoptimized) equal the reference.

- **E07.32** Upstream: src/planner/binder/query_node/bind_cte_node.cpp. Loup: source/planner/binder/query_node/bind_cte_node.loup. CTE bind states bound lazily on first reference, MATERIALIZED / NOT MATERIALIZED, automatic materialization candidates for the optimizer, CTEs in DML, CTE name and column alias rules, "Duplicate CTE binding" errors (duplicate names in one WITH are an E05 parser error). Depends on: E07.27. Tests: test/sql/cte/test_cte.test, test/sql/cte/lazy_cte_bind.test, test/sql/cte/lazy_cte_bind_correlated.test, test/sql/cte/test_cte_in_cte.test, test/sql/cte/cte_schema.test, test/sql/cte/materialized. Done when: the named tests pass unchanged.

- **E07.33** Upstream: src/planner/binder/query_node/bind_recursive_cte_node.cpp, src/planner/subquery/rewrite_cte_scan.cpp. Loup: source/planner/binder/query_node/bind_recursive_cte_node.loup, source/planner/subquery/rewrite_cte_scan.loup. UNION vs UNION ALL recursion, USING KEY (with the deprecation warning for UNION), recurring tables, errors for aggregates or ORDER BY in the recursive part, and rewriting CTE scans under correlated recursion. Depends on: E07.32, E07.31. Tests: test/sql/cte/test_recursive_cte_union.test, test/sql/cte/test_recursive_cte_union_all.test, test/sql/cte/test_recursive_cte_recurring.test, test/sql/cte/recursive_cte_key_variant.test_slow, test/sql/cte/test_correlated_recursive_cte.test_slow, test/sql/cte/recursive_cte_error.test. Done when: the named tests pass unchanged.

- **E07.34** Loup: source/planner/binder/statement/bind_create_table.loup, source/planner/table_binding.loup. Virtual generated columns are expanded at bind time (TableBinding::ExpandGeneratedColumn), checked for cycles through the column dependency manager (E06), rejected in constraints, indexes and INSERT/UPDATE targets with upstream messages; stored generated columns are rejected as upstream does. Depends on: E07.4, E07.39, E06. Tests: test/sql/generated_columns (39), test/sql/join/pushdown/pushdown_generated_columns.test. Done when: test/sql/generated_columns passes unchanged.

### E07.s7 · Statements (2027-07-22 to 2027-08-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.35 | INSERT binding: column lists, DEFAULT, BY NAME, ON CONFLICT, RETURNING | feature | p1 | wi_A08VN9PF26C3 |
| E07.36 | UPDATE and DELETE binding | feature | p1 | wi_EJ5ETF1JVAPM |
| E07.37 | MERGE INTO binding | feature | p1 | wi_N27YZF48W5T2 |
| E07.38 | CREATE binding: schema, view, sequence, macro, type, index, secret; catalog search | feature | p1 | wi_50E7Z6941RR3 |
| E07.39 | CREATE TABLE binding, constraints and defaults | feature | p1 | wi_TGXYCESGPZ09 |
| E07.40 | COPY, EXPORT and COPY DATABASE binding | feature | p2 | wi_24NSYSB92E6C |
| E07.41 | Utility statements and statement preprocessor | feature | p1 | wi_ZA4BP796FSM7 |

- **E07.35** Upstream: src/planner/binder/statement/bind_insert.cpp. Loup: source/planner/binder/statement/bind_insert.loup. Column-count mismatch messages, DEFAULT inside VALUES, INSERT BY NAME/POSITION, INSERT OR REPLACE / OR IGNORE and ON CONFLICT, which v1.5.6 rewrites into a MERGE INTO statement (GenerateMergeInto) with conflict-target checks against the table indexes, RETURNING. Depends on: E07.37, E16. Tests: test/sql/insert (17), test/sql/upsert (46), test/sql/returning (7). Done when: binder errors in the named directories match upstream; the directories pass with E16.

- **E07.36** Upstream: src/planner/binder/statement/bind_update.cpp, src/planner/binder/statement/bind_delete.cpp. Loup: source/planner/binder/statement/. UPDATE SET with FROM, DEFAULT, row-id columns, updates that must become delete+insert (index or list columns), DELETE USING, RETURNING. Depends on: E07.27, E16. Tests: test/sql/update (35), test/sql/delete (22). Done when: binder errors in the named directories match upstream; the directories pass with E16.

- **E07.37** Upstream: src/planner/binder/statement/bind_merge_into.cpp. Loup: source/planner/binder/statement/bind_merge_into.loup. WHEN [NOT] MATCHED [BY SOURCE|TARGET] actions with conditions, UPDATE SET *, INSERT * / BY NAME, DELETE, DO NOTHING, ERROR, the join between source and target and the action ordering. Depends on: E07.36. Tests: test/sql/merge (22). Done when: binder errors in test/sql/merge match upstream; the directory passes with E16.

- **E07.38** Upstream: src/planner/binder/statement/bind_create.cpp, src/include/duckdb/planner/parsed_data/bound_create_function_info.hpp. Loup: source/planner/binder/statement/bind_create.loup. BindSchemaOrCatalog and search-path resolution (temp, main, attached catalogs), view binding to record names/types, macro parameter checks, CREATE TYPE incl. ENUM from a query ("The query must return a single column"), user type resolution (BindLogicalType), CREATE INDEX only on base tables, CREATE SECRET expressions without parameters. Depends on: E07.27, E06. Tests: test/sql/create (16), test/sql/catalog/test_schema.test, test/sql/catalog/test_temporary.test, test/sql/catalog/sequence. Done when: the named tests pass unchanged.

- **E07.39** Upstream: src/planner/binder/statement/bind_create_table.cpp, src/include/duckdb/planner/bound_constraint.hpp, src/include/duckdb/planner/constraints/, src/include/duckdb/planner/parsed_data/bound_create_table_info.hpp. Loup: source/planner/binder/statement/bind_create_table.loup, source/planner/constraints/. CREATE TABLE AS, column defaults, NOT NULL/CHECK/UNIQUE/PRIMARY KEY/FOREIGN KEY binding (FK target lookup, type equality, matching key columns), USING COMPRESSION validation, generated columns, and the checkpoint variant used when reloading a database. Depends on: E07.38, E06, E17. Tests: test/sql/constraints (50), test/sql/catalog/table, test/sql/catalog/test_create_from_select.test. Done when: binder errors in the named tests match upstream; they pass with E16 and E17.

- **E07.40** Upstream: src/planner/binder/statement/bind_copy.cpp, src/planner/binder/statement/bind_export.cpp, src/planner/binder/statement/bind_copy_database.cpp. Loup: source/planner/binder/statement/. The binder side only (E21 writes the operators and file functions): COPY option lists per copy function (full option list, boolean options, FORMAT detection from the extension), COPY TO with PARTITION_BY/PER_THREAD_OUTPUT/USE_TMP_FILE/RETURN_FILES, COPY FROM into a table with column list, EXPORT DATABASE ordering of schema objects and the generated load.sql, COPY FROM DATABASE schema and data. Depends on: E07.27, E21. Tests: test/sql/export (22), test/sql/copy_database (11), test/sql/copy/csv. Done when: binder errors in the named directories match upstream; they pass with E21.

- **E07.41** Upstream: src/planner/binder/statement/bind_drop.cpp, src/planner/binder/statement/bind_simple.cpp, src/planner/binder/statement/bind_attach.cpp, src/planner/binder/statement/bind_detach.cpp, src/planner/binder/statement/bind_set.cpp, src/planner/binder/statement/bind_pragma.cpp, src/planner/binder/statement/bind_load.cpp, src/planner/binder/statement/bind_call.cpp, src/planner/binder/statement/bind_extension.cpp, src/planner/binder/statement/bind_update_extensions.cpp, src/planner/binder/statement/bind_vacuum.cpp, src/planner/binder/statement/bind_explain.cpp, src/planner/binder/statement/bind_relation.cpp, src/planner/binder/statement/bind_logical_plan.cpp, src/planner/statement_preprocessor.cpp. Loup: source/planner/binder/statement/, source/planner/statement_preprocessor.loup. DROP (with CASCADE, IF EXISTS), ALTER (bind_simple: add index, alter types, rename), transactions, ATTACH/DETACH, SET/RESET (variables and settings), PRAGMA binding and pragma-to-query replacement in the preprocessor, LOAD (no-op for built-in extensions, D7), CALL, VACUUM/ANALYZE column lists, EXPLAIN [ANALYZE], relation and logical-plan statements. Depends on: E07.27, E24. Tests: test/sql/alter (107), test/sql/vacuum (2), test/sql/pragma, test/sql/explain/explain_all_statements.test. Done when: binder errors in the named directories match upstream and explain_all_statements.test passes.

### E07.s8 · Table filters (2027-08-12 to 2027-09-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.42 | Table filters: constant, conjunction, IN, NULL, struct, optional, expression | feature | p1 | wi_VE77M37FS3M0 |
| E07.43 | Runtime table filters: dynamic, bloom and selectivity-optional | feature | p1 | wi_6FRN02ET9T7W |

- **E07.42** Upstream: src/planner/table_filter.cpp, src/planner/table_filter_state.cpp, src/planner/filter/constant_filter.cpp, src/planner/filter/conjunction_filter.cpp, src/planner/filter/in_filter.cpp, src/planner/filter/null_filter.cpp, src/planner/filter/struct_filter.cpp, src/planner/filter/optional_filter.cpp, src/planner/filter/expression_filter.cpp, src/include/duckdb/planner/filter/list.hpp. Loup: source/planner/filter/, source/planner/table_filter.loup. TableFilterSet keyed by column (ordered map), CheckStatistics for zone-map pruning against segment statistics (E14), ToString as printed in EXPLAIN "Filters:" lines, Equals/Copy, ToExpression, and per-scan filter state. Depends on: E07.5, E14. Tests: test/sql/filter (14), test/optimizer/zonemaps.test. Done when: test/sql/filter passes unchanged and EXPLAIN filter text matches the reference.

- **E07.43** Upstream: src/planner/filter/dynamic_filter.cpp, src/planner/filter/bloom_filter.cpp, src/planner/filter/selectivity_optional_filter.cpp. Loup: source/planner/filter/. Filters filled in while the query runs (min/max from a hash join build, bloom filters over join keys) and filters that switch themselves off when their selectivity is poor; thread-safe updates from the build side while scans read them (E09 threading model). Depends on: E07.42, E09. Tests: test/optimizer/pushdown/join_filter_pushdown.test, test/sql/filter/filter_cache.test. Done when: the named tests pass and benchmark/micro/pushdown/join_filter_varchar_pushdown.benchmark runs within 2x of the reference.

### E07.s9 · Unit tests, suite sweeps, performance and leaks (2027-09-03 to 2027-09-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E07.44 | Binder and planner unit tests | task | p1 | wi_4EKHGKYSSGQG |
| E07.45 | Sweep: test/sql/binder passes unchanged | task | p1 | wi_5H9J8CEVFST0 |
| E07.46 | Sweep: test/sql/subquery passes unchanged | task | p1 | wi_22XQ3VTZ7X5X |
| E07.47 | Sweep: test/sql/cte passes unchanged | task | p1 | wi_JGGMMGYHAXR9 |
| E07.48 | Sweep: test/sql/setops, test/sql/select and test/sql/sample pass unchanged | task | p1 | wi_9TB7YNQ3MS23 |
| E07.49 | Sweep: test/sql/pivot, test/sql/generated_columns and test/sql/prepared pass unchanged | task | p1 | wi_JFGGPA9TS1NB |
| E07.50 | Sweep: test/sql/filter, test/sql/collate and test/sql/join binding pass unchanged | task | p2 | wi_HEGPSTZHQ79N |
| E07.51 | Performance: bind and plan time against the reference | task | p2 | wi_TZY4NWD7VFDR |
| E07.52 | Leak check: repeated binding, prepared statements and binder errors | task | p2 | wi_0K4MYXYKZCQT |

- **E07.44** Loup: tests/unit/planner/. Where sqllogictest cannot reach: BindContext lookups and ambiguity, ColumnBinding maps, Expression Copy/Equals/Hash/ToString per class against recorded upstream values, visitor replace and deep copy with fresh table indexes, implicit cast cost matrix, LogicalOperator::Verify invariants (upstream checks these only in DEBUG builds). Depends on: E07.s2. Done when: tools/test.sh runs them green under loup test and natively.

- **E07.45** Tests: test/sql/binder (38). Done when: all 38 files pass unchanged under the Loup runner, including with test/configs/peg_parser_strict.json.

- **E07.46** Tests: test/sql/subquery (89). Done when: all 89 files pass unchanged under the Loup runner.

- **E07.47** Tests: test/sql/cte (62). Done when: all 62 files pass unchanged (the materialized subdirectory needs E08 CTE inlining).

- **E07.48** Tests: test/sql/setops (24), test/sql/select (9), test/sql/sample (22). Done when: all 55 files pass unchanged (sampling execution is E09).

- **E07.49** Tests: test/sql/pivot (35), test/sql/generated_columns (39), test/sql/prepared (36). Done when: all 110 files pass unchanged.

- **E07.50** Tests: test/sql/filter (14), test/sql/collate (24), test/sql/join (115). Done when: test/sql/filter and test/sql/collate pass unchanged, and no file in test/sql/join fails on a binder error (execution of the joins is E11).

- **E07.51** Loup: tests/compat/perf/. Measure the planner_binding and planner phases (PRAGMA enable_profiling, json) on the 99 TPC-DS and 22 TPC-H queries, benchmark/micro/view/many_values.benchmark (a 1000-row VALUES view), test/sql/cte/test_giant_union_all.test_slow and benchmark/micro/lambdas/list_transform_select.benchmark. Depends on: E26, E35. Done when: total binding plus planning time is within 2x of the reference build on the same machine.

- **E07.52** Loup: tests/compat/leak/. Run PREPARE/EXECUTE of the TPC-DS queries 10,000 times and every failing statement of test/sql/binder in a loop under tools/leakcheck (E35); the error paths matter most (natively a raise edge can free or leak lent fields). Depends on: E35. Done when: resident memory is flat after warm-up and leakcheck reports no growth.

## E08 Optimizer

2027-06-07 to 2027-12-17 · `wi_XNF9JKVDKB92`

### E08.s1 · Loup design, driver and EXPLAIN parity harness (2027-06-07 to 2027-06-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.1 | Design: optimizer passes over Loup plan trees | task | p1 | wi_NXMZVZC7MRMF |
| E08.2 | Design: deterministic order and arithmetic parity with the reference build | task | p1 | wi_5190X21J0MP9 |
| E08.3 | Optimizer driver, pass order and disabled_optimizers | feature | p1 | wi_8KFG4Y68FNJ8 |
| E08.4 | EXPLAIN parity harness against the reference build | task | p1 | wi_FKHH6SBQBPDF |

- **E08.1** Upstream: src/include/duckdb/optimizer/optimizer.hpp, src/include/duckdb/optimizer/column_binding_replacer.hpp. Loup: source/optimizer/optimizer.loup. Passes either return a new plan (Optimize(unique_ptr) -> unique_ptr) or edit it in place through a visitor; settle how both work on the E07.1 tree model (children lists stored back, ColumnBindingReplacer over whole subtrees, pointers to operators kept across a pass, operator pointers used as map keys in join ordering and statistics). Interrupt checks between passes, ColumnBindingResolver::Verify after every pass, a profiler phase per pass. Depends on: E07.s1, E07. Done when: a design note in specs/ is accepted and a prototype pass (limit pushdown) runs under loup test and natively.

- **E08.2** Upstream: src/optimizer/join_order/query_graph.cpp, src/optimizer/rule/distributivity.cpp, src/optimizer/expression_heuristics.cpp. Loup: source/optimizer/order_compat.loup (new). Plan text depends on C++ library behaviour: unordered_set/map iteration order (GetNeighbors and AddSuperSets in join enumeration, the expression_set_t candidate set in DistributivityRule keyed by Expression::Hash, column_binding_map_t in PredicateFactoring, RemoveDuplicateGroups and CompressedMaterialization) and std::sort tie order on more than 16 elements (ExpressionHeuristics costs, CardinalityEstimator SortTdoms, Deliminator candidates, CommonSubplan infos). Provide a libstdc++-compatible hashtable iteration order and introsort for exactly those sites, keep double arithmetic in cardinality estimation bit-identical, and decide where C++ idx_t wraps silently but Loup int arithmetic is checked. Depends on: E02, E07.2. Done when: a unit test in tests/unit/optimizer/ reproduces iteration and sort orders recorded from the reference build for each listed site.

- **E08.3** Upstream: src/optimizer/optimizer.cpp, src/include/duckdb/optimizer/optimizer_extension.hpp. Loup: source/optimizer/optimizer.loup. 32 pass runs of 30 pass types in upstream order (CTE inlining and column lifetime run twice; compressed materialization runs inside statistics propagation), the 22 expression-rewriter rules in registration order, the skip for simple statements without children, disabled_optimizers names and errors, per-pass profiler metrics, pre- and post-optimizer extension hooks (built-in only, D7), BindScalarFunction helper. Depends on: E08.1, E07.s2, E24. Tests: test/sql/settings/setting_disabled_optimizer.test, test/sql/pragma/profiling/test_custom_profiling_optimizer_settings.test. Done when: the named tests pass and the optimizer metric names in profiling output equal the reference.

- **E08.4** Loup: tests/compat/explain/. The upstream optimizer tests match EXPLAIN with regexes, which does not prove equal plans. Extract every EXPLAIN statement from test/optimizer, test/sql/optimizer and test/sql/explain, add the 22 TPC-H, 99 TPC-DS and 113 JOB queries (benchmark/imdb_plan_cost/queries), run each on the reference DuckDB v1.5.6 and on loup-duckdb with explain_output=all (unoptimized logical, optimized logical, physical) in text and JSON, and diff byte for byte, including "~N rows" estimates. Each optimizer item below is done only when its part of this corpus is equal. Depends on: E00, E02, E26. Done when: the harness runs in tools/test.sh and reports per query and per section.

### E08.s2 · Expression rewriter and rules (2027-07-01 to 2027-07-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.5 | Expression rewriter, rule framework and matchers | feature | p1 | wi_WXKYB5SYF87N |
| E08.6 | Constant folding, constant order normalization and arithmetic simplification | feature | p1 | wi_D17SF8WXZ9KQ |
| E08.7 | Comparison, conjunction and CASE simplification | feature | p1 | wi_472ZN9CZAAVT |
| E08.8 | Distributivity, predicate factoring and join-dependent filters | feature | p1 | wi_PKCH592P5E89 |
| E08.9 | Move constants, timestamp and enum comparisons, equal-or-null, IN simplification | feature | p1 | wi_64TYSPZCDRTV |
| E08.10 | date_part and date_trunc simplification | feature | p2 | wi_1K7SV3XZ8S5Z |
| E08.11 | LIKE, regex and empty-needle rules | feature | p1 | wi_TMW1ZR8PT4BV |
| E08.12 | Ordered and distinct aggregate rules | feature | p1 | wi_W8RK05AZBGAY |

- **E08.5** Upstream: src/optimizer/expression_rewriter.cpp, src/optimizer/matcher/expression_matcher.cpp, src/include/duckdb/optimizer/matcher/expression_type_matcher.hpp, src/include/duckdb/optimizer/matcher/function_matcher.hpp, src/include/duckdb/optimizer/matcher/logical_operator_matcher.hpp, src/include/duckdb/optimizer/matcher/set_matcher.hpp, src/include/duckdb/optimizer/matcher/type_matcher.hpp, src/include/duckdb/optimizer/matcher/type_matcher_id.hpp, src/include/duckdb/optimizer/rule.hpp, src/include/duckdb/optimizer/rule/list.hpp. Loup: source/optimizer/expression_rewriter.loup, source/optimizer/matcher/. ApplyRules restarts on the new node after a rule fires and keeps the alias; the set matcher policies (ORDERED, UNORDERED, SOME, SOME_ORDERED) and their binding order; rules apply per operator with the logical-operator matcher; filters are split into conjunctions first. Depends on: E08.3, E09. Tests: test/optimizer/grouping_expression_simplification.test, test/optimizer/expression_rewriter/functions_that_error_are_not_reordered.test. Done when: the named tests pass and matcher unit tests in tests/unit/optimizer/ pass.

- **E08.6** Upstream: src/optimizer/rule/constant_folding.cpp, src/optimizer/rule/constant_order_normalization.cpp, src/optimizer/rule/arithmetic_simplification.cpp. Loup: source/optimizer/rule/. Folding evaluates foldable expressions with ExpressionExecutor::TryEvaluateScalar and leaves the expression alone when evaluation errors (the error surfaces at run time, not plan time); x+0, x*1, x/1, x-0 removal only where types are unchanged; constants moved to the right of commutative operators. Depends on: E08.5, E09. Tests: test/optimizer/constant_folding.test, test/optimizer/constant_order_normalization.test, test/optimizer/arithmetic_simplification.test, test/optimizer/misc/test_count_and_sum.test, test/sql/optimizer/expression/test_nop_arithmetic.test, test/sql/optimizer/expression/test_negation_limits.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.7** Upstream: src/optimizer/rule/comparison_simplification.cpp, src/optimizer/rule/conjunction_simplification.cpp, src/optimizer/rule/case_simplification.cpp. Loup: source/optimizer/rule/. Comparisons with NULL constants, casts on the column side removed only when the cast is invertible (TryCastToType both ways), AND/OR with constant TRUE/FALSE, CASE with constant conditions. Depends on: E08.5. Tests: test/optimizer/comparison_simplification.test, test/optimizer/conjunction_simplification.test, test/optimizer/case_simplification.test, test/optimizer/compare_blob.test, test/sql/optimizer/expression/test_comparison_simplification.test, test/sql/optimizer/expression/test_conjunction_optimization.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.8** Upstream: src/optimizer/rule/distributivity.cpp, src/optimizer/rule/predicate_factoring.cpp, src/optimizer/rule/join_dependent_filter.cpp. Loup: source/optimizer/rule/. Factor common terms out of OR, extract single-column predicates from disjunctions, and derive per-side filters from OR conditions spanning both join sides; the order of the extracted terms follows hash-container iteration (E08.2). Depends on: E08.5, E08.2. Tests: test/optimizer/distributivity_rule.test, test/sql/optimizer/predicate_factoring.test, test/optimizer/join_dependent_filter.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.9** Upstream: src/optimizer/rule/move_constants.cpp, src/optimizer/rule/timestamp_comparison.cpp, src/optimizer/rule/enum_comparison.cpp, src/optimizer/rule/equal_or_null_simplification.cpp, src/optimizer/rule/in_clause_simplification_rule.cpp, src/include/duckdb/optimizer/rule/in_clause_simplification.hpp. Loup: source/optimizer/rule/. x + C1 = C2 rewritten with overflow checks (no rewrite when C2 - C1 overflows, signed vs unsigned), timestamp compared to a date cast, enum-to-varchar casts removed in comparisons, a = b OR (a IS NULL AND b IS NULL) to IS NOT DISTINCT FROM, casts removed from IN lists. Depends on: E08.5. Tests: test/optimizer/move_constants.test, test/optimizer/issue_12181.test, test/optimizer/optimize_unsigned_vs_signed_ints.test, test/optimizer/timestamp_comparisons.test, test/sql/optimizer/expression/test_move_constants.test, test/sql/optimizer/expression/test_timestamp_offset.test, test/sql/optimizer/expression/test_date_subtract_filter.test, test/sql/optimizer/expression/test_equal_or_null_optimization.test, test/sql/optimizer/expression/test_in_clause_simplification.test, test/sql/optimizer/expression/test_casting_negative_integer_to_bit.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.10** Upstream: src/optimizer/rule/date_part_simplification.cpp, src/optimizer/rule/date_trunc_simplification.cpp. Loup: source/optimizer/rule/. date_part with a constant part becomes the specific function (year(x)); comparisons on date_trunc(part, col) with a constant become ranges on col, for DATE, TIMESTAMP and (with ICU) TIMESTAMPTZ, including the boundary rounding for non-truncated constants. Depends on: E08.5, E18, E31. Tests: test/optimizer/date_trunc_simplification.test, test/optimizer/date_trunc_simplification_icu.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.11** Upstream: src/optimizer/rule/like_optimizations.cpp, src/optimizer/rule/regex_optimizations.cpp, src/optimizer/rule/empty_needle_removal.cpp. Loup: source/optimizer/rule/. LIKE patterns to prefix/suffix/contains/equality; regexp_matches on literal or .*-delimited patterns to LIKE/contains, which reads the parsed RE2 Regexp tree (op kinds, FoldCase and OneLine flags), so the E28 regex engine must expose its parse tree; contains/prefix with an empty needle to TRUE. Depends on: E08.5, E28. Tests: test/optimizer/like_optimizer.test, test/optimizer/regex_optimizer.test, test/optimizer/regex_optimizer_coverage.test, test/optimizer/regex_to_like_optimizer.test, test/optimizer/needle_optimizer.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.12** Upstream: src/optimizer/rule/ordered_aggregate_optimizer.cpp, src/optimizer/rule/distinct_aggregate_optimizer.cpp. Loup: source/optimizer/rule/. Drop ORDER BY from order-insensitive aggregates and orders on grouped columns (not with several grouping sets), drop DISTINCT from distinct-insensitive aggregates (min, max, bool_and...) and from windowed aggregates. Depends on: E08.5, E19. Tests: test/optimizer/ordered_aggregate.test, test/optimizer/expression_rewriter/ordered_aggregate_incorrectly_remove_order.test, test/sql/optimizer/expression/test_indistinct_aggregates.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

### E08.s3 · Filter pushdown and pullup (2027-07-25 to 2027-08-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.13 | Filter combiner and table-filter generation | feature | p1 | wi_QC0XCT8DGC0W |
| E08.14 | Filter pushdown core: filters, projections, scans, LIMIT, DISTINCT | feature | p1 | wi_HJYHB11AQ46C |
| E08.15 | Filter pushdown through joins | feature | p1 | wi_J95VPTGE9XPE |
| E08.16 | Filter pushdown through aggregates, set operations, windows and UNNEST | feature | p1 | wi_DE10X07QQFS1 |
| E08.17 | Filter pullup | feature | p1 | wi_DSNR8DM0SG2D |
| E08.18 | IN-clause rewriter and regex range filter | feature | p2 | wi_NA9XPS3CCD0E |
| E08.19 | Join filter pushdown (runtime min/max and bloom filters) | feature | p1 | wi_HE4MKRAFTBD5 |

- **E08.13** Upstream: src/optimizer/filter_combiner.cpp. Loup: source/optimizer/filter_combiner.loup. Equivalence sets with constant bounds (contradictions make the filter FALSE), transitive filters across equalities, and the conversion of filters into TableFilters: constant comparisons, IS NULL, IN lists (dense integer IN to a range), prefix LIKE ranges with FindNextLegalUTF8, OR of one column, struct_extract paths, and generic expression filters. Filters are generated in equivalence-set order (an ordered map). Depends on: E07.s8, E08.5. Tests: test/optimizer/transitive_filters.test, test/sql/filter/test_transitive_filters.test, test/optimizer/pushdown/table_filter_pushdown.test, test/optimizer/pushdown/table_or_pushdown.test, test/optimizer/pushdown/test_constant_or_null_pushdown.test, test/optimizer/pushdown/issue_18603.test, test/sql/optimizer/plan/test_table_filter_pushdown.test, test/sql/optimizer/plan/table_filter_pushdown_large_strings.test_slow, test/sql/filter/test_constant_comparisons.test, test/sql/filter/test_or_pushdown.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.14** Upstream: src/optimizer/filter_pushdown.cpp, src/optimizer/pushdown/pushdown_filter.cpp, src/optimizer/pushdown/pushdown_projection.cpp, src/optimizer/pushdown/pushdown_get.cpp, src/optimizer/pushdown/pushdown_limit.cpp, src/optimizer/pushdown/pushdown_distinct.cpp. Loup: source/optimizer/filter_pushdown.loup, source/optimizer/pushdown/. Mark-to-semi join conversion (CheckMarkToSemi, not when the mark index is projected), filters that can throw are not moved past others, filters through projections are re-bound to the child expressions (not through volatile ones), pushdown into scans that accept table filters or complex filters, rowid filters, no pushdown under samples. Depends on: E08.13. Tests: test/optimizer/pushdown/filter_cannot_pushdown.test, test/optimizer/pushdown/filter_pushdown_on_expressions_with_error.test, test/optimizer/pushdown/issue_16104.test, test/optimizer/pushdown/issue_16671.test, test/optimizer/pushdown/no_mark_to_semi_if_mark_index_is_projected.test, test/optimizer/pushdown/distinct_from_pushdown.test, test/optimizer/pushdown/pushdown_after_statistics.test, test/optimizer/pushdown/timestamp_to_date_pushdown.test, test/optimizer/pushdown/pushdown_in_to_parquet.test, test/optimizer/pushdown/parquet_or_pushdown.test, test/optimizer/pushdown/test_pushdown_or.test_slow, test/optimizer/filter_pushdown/filter_pushdown_into_subquery.test, test/optimizer/csv_pushdown.test, test/sql/optimizer/plan/test_filter_pushdown.test, test/sql/optimizer/plan/test_filter_pushdown_duplicate.test, test/sql/optimizer/plan/test_filter_pushdown_large.test, test/sql/optimizer/plan/test_filter_pushdown_advanced.test_slow, test/sql/optimizer/test_no_pushdown_cast_into_cte.test, test/sql/optimizer/tests_no_pushdown_under_samples.test, test/sql/optimizer/test_rowid_pushdown.test, test/sql/optimizer/test_rowid_pushdown_plan.test, test/sql/optimizer/test_rowid_pushdown_deletes.test, test/optimizer/index_optimizer.test. Done when: the named tests pass (index_optimizer.test also needs the index scan choice in the table scan, E20 and E17), their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/pushdown/or_pushdown.benchmark, rowid_pushdown.benchmark and benchmark/micro/optimizer/throwing_filter_pushdown.benchmark run within 2x of the reference.

- **E08.15** Upstream: src/optimizer/pushdown/pushdown_inner_join.cpp, src/optimizer/pushdown/pushdown_left_join.cpp, src/optimizer/pushdown/pushdown_outer_join.cpp, src/optimizer/pushdown/pushdown_mark_join.cpp, src/optimizer/pushdown/pushdown_semi_anti_join.cpp, src/optimizer/pushdown/pushdown_single_join.cpp, src/optimizer/pushdown/pushdown_cross_product.cpp. Loup: source/optimizer/pushdown/. Inner joins and cross products are flattened and rebuilt with filters as join conditions; LEFT joins become inner when a filter rejects NULLs on the right side; FULL OUTER to LEFT/RIGHT/INNER; filters on COALESCE of equal outer-join keys; mark joins turned into semi joins; filters pushed into the left side of semi/anti/single joins. Depends on: E08.14. Tests: test/optimizer/pushdown/issue_16863.test, test/optimizer/pushdown/issue_17042.test, test/optimizer/pushdown/pushdown_filter_on_coalesced_equal_outer_join_keys.test, test/optimizer/pushdown/issue_18653.test_slow, test/optimizer/pushdown_semi_anti_join.test, test/optimizer/joins/pushdown_semi_anti.test, test/optimizer/joins/delim_left_join_pushdown.test, test/optimizer/joins/filter_on_subquery_with_aggregate.test, test/sql/join/pushdown, test/sql/optimizer/plan/test_anti_join_empty_child.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.16** Upstream: src/optimizer/pushdown/pushdown_aggregate.cpp, src/optimizer/pushdown/pushdown_set_operation.cpp, src/optimizer/pushdown/pushdown_window.cpp, src/optimizer/pushdown/pushdown_unnest.cpp. Loup: source/optimizer/pushdown/. Only filters on columns that are groups in every grouping set pass an aggregate; set operations duplicate the filter into each child with re-bound columns (EXCEPT/INTERSECT only to the left where needed); window filters on PARTITION BY columns common to all window expressions; UNNEST filters that do not reference the unnested column. Depends on: E08.14. Tests: test/optimizer/pushdown_set_op.test, test/optimizer/pushdown/pushdown_window_partition_filter.test, test/optimizer/pushdown/pushdown_unnest_into_cte.test, test/optimizer/pushdown/test_pushdown_cte_group_by_all.test, test/sql/setops/setops_pushdown.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/pushdown/window_partition_pushdown.benchmark runs within 2x of the reference.

- **E08.17** Upstream: src/optimizer/filter_pullup.cpp, src/optimizer/pullup/pullup_both_side.cpp, src/optimizer/pullup/pullup_filter.cpp, src/optimizer/pullup/pullup_from_left.cpp, src/optimizer/pullup/pullup_projection.cpp, src/optimizer/pullup/pullup_set_operation.cpp. Loup: source/optimizer/filter_pullup.loup, source/optimizer/pullup/. Pull filters up through projections (re-bound), inner joins and cross products, the left side of other joins, and INTERSECT/EXCEPT, so pushdown can then place them on both sides. Depends on: E08.14. Tests: test/optimizer/pullup_filters.test. Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.

- **E08.18** Upstream: src/optimizer/in_clause_rewriter.cpp, src/optimizer/regex_range_filter.cpp. Loup: source/optimizer/in_clause_rewriter.loup, source/optimizer/regex_range_filter.loup. Large constant IN lists become a mark join against a ColumnDataCollection (threshold and types as upstream, single-element IN to equality); regexp_full_match with a known prefix range adds BETWEEN range_min AND range_max filters, which needs RE2 PossibleMatchRange (max length 1000) from E28. Depends on: E08.14, E28. Tests: test/sql/optimizer/test_in_rewrite_rule.test, test/optimizer/reported_bugs/in_vs_where.test, test/optimizer/joins/delim_join_with_in_has_correct_results.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/filter/in_conversion.benchmark runs within 2x of the reference.

- **E08.19** Upstream: src/optimizer/join_filter_pushdown_optimizer.cpp. Loup: source/optimizer/join_filter_pushdown_optimizer.loup. For inner, semi and right joins (not mark, single, left, outer or anti), reorder the conditions as the physical join will, trace each equality or range key on the probe side back to scans (through projections, filters, TopN, DISTINCT, UNNEST, set operations, other joins and aggregate groups; integral up/down casts allowed) and attach dynamic filter sets there; set up the min/max aggregates over build keys, also when no scan is reachable but a single integral equality allows a perfect hash join; no min/max under collations. Runs last. Depends on: E07.43, E08.14, E11. Tests: test/optimizer/pushdown/join_filter_pushdown.test, test/optimizer/pushdown/join_filter_pushdown_cast.test, test/optimizer/pushdown/issue_18202.test, test/optimizer/joins/test_tpcds_pushdown.test, test/sql/collate/nop_collation_join_filter_pushdown.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/pushdown/join_filter_varchar_pushdown.benchmark and benchmark/micro/optimizer/unnest_join_filter_pushdown.benchmark run within 2x of the reference.

### E08.s4 · Columns, aggregates and compressed materialization (2027-08-18 to 2027-09-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.20 | Remove unused columns and nested-field projection pushdown | feature | p1 | wi_92NQ2RD0REWH |
| E08.21 | Column lifetime analysis and column binding replacer | feature | p1 | wi_Q93CM86B8N6K |
| E08.22 | Compressed materialization pass | feature | p2 | wi_P0NEQAD64V9G |
| E08.23 | Compressed materialization functions | feature | p2 | wi_R6ECF8FE5K4P |
| E08.24 | CSE, common aggregates, duplicate groups and SUM rewriter | feature | p2 | wi_9W6Z9YGJAQEB |

- **E08.20** Upstream: src/optimizer/remove_unused_columns.cpp. Loup: source/optimizer/remove_unused_columns.loup. Remove unreferenced projections, aggregates, window expressions and scan columns (keeping one column for COUNT(*)), prune materialized CTE columns across all readers, keep set-operation columns aligned (not for DISTINCT setops), and push struct_extract and variant_extract paths into scans as column index paths. Depends on: E08.3. Tests: test/optimizer/unused_columns/cte_unused_columns.test, test/optimizer/unused_columns/deliver_child_columns.test, test/optimizer/unused_columns/distinct_on_projection_pushdown.test, test/optimizer/remove_unused_filter_column.test, test/optimizer/column_binding_error.test, test/sql/optimizer/plan/plan_struct_projection_pushdown.test, test/sql/optimizer/plan/test_unused_column_after_join.test, test/sql/optimizer/test_rollup_column_pruning.test, test/sql/setops/union_all_projection_pushdown.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.21** Upstream: src/optimizer/column_lifetime_analyzer.cpp, src/optimizer/column_binding_replacer.cpp. Loup: source/optimizer/column_lifetime_analyzer.loup, source/optimizer/column_binding_replacer.loup. Projection maps on joins, filters and orders so columns die as early as possible, without adding projections that are not needed; runs twice. Depends on: E08.20. Tests: test/optimizer/column_lifetime_analyzer/must_visit_operator_expressions_first.test, test/optimizer/column_lifetime_analyzer/no_unnecessary_projections.test, test/optimizer/column_lifetime_analyzer/summary_column_lifetime.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.22** Upstream: src/optimizer/compressed_materialization.cpp, src/optimizer/compressed_materialization/compress_aggregate.cpp, src/optimizer/compressed_materialization/compress_comparison_join.cpp, src/optimizer/compressed_materialization/compress_distinct.cpp, src/optimizer/compressed_materialization/compress_order.cpp. Loup: source/optimizer/compressed_materialization.loup, source/optimizer/compressed_materialization/. Run from inside statistics propagation: wrap integer and short-string columns that are materialized by aggregates, joins, DISTINCT and ORDER BY in compress/decompress projections chosen from the column statistics (min/max range, max string length). Depends on: E08.26, E08.23. Tests: test/optimizer/compressed_materialization.test_slow. Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.

- **E08.23** Upstream: src/function/scalar/compressed_materialization/compress_integral.cpp, src/function/scalar/compressed_materialization/compress_string.cpp, src/function/scalar/compressed_materialization_utils.cpp. Loup: source/function/scalar/compressed_materialization/. The internal __internal_compress_integral_* / __internal_decompress_* and string functions for every source/target width (the list in src/function/scalar/compressed_materialization/functions.json is generated like the other function lists, E00), with statistics callbacks, and the "Compressed materialization functions are for internal use only!" binder error. Depends on: E18. Tests: test/optimizer/compressed_materialization.test_slow. Done when: unit tests round-trip every width and the binder error matches.

- **E08.24** Upstream: src/optimizer/cse_optimizer.cpp, src/optimizer/common_aggregate_optimizer.cpp, src/optimizer/remove_duplicate_groups.cpp, src/optimizer/sum_rewriter.cpp. Loup: source/optimizer/. Common subexpressions in projections and filters moved into a projection below (not volatile or throwing ones), identical aggregates merged, duplicate GROUP BY columns removed, and SUM(x + C) rewritten to SUM(x) + C * COUNT(x). Depends on: E08.5. Tests: test/sql/optimizer/expression/test_cse.test, test/sql/optimizer/expression/test_common_aggregate.test, test/sql/optimizer/test_duplicate_groups_optimizer.test, test/optimizer/test_sum_rewrite.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

### E08.s5 · Statistics propagation (2027-09-12 to 2027-10-05)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.25 | Statistics propagator and expression statistics | feature | p1 | wi_ZY69ED7X3NFV |
| E08.26 | Operator statistics: scans, filters, projections, LIMIT, ORDER, cross products | feature | p1 | wi_2FW3DNYAJZS5 |
| E08.27 | Operator statistics: aggregates, joins, set operations, windows | feature | p1 | wi_M3AFTXDKA52V |

- **E08.25** Upstream: src/optimizer/statistics_propagator.cpp, src/optimizer/statistics/expression/propagate_aggregate.cpp, src/optimizer/statistics/expression/propagate_between.cpp, src/optimizer/statistics/expression/propagate_case.cpp, src/optimizer/statistics/expression/propagate_cast.cpp, src/optimizer/statistics/expression/propagate_columnref.cpp, src/optimizer/statistics/expression/propagate_comparison.cpp, src/optimizer/statistics/expression/propagate_conjunction.cpp, src/optimizer/statistics/expression/propagate_constant.cpp, src/optimizer/statistics/expression/propagate_function.cpp, src/optimizer/statistics/expression/propagate_operator.cpp. Loup: source/optimizer/statistics_propagator.loup, source/optimizer/statistics/expression/. Propagate BaseStatistics bottom-up through every expression; prune comparisons and BETWEEN that statistics prove always true/false (but keep NULL semantics), cast statistics only for order-preserving casts, function statistics through the E18 callbacks; the per-binding statistics map handed to later passes. Depends on: E08.3, E14, E18. Tests: test/optimizer/statistics/statistics_between.test, test/optimizer/statistics/statistics_case.test, test/optimizer/statistics/statistics_coalesce.test, test/optimizer/statistics/statistics_is_null.test, test/optimizer/statistics/statistics_null_comparison.test, test/optimizer/statistics/statistics_numeric.test, test/optimizer/statistics/statistics_struct.test, test/optimizer/statistics/statistics_try_cast.test, test/optimizer/statistics/statistics_varchar.test, test/optimizer/stats_non_numeric_cast.test, test/optimizer/test_try_cast_decimal.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.26** Upstream: src/optimizer/statistics/operator/propagate_get.cpp, src/optimizer/statistics/operator/propagate_filter.cpp, src/optimizer/statistics/operator/propagate_projection.cpp, src/optimizer/statistics/operator/propagate_limit.cpp, src/optimizer/statistics/operator/propagate_order.cpp, src/optimizer/statistics/operator/propagate_cross_product.cpp. Loup: source/optimizer/statistics/operator/. Scan statistics from table storage (E14) narrowed by table filters, filters that update column min/max/null statistics (multi-column comparisons too) and are removed when always true, filters replaced by an empty result when always false; row-count estimates. Depends on: E08.25, E07.s8. Tests: test/optimizer/statistics/statistics_filter.test_slow, test/optimizer/statistics/statistics_filter_multicolumn.test, test/optimizer/zonemaps.test, test/sql/filter/test_zonemap.test_slow, test/sql/filter/test_zonemap_segment.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.27** Upstream: src/optimizer/statistics/operator/propagate_aggregate.cpp, src/optimizer/statistics/operator/propagate_join.cpp, src/optimizer/statistics/operator/propagate_set_operation.cpp, src/optimizer/statistics/operator/propagate_window.cpp. Loup: source/optimizer/statistics/operator/. Aggregates answered from row-group statistics at plan time (COUNT(*), MIN, MAX when no deletes and no filters), join conditions pruned or proven empty by statistics, join-side statistics merged with nulls for outer joins, set-operation statistics merged, window statistics. Depends on: E08.26. Tests: test/optimizer/statistics/statistics_aggregate.test, test/optimizer/statistics/statistics_join.test, test/optimizer/statistics/statistics_join_multicolumn.test, test/optimizer/statistics/statistics_join_null.test, test/optimizer/statistics/statistics_setop.test, test/optimizer/eager_aggregate_execution.test, test/optimizer/eager_aggregate_execution_parquet.test, test/optimizer/issue_23294.test, test/optimizer/perfect_ht.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

### E08.s6 · Join order optimization and cardinality estimation (2027-10-06 to 2027-10-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.28 | Join order optimizer entry and relation extraction | feature | p1 | wi_YDJYQXW35V0C |
| E08.29 | Query graph, hyperedges and plan reconstruction | feature | p1 | wi_XYK538XMNWVY |
| E08.30 | DPhyp plan enumeration, greedy fallback and cost model | feature | p1 | wi_PVWCFB2S6S9W |
| E08.31 | Cardinality estimation and relation statistics | feature | p1 | wi_T099E4WYNXXN |
| E08.32 | Join plan-cost parity on the JOB and TPC-H plan-cost suites | task | p1 | wi_WK62SCKJ0G7G |

- **E08.28** Upstream: src/optimizer/join_order/join_order_optimizer.cpp, src/optimizer/join_order/relation_manager.cpp. Loup: source/optimizer/join_order/. Collect reorderable relations through inner joins, cross products, filters and projections; treat aggregates, windows, non-inner joins, set operations and LIMIT as single relations optimized by a child optimizer; materialized-CTE and delim-scan statistics; which relations may take part in cross products (not the right side of semi/anti joins); edge extraction from filters. Depends on: E08.3. Tests: test/optimizer/joins/order_optimizer_bindings.test, test/optimizer/joins/asof_join_adds_rows.test, test/optimizer/joins/issues/internal_6248.test, test/optimizer/joins/join_bug.test, test/optimizer/joins/lateral_cross_join.test, test/optimizer/joins/no_cross_product_reordering.test, test/optimizer/joins/many_joins_and_one_non_reorderable_join.test_slow. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.29** Upstream: src/optimizer/join_order/query_graph.cpp, src/optimizer/join_order/query_graph_manager.cpp, src/optimizer/join_order/join_relation_set.cpp, src/optimizer/join_order/join_node.cpp. Loup: source/optimizer/join_order/. JoinRelationSet interning (sorted relation ids, one object per set), the neighbor tree of hyperedges, filter infos with left/right sets, and rebuilding the logical plan from the chosen join tree (comparison joins with conditions, remaining filters pushed, semi/anti/left joins kept with their sides). Depends on: E08.28, E08.2. Tests: test/optimizer/join_reorder_optimizer.test, test/optimizer/joins/test_logical_get_with_unnest.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.30** Upstream: src/optimizer/join_order/plan_enumerator.cpp, src/optimizer/join_order/cost_model.cpp. Loup: source/optimizer/join_order/. EmitCSG/EnumerateCmpRecursive as in "Dynamic Programming Strikes Back", the 10000-pair budget before switching to greedy operator ordering, the approximate solver above the relation-count threshold, cross products generated when the graph is disconnected (force_no_cross_product error), and cost = cardinality + children cost. Ties are decided by enumeration order, so neighbor iteration must follow E08.2. Depends on: E08.29, E08.31. Tests: test/optimizer/joins/tpcds_nofail.test, test/optimizer/joins/update_nodes_in_full_path.test_slow, test/optimizer/joins/updating_the_join_node_hash_map_has_no_errors.test_slow, test/optimizer/joins/joins_with_correlated_subqueries.test. Done when: the named tests pass, a unit test counts the same emitted pairs as upstream on chain, star and clique graphs, and benchmark/micro/join/many_inner_joins.benchmark planning time is within 2x of the reference.

- **E08.31** Upstream: src/optimizer/join_order/cardinality_estimator.cpp, src/optimizer/join_order/relation_statistics_helper.cpp. Loup: source/optimizer/join_order/. Relation statistics from scans (HyperLogLog distinct counts where present, table filter selectivity guesses), projections, aggregates, windows, empty results and delim scans; equivalence sets of join columns; numerator/denominator estimation over hyperedges in doubles, rounded exactly as upstream; the estimates printed as "~N rows" in EXPLAIN. Depends on: E08.28, E14, E19. Tests: test/optimizer/estimated_cardinalities_are_in_logical_plan.test, test/optimizer/estimated_cardinalities_through_struct_extract.test, test/optimizer/joins/better_ce_estimates_for_bad_join_conditions.test, test/optimizer/joins/test_issue_5265.test_slow, test/optimizer/joins/get_cardinality_from_limit.test_slow, test/optimizer/joins/delim_join_dont_explode.test_slow, test/optimizer/joins/join_on_doubles.test, test/optimizer/joins/join_on_floats.test, test/optimizer/join_parquet_with_base.test_slow. Done when: the named tests pass and every "~N rows" estimate in the E08.4 corpus equals the reference.

- **E08.32** Loup: tests/compat/plan_cost/. Port the measure of scripts/plan_cost_runner.py: load benchmark/imdb_plan_cost/init and benchmark/tpch_plan_cost/init, profile each query (PRAGMA enable_profiling=json) and sum the intermediate cardinalities of non-mark hash joins (total, build side, probe side). Depends on: E08.31, E08.30, E26. Done when: all 113 JOB and 22 TPC-H queries give exactly the reference totals, and the optimized plans of TPC-H SF1 and TPC-DS SF1 are byte-identical in the E08.4 harness.

### E08.s7 · Plan-shape optimizations (2027-10-30 to 2027-11-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.33 | Deliminator | feature | p1 | wi_9Y28XZZSGC71 |
| E08.34 | UNNEST rewriter | feature | p2 | wi_2WYA9FTHZYX9 |
| E08.35 | Join elimination and build/probe side selection | feature | p1 | wi_8G5SA50VCQX0 |
| E08.36 | Empty-result pullup, LIMIT pushdown and sampling pushdown | feature | p1 | wi_7CYA00EAZXPH |
| E08.37 | TopN optimizer and row-group pruner | feature | p1 | wi_W0BSW74XD5PG |
| E08.38 | Top-N window elimination | feature | p2 | wi_0RHQ3SFXSH0T |
| E08.39 | Late materialization | feature | p2 | wi_GFEQEMRHFFNW |
| E08.40 | Window self-join | feature | p2 | wi_6CS7DX6ZZA8E |
| E08.41 | CTE inlining and CTE filter pusher | feature | p1 | wi_NAA7HHSSYB1Z |
| E08.42 | Common subplan optimizer | feature | p2 | wi_QEKY91HVRHJ6 |
| E08.43 | Expression heuristics: filter and conjunction reordering | feature | p2 | wi_QRTV2CKCKXD8 |

- **E08.33** Upstream: src/optimizer/deliminator.cpp. Loup: source/optimizer/deliminator.loup. Remove delim gets that join on exactly the duplicate-eliminated columns, turning delim joins into ordinary joins, including the inequality-join case and joins below cross products on the right side; candidates are visited in a sorted order (E08.2). Depends on: E08.3, E07.31. Tests: test/optimizer/deliminator.test, test/optimizer/joins/test_delim_join_with_cross_product_in_rhs.test, test/optimizer/joins/no_duplicate_elimination_join.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/join/delim_join_no_blowup.benchmark runs within 2x of the reference.

- **E08.34** Upstream: src/optimizer/unnest_rewriter.cpp. Loup: source/optimizer/unnest_rewriter.loup. Rewrite a delim join over UNNEST of a correlated list (lateral unnest) into a projection with the UNNEST moved up, re-binding the delim columns. Depends on: E08.33. Tests: test/optimizer/unnest_rewriter.test_slow, test/optimizer/unnest_rewriter_issue_14542.test, test/optimizer/joins/cross_join_and_unnest_dont_work.test, test/sql/subquery/lateral/lateral_unnest.test_slow. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.35** Upstream: src/optimizer/join_elimination.cpp, src/optimizer/build_probe_side_optimizer.cpp. Loup: source/optimizer/join_elimination.loup, source/optimizer/build_probe_side_optimizer.loup. Drop LEFT joins whose right side is unique on the join key (DISTINCT or GROUP BY) and unused above; choose the build side from estimated cardinality times row width (GetBuildSize), prefer the side with fewer final projected columns on the probe side, flip join types accordingly (RIGHT to LEFT, semi/anti to right semi/anti), and honour prefer_range_joins and the disable setting. Depends on: E08.31, E08.21. Tests: test/optimizer/join_elimination.test, test/optimizer/joins/wide_build_skinny_probe.test, test/optimizer/prefer_final_projected_columns_on_probe_side.test, test/sql/optimizer/plan/test_disable_build_side_probe_side.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/join/skinny_probe_wide_build.benchmark runs within 2x of the reference.

- **E08.36** Upstream: src/optimizer/empty_result_pullup.cpp, src/optimizer/limit_pushdown.cpp, src/optimizer/sampling_pushdown.cpp. Loup: source/optimizer/. Empty results propagate up through joins by type (not through the right of LEFT/ANTI, EXCEPT keeps its operator), LIMIT moved below projections, system/reservoir samples pushed into scans that support sampling. Depends on: E08.3. Tests: test/optimizer/limit_pushdown.test, test/optimizer/sampling_pushdown.test, test/optimizer/sampling_pushdown.test_slow, test/optimizer/pushdown/filters_on_limit_optimizer.test, test/sql/optimizer/plan/test_except_empty_rhs.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.37** Upstream: src/optimizer/topn_optimizer.cpp, src/optimizer/row_group_pruner.cpp. Loup: source/optimizer/topn_optimizer.loup, source/optimizer/row_group_pruner.loup. ORDER BY + LIMIT to TopN (limits up to the upstream threshold, offsets folded, through projections), TopN boundary values pushed into scans as dynamic filters, and row groups reordered or skipped by their min/max statistics for ORDER BY ... LIMIT (NULLS FIRST/LAST edge cases). Depends on: E08.3, E07.43, E13. Tests: test/optimizer/topn/topn_optimizer.test, test/optimizer/topn/complex_top_n.test, test/sql/topn (21). Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/optimizer/topn_optimization.benchmark and topn_large_optimization.benchmark run within 2x of the reference.

- **E08.38** Upstream: src/optimizer/topn_window_elimination.cpp. Loup: source/optimizer/topn_window_elimination.loup. Filters on row_number() <= N over a partition become arg_min/arg_max(_n) or min/max(_n) aggregates with UNNEST of structs, with a late-materialization variant joining back on rowid, fallbacks when N reaches the aggregate limit, set operations and CTE references above, mixed partition types, and nullability checks (NotNullExpressionAnalyzer, E07.6). Depends on: E08.27, E08.39. Tests: test/optimizer/topn_window_elimination.test_slow, test/optimizer/topn_window_elimination_parquet.test_slow, test/optimizer/issue_20928.test, test/optimizer/issue_21011.test, test/optimizer/issue_topn_window_elimination_cte_mixed_partition_types.test, test/sql/optimizer/topn_window_elimination_max_n.test, test/sql/optimizer/topn_window_elimination_multiplicity.test, test/sql/optimizer/topn_window_set_elimination.test. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/optimizer/topn_window_elimination.benchmark runs within 2x of the reference.

- **E08.39** Upstream: src/optimizer/late_materialization.cpp, src/optimizer/late_materialization_helper.cpp. Loup: source/optimizer/late_materialization.loup. For TopN, LIMIT and sample over a scan with row ids, scan only the ordering columns, then join back on rowid for the rest (late_materialization_max_rows; large limits only without preserve_insertion_order), re-indexing the copied scan. Depends on: E08.37, E07.7. Tests: test/sql/topn/top_n_materialization.test. Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.

- **E08.40** Upstream: src/optimizer/window_self_join.cpp. Loup: source/optimizer/window_self_join.loup. Constant-frame windowed aggregates over a partition rewritten into an aggregate joined back to the input on the partition keys. Depends on: E08.3, E07.7. Tests: test/sql/optimizer/test_window_self_join.test, test/sql/optimizer/window_self_join_optimizer_csv.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.41** Upstream: src/optimizer/cte_inlining.cpp, src/optimizer/cte_filter_pusher.cpp. Loup: source/optimizer/cte_inlining.loup, source/optimizer/cte_filter_pusher.loup. Inline CTEs referenced once, or not explicitly MATERIALIZED and cheap (not ending in an aggregate or DISTINCT, no volatile functions), copying the plan with fresh indexes for multiple references; push the OR of all readers' filters into a materialized CTE definition. Depends on: E08.14, E07.7. Tests: test/optimizer/cte_inlining.test, test/sql/optimizer/plan/test_filter_pushdown_materialized_cte.test, test/sql/cte/materialized/cte_filter_pusher.test, test/sql/cte/materialized/automatic_cte_materialization.test_slow, benchmark/micro/cte/materialized_cte.benchmark. Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and benchmark/micro/cte/ runs within 2x of the reference.

- **E08.42** Upstream: src/optimizer/common_subplan_optimizer.cpp. Loup: source/optimizer/common_subplan_optimizer.loup. Find identical subplans (operator signatures and hashes, ignoring table indexes), turn them into materialized CTEs with CTE refs that keep the original projected shape, ordered by the upstream sort of subplan infos (E08.2). Depends on: E08.41, E07.7. Tests: test/optimizer/common_subplan.test_slow, test/optimizer/issue_25819.test, test/sql/optimizer/test_common_subplan_cte_binding_order.test, test/sql/setops/union_shared_scan.test. Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.

- **E08.43** Upstream: src/optimizer/expression_heuristics.cpp. Loup: source/optimizer/expression_heuristics.loup. Cost per expression class and per function name, conjunction children and filter expressions sorted by cost (no reordering when any can throw), ties broken as libstdc++ std::sort does (E08.2). Depends on: E08.5, E08.2. Tests: test/optimizer/expression_rewriter/functions_that_error_are_not_reordered.test, test/sql/filter/test_illegal_filters.test. Done when: the named tests pass and filter order in EXPLAIN is equal in the E08.4 harness.

### E08.s8 · Unit tests, suite sweeps, performance and leaks (2027-11-23 to 2027-12-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E08.44 | Optimizer unit tests | task | p1 | wi_985HJHHK0CWG |
| E08.45 | Sweep: test/optimizer passes unchanged | task | p1 | wi_Z45QVPN62250 |
| E08.46 | Sweep: test/sql/optimizer, test/sql/topn and test/sql/explain pass unchanged | task | p1 | wi_WY2YJQ1NXPKD |
| E08.47 | Performance: optimizer time and plan quality against the reference | task | p2 | wi_E5RZRNN3EQ1A |
| E08.48 | Leak check: repeated optimization | task | p2 | wi_PASW7MA2G9DR |

- **E08.44** Loup: tests/unit/optimizer/. Where sqllogictest cannot reach: matcher binding order, FilterCombiner on synthetic inputs, JoinRelationSetManager interning, DPhyp pair counts, cardinality estimator numerics compared with values recorded from the reference build, container-order and sort-order emulation (E08.2), and a column-binding verification run after every pass, plus the two upstream C++ tests (test/optimizer/filter_pushdown_alias.cpp: pushdown keeps the scan column name in BoundColumnRef aliases; test/optimizer/union_alls.cpp: 500 chained UNION ALLs plan without failing) rewritten in Loup. Depends on: E08.s2. Done when: tools/test.sh runs them green under loup test and natively.

- **E08.45** Tests: test/optimizer. Done when: all 143 sqllogictest files under test/optimizer (filter_pushdown_alias.cpp and union_alls.cpp are C++ tests ported as Loup unit tests in E08.44) pass unchanged under the Loup runner, including under test/configs/enable_verification.json with the upstream skip list.

- **E08.46** Tests: test/sql/optimizer (40), test/sql/topn (21), test/sql/explain (6). Done when: all 67 files pass unchanged under the Loup runner.

- **E08.47** Loup: tests/compat/perf/. Optimizer phase time (profiling metrics per pass) on the 99 TPC-DS, 22 TPC-H and 113 JOB queries, benchmark/micro/optimizer/, benchmark/micro/join/join_order_optimizer_should_respect_limit.benchmark, benchmark/micro/join/prefer_right_deep_join_trees.benchmark and benchmark/micro/pushdown/. Depends on: E35, E26. Done when: total optimizer time is within 2x of the reference and the benchmarks named here run within 2x of the reference.

- **E08.48** Loup: tests/compat/leak/. Optimize the TPC-DS and JOB queries 10,000 times each (EXPLAIN and PREPARE/EXECUTE) under tools/leakcheck (E35); the plan-rewriting passes that drop or copy subtrees (CTE inlining, common subplans, deliminator, late materialization) are the likely leaks. Depends on: E35. Done when: resident memory is flat after warm-up and leakcheck reports no growth.

## E09 Execution core: plan generator, expressions, pipelines, scheduler

2027-04-05 to 2027-08-13 · `wi_TGP0NSXHASH4`

### E09.s1 · Loup design and the physical operator framework (2027-04-05 to 2027-04-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.1 | Design: physical operators, operator states and plan ownership in Loup | task | p1 | wi_TGZ3BV5ZVB7D |
| E09.2 | PhysicalOperator base, CachingPhysicalOperator and operator states | feature | p1 | wi_128HBNVBVVXS |

- **E09.1** Upstream: src/include/duckdb/execution/physical_operator.hpp, src/include/duckdb/execution/physical_plan_generator.hpp. Loup: source/execution/physical_operator.loup. Decide how C++ virtual dispatch becomes Loup code: PhysicalOperator has some 30 virtual hooks in three roles (source, operator, sink) plus Cast<T>() downcasts, and every operator subclasses Global/Local Sink/Source/Operator states. Decide who owns operators (upstream: the PhysicalPlan arena; operators hold references to children), how per-PhysicalType template instantiations are written without templates, that hashes and salts use explicit wrapping arithmetic (Loup int arithmetic is checked), and how per-row buffers avoid Loup list-value copies (list fields are values). Depends on: E03, E04. Done when: a design note under specs/ is agreed and E09.6, E09.20 and a sink (E10 ungrouped COUNT) are written on it.

- **E09.2** Upstream: src/execution/physical_operator.cpp, src/include/duckdb/execution/physical_operator_states.hpp, src/include/duckdb/execution/execution_context.hpp, src/include/duckdb/execution/progress_data.hpp, src/include/duckdb/execution/physical_table_scan_enum.hpp. Loup: source/execution/physical_operator.loup. Base defaults (the "not implemented" errors for missing Sink/GetData), BuildPipelines default, GetSources, EstimatedThreadCount, CanSaturateThreads, SelectOperatorCachingMode, and CachingPhysicalOperator, which buffers small output chunks until a vector fills (never for LIST/MAP/ARRAY or structs containing them; off with enable_caching_operators or in streaming results). Result enums (OperatorResultType, SinkResultType, SourceResultType, finalize types) exactly as upstream. Depends on: E09.1. Tests: test/sql/settings/enable_caching_operators.test_slow. Done when: the test passes and every operator task of E09-E17 builds on this base.

### E09.s2 · Expression executor (2027-04-19 to 2027-05-03)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.3 | ExpressionExecutor core: states, references, constants, parameters, casts and functions | feature | p1 | wi_ESQW2X6SE5BZ |
| E09.4 | Comparison, conjunction, BETWEEN and adaptive filters | feature | p1 | wi_5GQTGQV7JKJ0 |
| E09.5 | CASE and operator expressions: IN, NOT, IS NULL, COALESCE, TRY | feature | p1 | wi_RJBXFJPTSW0B |
| E09.6 | Unit tests for the expression executor | task | p2 | wi_XDFMP88XTH3Y |

- **E09.3** Upstream: src/execution/expression_executor.cpp, src/execution/expression_executor_state.cpp, src/execution/expression_executor/execute_reference.cpp, src/execution/expression_executor/execute_constant.cpp, src/execution/expression_executor/execute_parameter.cpp, src/execution/expression_executor/execute_cast.cpp, src/execution/expression_executor/execute_function.cpp. Loup: source/execution/expression_executor.loup, source/execution/expression_executor/. Execute (vector result), Select (true/false selection vectors), ExecuteScalar and TryEvaluateScalar, the per-expression state tree with function local state, TRY_CAST and cast error context, verification of function results in debug builds, volatile functions re-evaluated per row. Depends on: E03, E04, E07, E18. Tests: test/sql/projection/test_scalar_projection.test, test/sql/projection/test_complex_expressions.test, test/sql/cast/test_try_cast.test. Done when: these pass unchanged.

- **E09.4** Upstream: src/execution/expression_executor/execute_comparison.cpp, src/execution/expression_executor/execute_conjunction.cpp, src/execution/expression_executor/execute_between.cpp, src/execution/adaptive_filter.cpp, src/include/duckdb/execution/adaptive_filter.hpp. Loup: source/execution/expression_executor/execute_comparison.loup, source/execution/adaptive_filter.loup. Selection-based comparisons for all physical types including nested types and IS [NOT] DISTINCT FROM, AND/OR short-circuit on selection vectors, BETWEEN as two comparisons, and the adaptive filter that reorders conjunction children by measured cost with random swaps (results must not depend on the order, so errors from a later child must not fire on rows an earlier child removed). Depends on: E09.3, E04. Tests: test/sql/conjunction, test/sql/function/generic/test_between.test, test/sql/function/generic/test_between_sideeffects.test, test/sql/function/operator/test_comparison.test, test/sql/filter/test_constant_comparisons.test. Done when: these pass unchanged.

- **E09.5** Upstream: src/execution/expression_executor/execute_case.cpp, src/execution/expression_executor/execute_operator.cpp. Loup: source/execution/expression_executor/execute_case.loup, source/execution/expression_executor/execute_operator.loup. CASE evaluates each THEN only on the rows its WHEN selected (an error in a branch that no row takes must not be raised), IN lists as OR-ed comparisons with NULL semantics, COALESCE evaluating arguments lazily on remaining NULL rows, TRY catching errors per row and yielding NULL. Depends on: E09.3. Tests: test/sql/function/generic/test_case.test_slow, test/sql/function/generic/case_short_circuit.test, test/sql/function/generic/case_condition.test, test/sql/function/generic/test_in.test, test/sql/projection/coalesce_error.test, test/sql/projection/test_coalesce.test_slow, test/sql/error/test_try_expression.test_slow. Done when: these pass unchanged.

- **E09.6** Loup: tests/unit/execution/expression_executor_test.lpscr. Execute and Select over flat, constant, dictionary and sequence vectors with selection vectors and NULLs, for every expression class; adaptive-filter reordering must not change results. Depends on: E09.3, E09.4, E09.5. Done when: the unit tests run under tools/test.sh in interpreted and native modes.

### E09.s3 · Physical plan generation (2027-05-04 to 2027-05-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.7 | Physical plan generator, column binding resolution and physical EXPLAIN | feature | p1 | wi_JZXCDQ9V2PY2 |

- **E09.7** Upstream: src/execution/physical_plan_generator.cpp, src/execution/column_binding_resolver.cpp, src/execution/physical_plan/plan_create_secret.cpp. Loup: source/execution/physical_plan_generator.loup, source/execution/column_binding_resolver.loup, source/execution/physical_plan/. Dispatch over every LogicalOperatorType (each plan_*.cpp is ported with its operator task in E09-E17), ResolveAndPlan turning column bindings into BoundReferenceExpressions ("Failed to bind column reference" internal errors), the PhysicalPlan arena, PreserveInsertionOrder/UseBatchIndex helpers, extension operators, the debug_verify_vector root wrapper (E09.30), and planning for operators owned by E21 and E24 (COPY TO picks batch, per-thread or partitioned writers; COPY DATABASE; EXPORT; CREATE SECRET). Physical EXPLAIN text comes from each operator's ParamsToString through the tree renderer (E02) and must match byte for byte. Depends on: E07, E08, E02, E21. Tests: test/sql/explain (6). Done when: test/sql/explain passes unchanged.

### E09.s4 · Pipelines, events and the executor (2027-05-18 to 2027-06-01)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.8 | Pipeline and MetaPipeline construction | feature | p1 | wi_NZG256AEQ963 |
| E09.9 | PipelineExecutor: push-based chunk flow, caching flush and batch indexes | feature | p1 | wi_4F9B2XT6YV21 |
| E09.10 | Events and the pipeline lifecycle | feature | p1 | wi_5YCM6MJHXFV9 |
| E09.11 | Executor: scheduling, task loop, cancellation, errors and results | feature | p1 | wi_70HEGVPV3ZWF |

- **E09.8** Upstream: src/parallel/pipeline.cpp, src/parallel/meta_pipeline.cpp, src/include/duckdb/parallel/pipeline.hpp, src/include/duckdb/parallel/meta_pipeline.hpp. Loup: source/parallel/pipeline.loup, source/parallel/meta_pipeline.loup. Split the plan at sinks into pipelines (source, operators, sink), child meta-pipelines for build sides, union pipelines, finish-pipeline dependencies, recursive-CTE meta-pipelines, and Pipeline::Schedule deciding parallelism from the source's MaxThreads; batch-index assignment for order-preserving sinks. Depends on: E09.2. Tests: test/sql/parallelism/intraquery/depth_first_evaluation.test_slow, test/sql/parallelism/intraquery/depth_first_evaluation_union_and_join.test, test/sql/setops/union_pipeline.test. Done when: these pass and unit tests (E09.31) check pipeline shapes of join, union and CTE plans.

- **E09.9** Upstream: src/parallel/pipeline_executor.cpp, src/include/duckdb/parallel/pipeline_executor.hpp. Loup: source/parallel/pipeline_executor.loup. Execute with a chunk budget, the in-process operator stack for HAVE_MORE_OUTPUT, FinalExecute and TryFlushCachingOperators at the end, BLOCKED results from sources and sinks (interrupts, E09.15), NextBatch with the minimum batch index, PushFinalize, and the profiler hooks around each operator. Depends on: E09.8, E24. Tests: test/sql/limit/streaming_limit_pipeline_flush.test, test/sql/limit/streaming_limit_pipeline_flush2.test, test/sql/parallelism/intraquery/test_simple_parallelism.test. Done when: these pass unchanged.

- **E09.10** Upstream: src/parallel/event.cpp, src/parallel/base_pipeline_event.cpp, src/parallel/pipeline_event.cpp, src/parallel/pipeline_initialize_event.cpp, src/parallel/pipeline_prepare_finish_event.cpp, src/parallel/pipeline_finish_event.cpp, src/parallel/pipeline_complete_event.cpp, src/include/duckdb/parallel/event.hpp. Loup: source/parallel/event.loup, source/parallel/pipeline_event.loup. The event DAG per pipeline (initialize, run, prepare-finish, finish, complete), dependency counting, Finalize results that reschedule (SinkFinalizeType::BLOCKED, NO_OUTPUT_POSSIBLE) and operators that insert their own events (hash join, aggregate, window finalize tasks). Depends on: E09.8. Tests: test/sql/parallelism/intraquery/test_parallel_nested_aggregates.test. Done when: the test passes and the event order matches upstream in unit tests.

- **E09.11** Upstream: src/parallel/executor.cpp, src/include/duckdb/execution/executor.hpp, src/include/duckdb/execution/task_error_manager.hpp. Loup: source/parallel/executor.loup. ScheduleEvents over all meta-pipelines (with the cycle check), ExecuteTask for pending queries (dry runs, partial execution), CancelTasks on error or interrupt, the first error wins and is rethrown as the reference does, streaming result collectors that block producers, rescheduling of recursive CTE pipelines, progress for the progress bar, Reset between executions. Depends on: E09.10, E24. Tests: test/sql/parallelism/intraquery/error_in_pipeline.test, test/sql/progress_bar. Done when: these pass and a query interrupted mid-run frees every task (E09.36).

### E09.s5 · Task scheduler and threads (2027-06-02 to 2027-06-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.12 | Design: threads, atomics and task lifetime on the Loup runtime | task | p1 | wi_R0EMBSNVHK8T |
| E09.13 | TaskScheduler, worker threads and producer tokens | feature | p1 | wi_9T6E54FX0E7P |
| E09.14 | MPMC task queue (replaces third_party/concurrentqueue) | feature | p1 | wi_NJGNDN8HHQSS |
| E09.15 | Interrupts, blocked tasks and async results | feature | p1 | wi_NA37F4YGWJV3 |
| E09.16 | Order preservation and batch indexes | feature | p1 | wi_YQY56CH5FDBH |

- **E09.12** Upstream: src/include/duckdb/parallel/task_scheduler.hpp, src/include/duckdb/parallel/executor_task.hpp. Loup: source/parallel/. Map shared_ptr<Task>, weak_ptr wake-ups, atomics, mutexes, condition variables, thread-local contexts and semaphores onto the E01 platform layer and Loup reference counting; decide how worker threads hold tasks that a blocked operator later reschedules, and the single-threaded mode for a target without threads (upstream DUCKDB_NO_THREADS; first Helios bring-up). Depends on: E01. Done when: the note is agreed and E01 offers every primitive it needs.

- **E09.13** Upstream: src/parallel/task_scheduler.cpp, src/parallel/executor_task.cpp, src/parallel/task_executor.cpp, src/parallel/task_notifier.cpp, src/parallel/thread_context.cpp, src/include/duckdb/parallel/task.hpp, src/include/duckdb/parallel/task_counter.hpp, src/include/duckdb/parallel/parallel_destroy_task.hpp. Loup: source/parallel/task_scheduler.loup, source/parallel/task_executor.loup. SET threads and external_threads, RelaunchThreads, ExecuteForever with semaphore signalling, per-producer dequeue, YieldThread, CPU id estimation through the platform, pin_threads and scheduler_process_partial, allocator flush settings accepted and stored (jemalloc is dropped), TaskExecutor for helper task groups and ParallelDestroyTask. Depends on: E09.12, E09.14, E01. Tests: test/sql/settings/setting_threads.test, test/sql/parallelism/intraquery/test_verify_parallelism.test. Done when: these pass unchanged.

- **E09.14** Upstream: third_party/concurrentqueue/, src/include/duckdb/parallel/concurrentqueue.hpp. Loup: source/lib/concurrentqueue/. The queue the scheduler uses: enqueue and bulk enqueue under a producer token, dequeue from a given producer or any, approximate size, and the lightweight semaphore. A mutex and condition-variable queue is acceptable if E09.35 meets its target; otherwise lock-free. Use a Loup runtime queue instead if one exists that runs natively and freestanding. Depends on: E01. Done when: a stress unit test (N producers, M consumers, no loss, no duplicates) passes natively and under the leak check.

- **E09.15** Upstream: src/parallel/interrupt.cpp, src/parallel/async_result.cpp, src/include/duckdb/parallel/interrupt.hpp, src/include/duckdb/parallel/async_result.hpp, src/include/duckdb/parallel/sleep_async_task.hpp. Loup: source/parallel/interrupt.loup, source/parallel/async_result.loup. InterruptState callbacks that reschedule a blocked task (weak reference) or wake the waiting thread; AsyncResult running AsyncTasks as executor tasks with a completion counter; the sleep tasks used by the async debug mode. Depends on: E09.13. Done when: unit tests with a blocking source and a blocking sink pass natively, and buffered result collectors (E09.25) block and resume.

- **E09.16** Upstream: src/include/duckdb/execution/partition_info.hpp. Loup: source/execution/partition_info.loup. Partition data (batch index, partition values) from sources, preserve_insertion_order through the plan generator, batch-aware sinks (limit, collectors, insert, COPY) receiving batches out of order and emitting in order. Depends on: E09.9. Tests: test/sql/limit/test_preserve_insertion_order.test, test/sql/parallelism/intraquery/parallel_materialization.test_slow, test/sql/copy/parquet/copy_preserve_order.test_slow. Done when: these pass unchanged.

### E09.s6 · Scans, projection and filter (2027-06-16 to 2027-06-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.17 | Table scan operator and its plan | feature | p1 | wi_CK9YWY4HAVVY |
| E09.18 | The seq_scan table function over DuckDB tables | feature | p1 | wi_HPH0K2M51Q2M |
| E09.19 | Small scans: column data, dummy, empty result and VALUES | feature | p1 | wi_M995ZX6RCMJH |
| E09.20 | Projection and filter operators | feature | p1 | wi_CTR3Q0PWMZJF |
| E09.21 | UNNEST, table in-out functions and PIVOT | feature | p1 | wi_CZ8NP247VCDN |

- **E09.17** Upstream: src/execution/operator/scan/physical_table_scan.cpp, src/execution/physical_plan/plan_get.cpp, src/include/duckdb/execution/operator/scan/physical_table_scan.hpp. Loup: source/execution/operator/scan/physical_table_scan.loup, source/execution/physical_plan/plan_get.loup. PhysicalTableScan over any table function: global and local init, projection ids, table filters and dynamic filters, partition data and progress, EXPLAIN parameters (Function, Projections, Filters, ~N rows). plan_get also plans in-out functions with input (casting projection first), filters that cannot be pushed (PhysicalFilter above), and virtual columns such as rowid. Depends on: E09.2, E20. Tests: test/sql/explain/test_explain_table_scan.test, test/sql/projection/test_row_id.test, test/sql/filter/test_struct_pushdown.test. Done when: these pass unchanged.

- **E09.18** Upstream: src/function/table/table_scan.cpp. Loup: source/function/table/table_scan.loup. Parallel row-group scans with filter pushdown into storage, row-id and virtual columns, statistics and cardinality, partition data and stats, row-group ordering for TopN, bind-data serialization. The index-scan path in the same file (DuckIndexScanState, TryScanIndex) is E17. Depends on: E13, E14, E15. Tests: test/sql/filter/test_zonemap.test_slow, test/sql/filter/test_zonemap_segment.test, test/sql/select, test/sql/projection/coalesce_rowid.test. Done when: these pass unchanged.

- **E09.19** Upstream: src/execution/operator/scan/physical_column_data_scan.cpp, src/execution/operator/scan/physical_dummy_scan.cpp, src/execution/operator/scan/physical_empty_result.cpp, src/execution/operator/scan/physical_expression_scan.cpp, src/execution/physical_plan/plan_column_data_get.cpp, src/execution/physical_plan/plan_dummy_scan.cpp, src/execution/physical_plan/plan_empty_result.cpp, src/execution/physical_plan/plan_expression_get.cpp. Loup: source/execution/operator/scan/. The column data scan also serves CTE scans, delim scans (E11) and recursive-CTE working tables; the expression scan evaluates VALUES rows, including ones with subqueries, one row at a time. Depends on: E09.2, E04. Tests: test/sql/projection/test_value_list.test, test/sql/projection/test_many_values.test_slow, test/sql/select/test_select_empty_table.test. Done when: these pass unchanged.

- **E09.20** Upstream: src/execution/operator/projection/physical_projection.cpp, src/execution/operator/filter/physical_filter.cpp, src/execution/physical_plan/plan_projection.cpp, src/execution/physical_plan/plan_filter.cpp. Loup: source/execution/operator/projection/physical_projection.loup, source/execution/operator/filter/physical_filter.loup. Projection (and the join projection helper), filter as a caching operator using Select, plan_filter merging conjunctions and removing redundant projections. Depends on: E09.3, E09.4. Tests: test/sql/projection, test/sql/filter. Done when: both directories pass unchanged.

- **E09.21** Upstream: src/execution/operator/projection/physical_unnest.cpp, src/execution/operator/projection/physical_tableinout_function.cpp, src/execution/operator/projection/physical_pivot.cpp, src/execution/physical_plan/plan_unnest.cpp, src/execution/physical_plan/plan_pivot.cpp. Loup: source/execution/operator/projection/. UNNEST in the select list with several lists padded with NULLs to the longest, empty and NULL lists producing no rows; in-out table functions with projected input columns and WITH ORDINALITY; the PIVOT operator that maps grouped rows onto pivot columns. Depends on: E09.3, E20. Tests: test/sql/ordinality, test/sql/types/list/unnest_null_empty.test, test/sql/types/list/unnest_types.test, test/sql/types/list/unnest_table_function.test, test/sql/types/struct/unnest_struct.test, test/sql/pivot. Done when: these pass unchanged.

### E09.s7 · Limit, sample and result collection (2027-07-01 to 2027-07-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.22 | LIMIT, OFFSET, streaming limit and LIMIT PERCENT | feature | p1 | wi_QA6AFJG3AC6A |
| E09.23 | Reservoir sampling structures and persisted table samples | feature | p2 | wi_C4ZCMJT3EFN0 |
| E09.24 | Sample operators: USING SAMPLE, TABLESAMPLE, reservoir, Bernoulli and system | feature | p2 | wi_J80V971YNCTH |
| E09.25 | Result collectors: materialized, streaming, batch and buffered | feature | p1 | wi_KABSPD5DQ7DH |

- **E09.22** Upstream: src/execution/operator/helper/physical_limit.cpp, src/execution/operator/helper/physical_streaming_limit.cpp, src/execution/operator/helper/physical_limit_percent.cpp, src/execution/physical_plan/plan_limit.cpp. Loup: source/execution/operator/helper/physical_limit.loup. Order-preserving parallel LIMIT that buffers per batch and emits in batch order, streaming limit when order does not matter, LIMIT/OFFSET from expressions and parameters (negative and overflow errors as upstream), LIMIT n PERCENT materializing its input. Depends on: E09.16. Tests: test/sql/limit (11), test/sql/order/test_limit.test, test/sql/order/test_limit_percent.test, test/sql/order/negative_offset.test, test/sql/order/limit_parameter.test. Done when: these pass unchanged.

- **E09.23** Upstream: src/execution/sample/reservoir_sample.cpp, src/execution/sample/base_reservoir_sample.cpp, src/include/duckdb/execution/reservoir_sample.hpp. Loup: source/execution/sample/reservoir_sample.loup. Weighted reservoir sampling with a seeded random engine (E02 PCG) so the same seed gives the same sample, the percentage reservoir, merging thread-local samples, vacuuming, and the serialized ReservoirChunk that tables persist as their sample (byte-compatible with the reference). Depends on: E02, E13. Tests: test/sql/sample/table_samples, test/sql/sample/same_seed_same_sample.test, test/sql/sample/same_seed_same_sample_vec_size_2.test. Done when: these pass unchanged and a sample written by the reference reads back identically.

- **E09.24** Upstream: src/execution/operator/helper/physical_reservoir_sample.cpp, src/execution/operator/helper/physical_streaming_sample.cpp, src/execution/physical_plan/plan_sample.cpp. Loup: source/execution/operator/helper/physical_reservoir_sample.loup. Reservoir sampling as a sink, Bernoulli and system sampling as streaming operators, seeds and the errors for unsupported combinations. Depends on: E09.23. Tests: test/sql/sample (22), test/sql/parallelism/intraquery/parallel_sample.test. Done when: these pass unchanged.

- **E09.25** Upstream: src/execution/operator/helper/physical_result_collector.cpp, src/execution/operator/helper/physical_materialized_collector.cpp, src/execution/operator/helper/physical_batch_collector.cpp, src/execution/operator/helper/physical_buffered_collector.cpp, src/execution/operator/helper/physical_buffered_batch_collector.cpp. Loup: source/execution/operator/helper/physical_result_collector.loup. Choose the collector from streaming vs materialized results and order preservation; buffered collectors block producers when the client buffer is full and resume on fetch (E09.15). Depends on: E09.16, E24. Tests: test/sql/parallelism/intraquery/parallel_materialization.test_slow, test/sql/outofcore/buffer_managed_query_result.test_slow. Done when: these pass and E24 streaming results run on these collectors.

### E09.s8 · Set operations, CTEs and utility operators (2027-07-15 to 2027-07-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.26 | UNION and set-operation planning | feature | p1 | wi_V7FF4EWY1SYY |
| E09.27 | Materialized CTEs | feature | p1 | wi_PT76C01ZYPCK |
| E09.28 | Recursive CTEs and USING KEY | feature | p1 | wi_BB0F9A5GA432 |
| E09.29 | Session operators: SET, RESET, variables, transactions, PRAGMA, PREPARE, EXECUTE, LOAD | feature | p1 | wi_2M8970P2B4NG |
| E09.30 | EXPLAIN ANALYZE, VACUUM, ANALYZE and vector verification | feature | p2 | wi_AP4WDMR3N68N |

- **E09.26** Upstream: src/execution/operator/set/physical_union.cpp, src/execution/physical_plan/plan_set_operation.cpp. Loup: source/execution/operator/set/physical_union.loup, source/execution/physical_plan/plan_set_operation.loup. UNION ALL as pipeline union (ordered child meta-pipelines when order matters), UNION as UNION ALL plus a distinct hash aggregate, EXCEPT/INTERSECT as anti/semi hash joins (E11) with row_number windows for the ALL variants (E12), UNION BY NAME. Depends on: E09.8, E10, E11, E12. Tests: test/sql/setops (24). Done when: test/sql/setops passes unchanged.

- **E09.27** Upstream: src/execution/operator/set/physical_cte.cpp, src/execution/physical_plan/plan_cte.cpp. Loup: source/execution/operator/set/physical_cte.loup. Materialize the CTE once into a ColumnDataCollection and scan it from every reference (CTE scans via E09.19), with the pipeline dependencies that make the materialization run first. Depends on: E09.19. Tests: test/sql/cte/materialized, test/sql/cte/test_cte.test, test/sql/cte/test_cte_in_cte.test. Done when: these pass unchanged.

- **E09.28** Upstream: src/execution/operator/set/physical_recursive_cte.cpp, src/execution/physical_plan/plan_recursive_cte.cpp. Loup: source/execution/operator/set/physical_recursive_cte.loup. Iterate working table to intermediate table, re-executing the recursive pipelines each round (Executor rescheduling), UNION deduplication through an aggregate hash table (E10), USING KEY with the recurring table, and the deprecation warning text for UNION in USING KEY. Depends on: E09.11, E10. Tests: test/sql/cte/test_recursive_cte_union.test, test/sql/cte/test_recursive_cte_union_all.test, test/sql/cte/test_recursive_cte_recurring.test, test/sql/cte/recursive_cte_key_variant.test_slow, test/sql/cte/recursive_cte_complex_pipelines.test, test/sql/cte/warn_deprecated_union_in_using_key.test. Done when: these pass unchanged.

- **E09.29** Upstream: src/execution/operator/helper/physical_set.cpp, src/execution/operator/helper/physical_reset.cpp, src/execution/operator/helper/physical_set_variable.cpp, src/execution/operator/helper/physical_transaction.cpp, src/execution/operator/helper/physical_pragma.cpp, src/execution/operator/helper/physical_prepare.cpp, src/execution/operator/helper/physical_execute.cpp, src/execution/operator/helper/physical_load.cpp, src/execution/physical_plan/plan_set.cpp, src/execution/physical_plan/plan_reset.cpp, src/execution/physical_plan/plan_pragma.cpp, src/execution/physical_plan/plan_prepare.cpp, src/execution/physical_plan/plan_execute.cpp, src/execution/physical_plan/plan_simple.cpp. Loup: source/execution/operator/helper/. SET/RESET with GLOBAL, SESSION and LOCAL scopes and the reference's errors for unknown settings (with suggestions), SET VARIABLE, BEGIN/COMMIT/ROLLBACK and auto-commit, PRAGMA calls, PREPARE and EXECUTE (rebinding when parameters change types), LOAD/INSTALL of a statically linked extension as a no-op (D7), CREATE SECRET and UPDATE EXTENSIONS as thin calls into E24 (secret manager, extension registry). plan_simple also plans ALTER, DROP, ATTACH and DETACH (operators in E16). Depends on: E24, E15. Tests: test/sql/variables, test/sql/settings/setting_alias.test, test/sql/prepared, test/sql/settings/reset. Done when: these pass unchanged.

- **E09.30** Upstream: src/execution/operator/helper/physical_explain_analyze.cpp, src/execution/operator/helper/physical_vacuum.cpp, src/execution/operator/helper/physical_verify_vector.cpp, src/execution/physical_plan/plan_explain.cpp, src/execution/physical_plan/plan_vacuum.cpp. Loup: source/execution/operator/helper/. EXPLAIN [ANALYZE] output as a column data scan of the rendered text (explain_output setting), ANALYZE recomputing distinct-count statistics (E14), VACUUM, and PhysicalVerifyVector, which rewrites chunks into dictionary, constant, sequence and nested shapes for debug_verify_vector. Depends on: E09.7, E14, E24. Tests: test/sql/explain/test_explain_analyze.test, test/sql/vacuum, test/sql/vector_types, test/configs/variant_vector.json. Done when: these pass unchanged.

### E09.s9 · Unit tests, sweeps, performance and leak checks (2027-07-30 to 2027-08-13)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E09.31 | Unit tests for pipelines, the scheduler and interrupts | task | p2 | wi_SF8TBTWAR2W6 |
| E09.32 | test/sql/projection, filter, conjunction and select pass unchanged | task | p1 | wi_8JWR13H2RKM0 |
| E09.33 | test/sql/limit, sample, ordinality, variables, vacuum and vector_types pass unchanged | task | p1 | wi_G51QV42VM7WX |
| E09.34 | test/sql/parallelism passes unchanged | task | p1 | wi_EPTT5SGM5NBE |
| E09.35 | Performance: execution core within 2x of the reference | task | p2 | wi_0DEFJZG99F7A |
| E09.36 | Native leak check of the execution core | task | p2 | wi_8KBHA631FQEV |

- **E09.31** Loup: tests/unit/parallel/. Pipeline shapes for join, union, CTE and recursive-CTE plans; event order; scheduler start, resize and stop; blocked tasks woken by interrupts; cancellation mid-query. Depends on: E09.8, E09.10, E09.13, E09.15. Done when: the tests pass in interpreted and native modes.

- **E09.32** Tests: test/sql/projection (17), test/sql/filter (14), test/sql/conjunction (2), test/sql/select (9). Done when: all 42 files pass unchanged under the Loup runner.

- **E09.33** Tests: test/sql/limit (11), test/sql/sample (22), test/sql/ordinality (3), test/sql/variables (1), test/sql/vacuum (2), test/sql/vector_types (2). Done when: all 41 files pass unchanged.

- **E09.34** The interquery files exercise concurrent appends, checkpoints, index and catalog changes and need E13, E15 and E17 too. Depends on: E13, E15, E17. Tests: test/sql/parallelism (70: intraquery 11, interquery 58). Done when: all 70 files pass unchanged, natively, with threads set as the tests ask.

- **E09.35** Measure with E35's benchmark runner on the same host and thread count; TPC-H SF1 at 1, 4 and all threads to check scaling of the scheduler. Depends on: E35. Tests: benchmark/micro/case, benchmark/micro/filter, benchmark/micro/limit, benchmark/micro/result_collection, benchmark/micro/cte, benchmark/tpch. Done when: each named benchmark is within 2x of reference DuckDB v1.5.6 and TPC-H SF1 speeds up with threads as the reference does (within 25%).

- **E09.36** Loup: tools/leakcheck (E35). Long runs: 100k small queries in one connection, repeated parallel TPC-H SF0.1 queries, queries cancelled mid-pipeline and queries that fail in a worker thread. Depends on: E35. Done when: resident memory is flat over the run and no task, chunk or operator state is left alive.

## E10 Aggregation: hash tables and aggregate operators

2027-05-17 to 2027-09-17 · `wi_CWEVETG048BX`

### E10.s1 · Design, aggregate objects and hash tables (2027-05-17 to 2027-06-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E10.1 | Design: aggregate states inside row layouts and aggregate callbacks in Loup | task | p1 | wi_GYEC5D2W34A0 |
| E10.2 | Aggregate objects, grouped aggregate data and FILTER | feature | p1 | wi_9VFEZ488GYGZ |
| E10.3 | GroupedAggregateHashTable: salted linear probing, find-or-create, combine and scan | feature | p1 | wi_PN6ADKKD9VE9 |
| E10.4 | RadixPartitionedHashTable: thread-local tables, radix bits, finalize and scan | feature | p1 | wi_7S7069P18FKF |

- **E10.1** Upstream: src/include/duckdb/execution/operator/aggregate/aggregate_object.hpp. Loup: source/execution/operator/aggregate/. Aggregate functions work on raw state bytes at an offset inside TupleDataCollection rows (state_size, initialize, update, simple_update, combine, finalize, destructor), with heap data in an arena. Decide how states are typed views over row bytes in Loup, how per-type templated aggregates (E19) are expressed, and how states owning heap memory (string_agg, list, sorted aggregates) are destroyed when a hash table is abandoned, spilled or cancelled. Depends on: E04, E19. Done when: the note is agreed and count, sum, min and max run grouped and ungrouped on it.

- **E10.2** Upstream: src/execution/operator/aggregate/aggregate_object.cpp, src/execution/operator/aggregate/grouped_aggregate_data.cpp. Loup: source/execution/operator/aggregate/aggregate_object.loup, source/execution/operator/aggregate/grouped_aggregate_data.loup. AggregateObject (aligned state sizes, payload counts, filter index, ordering dependency), AggregateFilterData that evaluates FILTER (WHERE ...) per aggregate before update, GroupedAggregateData (group expressions, payload types, grouping functions). Depends on: E10.1, E09.s2. Tests: test/sql/aggregate/aggregates/test_simple_filter.test, test/sql/filter/test_filter_clause.test_slow. Done when: these pass unchanged.

- **E10.3** Upstream: src/execution/aggregate_hashtable.cpp, src/execution/base_aggregate_hashtable.cpp, src/include/duckdb/execution/ht_entry.hpp, src/include/duckdb/execution/aggregate_hashtable.hpp. Loup: source/execution/aggregate_hashtable.loup. ht_entry_t packs a 48-bit row pointer with a 16-bit salt from the hash; power-of-two capacity and resize threshold; FindOrCreateGroups with RowMatcher (E04) on salt hits; the dictionary, constant and compressed group fast paths; the HyperLogLog cardinality estimate used to decide repartitioning; Combine, Abandon (hand rows to partitions), Scan and FetchAggregates. Hash arithmetic wraps. Depends on: E10.1, E04. Tests: test/sql/aggregate/group/test_group_by.test, test/sql/aggregate/group/test_group_by_large_string.test, test/sql/aggregate/group/test_group_by_nested.test, test/sql/aggregate/aggregates/test_group_on_expression.test. Done when: these pass unchanged and E10.13 unit tests pass.

- **E10.4** Upstream: src/execution/radix_partitioned_hashtable.cpp, src/include/duckdb/execution/radix_partitioned_hashtable.hpp. Loup: source/execution/radix_partitioned_hashtable.loup. RadixHTConfig choosing radix bits from threads and memory (sink capacity, external radix bits), thread-local tables that abandon into partitioned data when full, Combine, partition finalize tasks that block and resume (StateWithBlockableTasks), the scan that fills grouping-set NULLs and grouping values, progress. Depends on: E10.3, E04, E09.s5. Tests: test/sql/aggregate/group/test_group_by_parallel.test_slow, test/sql/parallelism/intraquery/test_aggregations_parallelism.test_slow, test/sql/aggregate/aggregates/test_group_by_many_groups.test_slow. Done when: these pass unchanged.

### E10.s2 · Aggregate operators (2027-06-27 to 2027-08-06)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E10.5 | Aggregate planning: ungrouped, hash, perfect-hash or partitioned; DISTINCT and DISTINCT ON | feature | p1 | wi_T9YZKNWWDGB3 |
| E10.6 | Hash aggregate operator and grouping sets | feature | p1 | wi_TTZA82XYCQBW |
| E10.7 | Ungrouped aggregate operator | feature | p1 | wi_NTC8YSMDZ145 |
| E10.8 | DISTINCT aggregates, grouped and ungrouped | feature | p1 | wi_9BJQ9D1ETX32 |
| E10.9 | ORDER BY inside aggregates (sorted aggregate wrapper) | feature | p1 | wi_J7XMG0KBYD9T |
| E10.10 | Perfect hash aggregate | feature | p2 | wi_TVF6D84X77DJ |
| E10.11 | Partitioned aggregate | feature | p2 | wi_ZTR4R10C7VM7 |

- **E10.5** Upstream: src/execution/physical_plan/plan_aggregate.cpp, src/execution/physical_plan/plan_distinct.cpp. Loup: source/execution/physical_plan/plan_aggregate.loup, source/execution/physical_plan/plan_distinct.loup. Perfect hash when group statistics give few enough bits (perfect_ht_threshold), partitioned aggregate when the scan is already partitioned on the groups, the projection that extracts aggregate inputs, DISTINCT as a group-only hash aggregate and DISTINCT ON as first() with ORDER BY. EXPLAIN must name the same operator as the reference. Depends on: E09.s3. Tests: test/sql/aggregate/distinct/test_distinct.test, test/sql/aggregate/distinct/test_distinct_on.test, test/sql/aggregate/distinct/distinct_on_order_by.test, test/optimizer/perfect_ht.test. Done when: these pass unchanged.

- **E10.6** Upstream: src/execution/operator/aggregate/physical_hash_aggregate.cpp, src/include/duckdb/execution/operator/aggregate/physical_hash_aggregate.hpp. Loup: source/execution/operator/aggregate/physical_hash_aggregate.loup. One radix table per grouping set (GROUPING SETS, ROLLUP, CUBE), GROUPING() and GROUPING_ID values, sink, combine, the finalize event and tasks, the source over all grouping sets, CanSkipRegularSink for distinct-only aggregates, ParamsToString. Depends on: E10.4, E10.2. Tests: test/sql/aggregate/grouping_sets (8), test/sql/aggregate/having (4), test/sql/aggregate/group/group_by_all.test. Done when: these pass unchanged.

- **E10.7** Upstream: src/execution/operator/aggregate/physical_ungrouped_aggregate.cpp, src/include/duckdb/execution/operator/aggregate/ungrouped_aggregate_state.hpp. Loup: source/execution/operator/aggregate/physical_ungrouped_aggregate.loup. Local states combined under a lock, simple_update fast path, the empty-input result (COUNT 0, others NULL), ordering-dependent aggregates forcing single-threaded combine order, distinct inputs through E10.8. Depends on: E10.2. Tests: test/sql/aggregate/aggregates/test_empty_aggregate.test, test/sql/aggregate/aggregates/test_scalar_aggr.test, test/sql/aggregate/aggregates/test_state_export.test. Done when: these pass unchanged.

- **E10.8** Upstream: src/execution/operator/aggregate/distinct_aggregate_data.cpp, src/include/duckdb/execution/operator/aggregate/distinct_aggregate_data.hpp. Loup: source/execution/operator/aggregate/distinct_aggregate_data.loup. A radix table per distinct input set (identical inputs share one), the distinct sink and combine paths and finalize tasks in the hash and ungrouped operators, then re-aggregation of the distinct rows. Depends on: E10.6, E10.7. Tests: test/sql/aggregate/distinct/grouped, test/sql/aggregate/distinct/ungrouped. Done when: both directories pass unchanged.

- **E10.9** Upstream: src/function/aggregate/sorted_aggregate_function.cpp. Loup: source/function/aggregate/sorted_aggregate_function.loup. Wraps any aggregate: buffers arguments and sort keys per group (in-line first, then in collections), sorts at finalize and replays into the inner aggregate; deterministic tie order as upstream. Depends on: E10.1, E12. Tests: test/sql/aggregate/aggregates/test_order_by_aggregate.test, test/sql/aggregate/aggregates/test_ordered_aggregates.test, test/sql/aggregate/aggregates/test_first_last_any_ordered.test, test/sql/aggregate/distinct/test_distinct_order_by.test. Done when: these pass unchanged.

- **E10.10** Upstream: src/execution/perfect_aggregate_hashtable.cpp, src/execution/operator/aggregate/physical_perfecthash_aggregate.cpp, src/include/duckdb/execution/perfect_aggregate_hashtable.hpp. Loup: source/execution/perfect_aggregate_hashtable.loup. Groups addressed by bit-packing (value - min) of each key with a NULL slot, required bits from statistics, thread-local tables combined at the end, scan in group order. Depends on: E10.2, E14. Tests: test/sql/aggregate/aggregates/test_perfect_ht.test, test/optimizer/perfect_ht.test. Done when: these pass and the same plans choose it as in the reference.

- **E10.11** Upstream: src/execution/operator/aggregate/physical_partitioned_aggregate.cpp. Loup: source/execution/operator/aggregate/physical_partitioned_aggregate.loup. Aggregates over input whose partition values already identify the groups (hive-partitioned or table-partitioned scans): one ungrouped state per partition value. Depends on: E10.7, E21. Tests: test/sql/copy/partitioned/partitioned_group_by.test. Done when: the test passes unchanged.

### E10.s3 · Out-of-core, tests and performance (2027-08-07 to 2027-09-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E10.12 | Out-of-core aggregation and repartitioning | feature | p2 | wi_XQ41YAC7VSHQ |
| E10.13 | Unit tests for aggregate hash tables | task | p2 | wi_6FT1B2MBAEWF |
| E10.14 | test/sql/aggregate passes unchanged | task | p1 | wi_7G4JMGVPB9P3 |
| E10.15 | Performance: grouped aggregation within 2x of the reference | task | p2 | wi_257Y2JTMM875 |
| E10.16 | Native leak check of aggregation | task | p2 | wi_KF66TW01WX9R |

- **E10.12** Partitioned data spills through the buffer manager, radix bits grow when partitions do not fit, finalize runs partition by partition within memory_limit, temporary files are removed afterwards. Depends on: E10.4, E13. Tests: test/sql/aggregate/external, test/sql/outofcore/out_of_core_aggregation.test_slow. Done when: these pass unchanged under their memory limits.

- **E10.13** Loup: tests/unit/execution/aggregate_hashtable_test.lpscr. Salt collisions, resize, abandon and repartition, combine, dictionary and constant fast paths, and state destructors running exactly once. Depends on: E10.3, E10.4. Done when: the tests pass in interpreted and native modes.

- **E10.14** The function files in aggregates need E19; qualify needs E12. Depends on: E19, E12. Tests: test/sql/aggregate (153: aggregates 91, distinct 27, group 14, grouping_sets 8, having 4, external 4, qualify 4, top level 1). Done when: all 153 files pass unchanged.

- **E10.15** Depends on: E35. Tests: benchmark/micro/aggregate, benchmark/micro/groupby-parallel, benchmark/micro/distinct, benchmark/h2oai/group. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.

- **E10.16** Loup: tools/leakcheck (E35). Repeated grouped, distinct and ordered aggregations, aggregations cancelled during finalize, and out-of-core runs. Depends on: E35. Done when: memory is flat over the run, every aggregate state destructor ran, and no temporary file is left.

## E11 Joins

2027-06-01 to 2027-10-29 · `wi_2HMZPXYRTPK8`

### E11.s1 · Design and the join framework (2027-06-01 to 2027-06-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E11.1 | Design: row pointers, salted entries and hash-table memory in Loup | task | p1 | wi_S4VPHZYW6HEB |
| E11.2 | Join base classes, outer-join markers and comparison-join planning | feature | p1 | wi_VFHNG6BPVHKZ |

- **E11.1** Upstream: src/include/duckdb/execution/join_hashtable.hpp. Loup: source/execution/join_hashtable.loup. The join hash table stores raw row pointers into TupleDataCollection blocks, chains rows through a next-pointer column, and packs salts into pointer-table entries updated with compare-and-swap during parallel builds. Decide the Loup representation (pointer type or block id plus offset), atomic CAS on pointer-table words, wrapping hash arithmetic, and how pointers survive spilling and reloading (swizzling, E04). Shared with E10. Depends on: E04, E10.s1. Done when: the note is agreed and E11.3 builds on it.

- **E11.2** Upstream: src/execution/operator/join/physical_join.cpp, src/execution/operator/join/physical_comparison_join.cpp, src/execution/operator/join/outer_join_marker.cpp, src/execution/physical_plan/plan_comparison_join.cpp, src/execution/physical_plan/plan_any_join.cpp. Loup: source/execution/operator/join/physical_join.loup, source/execution/physical_plan/plan_comparison_join.loup. BuildJoinPipelines (probe side in the current pipeline, build side as a child meta-pipeline), join conditions in EXPLAIN, outer-join match markers, and the operator choice: cross product without conditions, hash join with an equality, IEJoin for two inequalities (prefer_range_joins), piecewise merge join, nested loop below nested_loop_join_threshold, blockwise NL for arbitrary conditions. Depends on: E09.s3, E09.s4. Tests: test/sql/join/test_complex_join_expr.test, test/sql/join/empty_joins.test, test/sql/join/test_join_always_true_conditions.test. Done when: these pass and EXPLAIN shows the same join operators as the reference on test/sql/join.

### E11.s2 · Hash join (2027-07-01 to 2027-07-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E11.3 | Join hash table: build, key preparation and pointer table | feature | p1 | wi_Q2SVSDC3WNAN |
| E11.4 | Join hash table probing: inner, left, semi, anti, mark, single and right semi/anti | feature | p1 | wi_ZHZM52EDCGPM |
| E11.5 | Join hash table: full outer scans, partitions and probe spill | feature | p1 | wi_1MFEPSZ1TK4T |
| E11.6 | Hash join operator: sink, combine and finalize | feature | p1 | wi_KXEBDEKMC9GF |
| E11.7 | Hash join probe and external source phases | feature | p1 | wi_1GRHTZ6686Q1 |
| E11.8 | Runtime join filters: min/max, IN and bloom filters into probe-side scans | feature | p2 | wi_PQCXDZPPXAF1 |
| E11.9 | Perfect hash join | feature | p2 | wi_RS6WFBZ45EVV |

- **E11.3** Upstream: src/execution/join_hashtable.cpp. Loup: source/execution/join_hashtable.loup. The first part of join_hashtable.cpp (constructor through Finalize): equality and non-equality predicates, NULL keys (dropped unless IS NOT DISTINCT FROM), Build into partitioned tuple data, PrepareKeys, InsertHashes with salts and CAS, AllocatePointerTable, Merge of thread-local tables and parallel Finalize. The file (1,781 lines) is split over E11.3-E11.5; the coverage tool counts it all here. Depends on: E11.1, E04. Tests: test/sql/join/inner/test_join.test, test/sql/join/inner/test_join_duplicates.test, test/sql/join/inner/test_join_is_distinct.test, test/sql/join/inner/test_join_is_not_distinct.test. Done when: these pass unchanged.

- **E11.4** Upstream: src/include/duckdb/execution/join_hashtable.hpp. Loup: source/execution/join_hashtable.loup. ScanStructure in join_hashtable.cpp: pointer chasing with salt checks, ResolvePredicates, per-join-type Next functions, mark joins with three-valued NULL semantics for IN, single joins that raise "More than one row returned by a subquery used as an expression" when scalar_subquery_error_on_multiple_rows is set, right semi/anti marking build rows. Depends on: E11.3. Tests: test/sql/join/semianti, test/sql/join/mark, test/sql/join/left_outer, test/sql/join/inner/test_join_with_nulls.test_slow. Done when: these pass unchanged.

- **E11.5** Upstream: src/include/duckdb/execution/join_hashtable.hpp. Loup: source/execution/join_hashtable.loup. ScanFullOuter for RIGHT and FULL joins, partition sizing (GetTotalSize, SetRepartitionRadixBits), PrepareExternalFinalize choosing the partitions that fit, Repartition, ProbeAndSpill and ProbeSpill for the external probe phase. Depends on: E11.3, E13. Tests: test/sql/join/full_outer, test/sql/join/right_outer. Done when: these pass unchanged.

- **E11.6** Upstream: src/execution/operator/join/physical_hash_join.cpp, src/include/duckdb/execution/operator/join/physical_hash_join.hpp. Loup: source/execution/operator/join/physical_hash_join.loup. First part of physical_hash_join.cpp: global and local sink states, build-side projection maps, Combine, PrepareFinalize, the init, finalize and repartition events and tasks, the in-memory vs external decision against the memory budget. The file (1,636 lines) is split over E11.6-E11.8; the coverage tool counts it all here. Depends on: E11.3, E09.s4. Tests: test/sql/join/inner/test_join_types.test_slow, test/sql/join/test_hash_join_many_columns.test_slow, test/sql/join/test_string_payload.test. Done when: these pass unchanged.

- **E11.7** Upstream: src/include/duckdb/execution/operator/join/physical_hash_join.hpp. Loup: source/execution/operator/join/physical_hash_join.loup. ExecuteInternal with the caching operator state and the perfect-hash fast path, then the source: BUILD, PROBE and SCAN_HT stages over spilled partitions, the full-outer scan, task assignment and progress. Depends on: E11.6, E11.5. Tests: test/sql/join/external, test/sql/outofcore/out_of_core_hash_join.test_slow. Done when: these pass unchanged under their memory limits.

- **E11.8** Upstream: src/include/duckdb/execution/operator/join/join_filter_pushdown.hpp. Loup: source/execution/operator/join/join_filter_pushdown.loup. JoinFilterPushdownInfo in physical_hash_join.cpp: per-thread min/max of build keys, IN filters when the build side has few distinct values (dynamic_or_filter_threshold), bloom filters, all pushed as dynamic table filters (E07 planner/filter) into the probe-side scans selected by the optimizer (E08). Depends on: E11.6, E07, E08. Tests: test/sql/join/inner/test_inner_join_filter_pushdown.test, test/sql/join/semianti/test_semianti_join_filter_pushdown.test, test/sql/join/left_outer/test_left_join_filter_pushdown.test, test/sql/join/right_outer/test_right_join_filter_pushdown.test, test/sql/join/pushdown, test/sql/index/art/scan/test_hash_join_in_filter_index_scan.test. Done when: these pass unchanged.

- **E11.9** Upstream: src/execution/operator/join/perfect_hash_join_executor.cpp, src/include/duckdb/execution/operator/join/perfect_hash_join_executor.hpp. Loup: source/execution/operator/join/perfect_hash_join_executor.loup. When build keys are unique integers in a small range (from statistics), build a direct-index table and probe without hashing; fall back to the hash table on duplicates. Depends on: E11.6, E14. Tests: test/sql/join/inner/test_join_perfect_hash.test_slow. Done when: the test passes and the same joins use it as in the reference.

### E11.s3 · Delim, cross and positional joins (2027-07-31 to 2027-08-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E11.10 | Delim joins for decorrelated subqueries | feature | p1 | wi_T46KH54F9CFZ |
| E11.11 | Cross product | feature | p1 | wi_B0X7AN5TS9FF |
| E11.12 | Positional join and positional scan | feature | p2 | wi_9Z3V5Y51J1TH |

- **E11.10** Upstream: src/execution/operator/join/physical_delim_join.cpp, src/execution/operator/join/physical_left_delim_join.cpp, src/execution/operator/join/physical_right_delim_join.cpp, src/execution/physical_plan/plan_delim_join.cpp, src/execution/physical_plan/plan_delim_get.cpp. Loup: source/execution/operator/join/physical_delim_join.loup. The delim join caches one side, computes the distinct correlated columns with a hash aggregate and feeds them to delim scans (column data scans) in the other side; left and right variants and their pipeline wiring. Depends on: E11.6, E10.s2, E09.s6. Tests: test/sql/subquery, test/sql/join/set_operators/test_set_operator_reordering_with_delim_joins.test, benchmark/micro/join/delim_join_no_blowup.benchmark. Done when: test/sql/subquery passes unchanged (with E07).

- **E11.11** Upstream: src/execution/operator/join/physical_cross_product.cpp, src/execution/physical_plan/plan_cross_product.cpp. Loup: source/execution/operator/join/physical_cross_product.loup. Materialize the right side, CrossProductExecutor iterating either side depending on sizes (also used by nested loop joins). Depends on: E11.2. Tests: test/sql/join/cross_product, test/sql/join/inner/join_cross_product.test. Done when: these pass unchanged.

- **E11.12** Upstream: src/execution/operator/join/physical_positional_join.cpp, src/execution/operator/scan/physical_positional_scan.cpp, src/execution/physical_plan/plan_positional_join.cpp. Loup: source/execution/operator/join/physical_positional_join.loup. POSITIONAL JOIN pairs rows by position, padding the shorter side with NULLs; when both sides are table scans it becomes a positional scan. Depends on: E11.2, E09.s6. Tests: test/sql/join/positional. Done when: the directory passes unchanged.

### E11.s4 · Nested-loop, range and ASOF joins (2027-08-30 to 2027-09-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E11.13 | Nested loop join and its comparison kernels | feature | p1 | wi_A6NX94EYDRAW |
| E11.14 | Blockwise nested loop join (arbitrary conditions) | feature | p1 | wi_JBQH0F7SZN4B |
| E11.15 | Range join base: sorted tables for inequality joins | feature | p1 | wi_9WQ26XZ73G62 |
| E11.16 | Piecewise merge join | feature | p1 | wi_GMZHRDM5RZ1M |
| E11.17 | IEJoin: sink, sorted tables and the L1/L2 permutation | feature | p1 | wi_QVV1KRT4A0FD |
| E11.18 | IEJoin: source tasks, complex join resolution and outer results | feature | p1 | wi_310N6Y3XDPBR |
| E11.19 | ASOF join operator: partitioned sort, hash groups and probe buffer | feature | p1 | wi_704PG392ZGQK |
| E11.20 | ASOF join planning and the loop-join rewrite | feature | p1 | wi_9FQZTRJ0A6V6 |

- **E11.13** Upstream: src/execution/operator/join/physical_nested_loop_join.cpp, src/execution/nested_loop_join/nested_loop_join_inner.cpp, src/execution/nested_loop_join/nested_loop_join_mark.cpp, src/include/duckdb/execution/nested_loop_join.hpp. Loup: source/execution/operator/join/physical_nested_loop_join.loup, source/execution/nested_loop_join/. Inner NL join kernels per comparison and type, mark NL join for IN/ANY with NULL semantics, outer joins via markers, the IsSupported rules that decide when the planner uses it. Depends on: E11.2, E11.11. Tests: test/sql/join/inner/test_unequal_join.test, test/sql/join/inner/test_unequal_join_duplicates.test, test/sql/join/inner/test_lt_join.test, test/sql/join/mark/test_mark_join_types.test_slow. Done when: these pass unchanged.

- **E11.14** Upstream: src/execution/operator/join/physical_blockwise_nl_join.cpp. Loup: source/execution/operator/join/physical_blockwise_nl_join.loup. Evaluates any join condition over cross-product blocks, with outer-join markers and the source that emits unmatched right rows. Depends on: E11.11. Tests: test/sql/join/semianti/plan_blockwise_NL_join_with_mutliple_conditions.test, test/sql/join/test_nested_inequality.test, benchmark/micro/join/blockwise_nl_join.benchmark. Done when: these pass unchanged.

- **E11.15** Upstream: src/execution/operator/join/physical_range_join.cpp. Loup: source/execution/operator/join/physical_range_join.loup. Local and global sorted tables on the sort framework (E12), NULL merging (MergeNulls), the materialize event and tasks, payload slicing and SelectJoinTail for extra conditions. Depends on: E12, E11.2. Tests: test/sql/join/inner/test_range_join.test, test/sql/join/test_complex_range_join.test. Done when: these pass unchanged.

- **E11.16** Upstream: src/execution/operator/join/physical_piecewise_merge_join.cpp. Loup: source/execution/operator/join/physical_piecewise_merge_join.loup. Sorted right side, each left chunk sorted and merged; simple (semi/anti/mark) and complex resolution, outer results through the source. Depends on: E11.15. Tests: test/sql/join/iejoin/merge_join_switch.test, test/sql/join/inner/test_eq_ineq_join.test, test/sql/join/full_outer/test_full_outer_join_range.test. Done when: these pass unchanged.

- **E11.17** Upstream: src/execution/operator/join/physical_iejoin.cpp, src/include/duckdb/execution/operator/join/physical_iejoin.hpp. Loup: source/execution/operator/join/physical_iejoin.loup. First part of physical_iejoin.cpp: sinks for both sides, IEJoinUnion building the L1 and L2 sorted arrays, the permutation and the bit array with its bloom filter, the Li and permutation tasks. The file (1,635 lines) is split over E11.17-E11.18; the coverage tool counts it all here. Depends on: E11.15. Tests: test/sql/join/iejoin/test_iejoin.test, test/sql/join/iejoin/test_iejoin_events.test, test/sql/join/iejoin/test_iejoin_east_west.test, test/sql/join/iejoin/test_iejoin_sort_tasks.test_slow. Done when: these pass unchanged.

- **E11.18** Upstream: src/include/duckdb/execution/operator/join/physical_iejoin.hpp. Loup: source/execution/operator/join/physical_iejoin.loup. Second part of physical_iejoin.cpp: the global source state stages, block pair tasks, JoinComplexBlocks and ResolveComplexJoin with extra predicates, left and right outer tasks, progress. Depends on: E11.17. Tests: test/sql/join/iejoin, test/sql/outofcore/out_of_core_ie_join.test_slow. Done when: test/sql/join/iejoin (13) passes unchanged.

- **E11.19** Upstream: src/execution/operator/join/physical_asof_join.cpp, src/include/duckdb/execution/operator/join/physical_asof_join.hpp. Loup: source/execution/operator/join/physical_asof_join.loup. Both sides hash-partitioned and sorted (hashed sort, E12), AsOfHashGroup tasks, the probe buffer that walks left rows against the right run with sort-key prefix comparison, simple and complex resolution, inner/left/right/full and semi/anti/mark variants. One file of 1,674 lines; the coverage tool lists it over the limit. Depends on: E12, E11.2. Tests: test/sql/join/asof/test_asof_join.test, test/sql/join/asof/test_asof_join_inequalities.test, test/sql/join/asof/test_asof_semi_anti_mark.test, test/sql/outofcore/out_of_core_asof_join.test_slow. Done when: these pass unchanged.

- **E11.20** Upstream: src/execution/physical_plan/plan_asof_join.cpp. Loup: source/execution/physical_plan/plan_asof_join.loup. Small probe sides below asof_loop_join_threshold are rewritten as a nested-loop join plus arg_max style aggregation over row numbers; otherwise PhysicalAsOfJoin, or IEJoin under debug_asof_iejoin. Depends on: E11.19, E10. Tests: test/sql/join/asof (19), benchmark/micro/join/asof_join_small_probe.benchmark. Done when: test/sql/join/asof passes unchanged.

### E11.s5 · Tests, sweep and performance (2027-09-29 to 2027-10-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E11.21 | Unit tests for the join hash table and join kernels | task | p2 | wi_K4D54HHYT6ZS |
| E11.22 | test/sql/join passes unchanged | task | p1 | wi_2NECQVJCMVS3 |
| E11.23 | Performance: hash, range and ASOF joins within 2x of the reference | task | p2 | wi_FX9GRKAX0V8D |
| E11.24 | Native leak check of joins | task | p2 | wi_EHR0K9K93BJW |

- **E11.21** Loup: tests/unit/execution/join_hashtable_test.lpscr, tests/unit/execution/nested_loop_join_test.lpscr. Salt collisions, duplicate chains, NULL keys, each join type's result on small inputs, repartition and probe spill, NL comparison kernels per type. Depends on: E11.3, E11.13. Done when: the tests pass in interpreted and native modes.

- **E11.22** Depends on: E12, E07, E08. Tests: test/sql/join (115: inner 23, asof 19, iejoin 13, full_outer 9, semianti 9, left_outer 8, pushdown 6, external 4, right_outer 3, mark 2, cross_product 2, positional 2, natural 1, set_operators 1, top level 13). Done when: all 115 files pass unchanged.

- **E11.23** Depends on: E35. Tests: benchmark/micro/join, benchmark/micro/pushdown, benchmark/h2oai/join. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.

- **E11.24** Loup: tools/leakcheck (E35). Repeated hash joins of every type, external joins under memory_limit, joins cancelled in the probe phase, IEJoin and ASOF runs. Depends on: E35. Done when: memory is flat over the run and no temporary file is left.

## E12 Sorting, TopN and window functions

2027-06-14 to 2027-11-26 · `wi_MHANETMPHMYG`

### E12.s1 · Sort framework (src/common/sort) (2027-06-14 to 2027-07-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E12.1 | Design: sort keys, sorted runs and comparisons in Loup | task | p1 | wi_QFSY7J2Z7RS3 |
| E12.2 | Sorted runs: sink keys and payload, sort in memory, scan | feature | p1 | wi_FS9Q0WDE2HDD |
| E12.3 | Sort: sink, combine, finalize and source | feature | p1 | wi_QYGH2QXWKTR1 |
| E12.4 | Parallel merge of sorted runs | feature | p1 | wi_31H1S6941RQV |
| E12.5 | Hashed sort: partitioned sort for windows and ASOF joins | feature | p1 | wi_6N0V0MVDVD1P |
| E12.6 | Full and natural sort strategies | feature | p2 | wi_ZYMR5PQENRFW |

- **E12.1** Upstream: src/include/duckdb/common/sorting/sort.hpp, src/include/duckdb/common/sorting/sorted_run.hpp. Loup: source/common/sort/. Upstream sorts normalized byte-comparable keys (E04 sort keys) of fixed width templates (SortKey<N>, with or without payload pointers) with ska_sort, pdqsort and vergesort (E04). Decide how the fixed-size key variants are written without C++ templates, how comparisons avoid closures that capture lists (a Loup native-leak pattern), and how payload rows are referenced from keys across spilled blocks. Depends on: E04. Done when: the note is agreed and E12.2 is written on it.

- **E12.2** Upstream: src/common/sort/sorted_run.cpp. Loup: source/common/sort/sorted_run.loup. Append key and payload chunks to tuple data collections, choose the sort algorithm by key width and presortedness, Finalize for in-memory or external use (unswizzle), templated scans that gather payload columns by key pointers, DestroyData for consumed ranges. Depends on: E12.1, E04. Tests: test/sql/order/test_order_by.test, test/sql/order/test_order_same_value.test_slow, test/sql/order/test_order_variable_size_payload.test_slow. Done when: these pass unchanged and tie order matches where tests depend on it.

- **E12.3** Upstream: src/common/sort/sort.cpp, src/common/sort/sort_strategy.cpp, src/include/duckdb/common/sorting/sort_strategy.hpp. Loup: source/common/sort/sort.loup, source/common/sort/sort_strategy.loup. The Sort object used by ORDER BY, windows, range joins and ASOF: key expressions via create_sort_key (E04), key-width selection, payload projection, thread-local runs, Finalize choosing merge or single run, sources that materialize column data or sorted runs, partition data for order preservation and progress. Depends on: E12.2, E09.s1. Tests: test/sql/order/test_order_large.test, test/sql/order/test_order_nested.test_slow, test/sql/order/order_parallel_fixed.test_slow. Done when: these pass unchanged.

- **E12.4** Upstream: src/common/sort/sorted_run_merger.cpp, src/include/duckdb/common/sorting/sorted_run_merger.hpp. Loup: source/common/sort/sorted_run_merger.loup. k-way merge split into partitions by binary search for boundaries across all runs, merge and scan per partition in parallel tasks, materialize merged runs for consumers that need a SortedRun. Depends on: E12.3. Tests: test/sql/order/order_parallel_complex.test_slow, test/sql/order/order_parallel_many_ties.test_slow, test/sql/order/order_parallel_varsize.test_slow, test/sql/order/order_parallel_ctas.test_slow. Done when: these pass unchanged.

- **E12.5** Upstream: src/common/sort/hashed_sort.cpp, src/include/duckdb/common/sorting/hashed_sort.hpp. Loup: source/common/sort/hashed_sort.loup. Radix-partition rows by the hash of PARTITION BY keys, grow partitioning (Rehash) while sinking, synchronize partitioning between the two sides of an ASOF join, sort each hash group as a task, serve column data or sorted runs per hash bin. Depends on: E12.3, E04. Tests: test/sql/window/test_window_repartition.test_slow, test/sql/window/test_split_partition_heap.test. Done when: these pass unchanged.

- **E12.6** Upstream: src/common/sort/full_sort.cpp, src/common/sort/natural_sort.cpp, src/include/duckdb/common/sorting/full_sort.hpp, src/include/duckdb/common/sorting/natural_sort.hpp. Loup: source/common/sort/full_sort.loup, source/common/sort/natural_sort.loup. Strategies for windows without PARTITION BY: a single sorted group (full) or input order kept as is (natural, for windows with neither partition nor order). Depends on: E12.3. Tests: test/sql/window/test_basic_window.test, test/sql/window/test_no_default_window_spec.test. Done when: these pass unchanged.

### E12.s2 · ORDER BY and TopN (2027-07-17 to 2027-08-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E12.7 | ORDER BY operator and its plan | feature | p1 | wi_61B0E5HM75DT |
| E12.8 | TopN with dynamic filters and row-group pruning | feature | p1 | wi_19TR8XNB1G8T |
| E12.9 | Out-of-core sorting | feature | p2 | wi_6K5MR83YEV9N |

- **E12.7** Upstream: src/execution/operator/order/physical_order.cpp, src/execution/physical_plan/plan_order.cpp. Loup: source/execution/operator/order/physical_order.loup. PhysicalOrder over the Sort object with projections, default_order and default_null_order, ORDER BY ALL, collations through sort keys, batch output for order-preserving consumers. Depends on: E12.3, E12.4. Tests: test/sql/order/test_nulls_first.test, test/sql/order/order_by_all.test, test/sql/order/test_order_by_exceptions.test, test/sql/settings/setting_null_order.test, test/sql/settings/default_null_order_extended.test, test/sql/settings/setting_order.test. Done when: these pass unchanged.

- **E12.8** Upstream: src/execution/operator/order/physical_top_n.cpp, src/execution/physical_plan/plan_top_n.cpp. Loup: source/execution/operator/order/physical_top_n.loup. TopNHeap over sort keys with OFFSET, thread-local heaps combined, the current boundary pushed as a dynamic filter into the scan, and the row-group order/pruning hints the scan uses (NULLS FIRST edge cases). Depends on: E12.3, E09.s6, E09.s6. Tests: test/sql/topn (21), test/sql/order/top_n_issue_21623.test, test/sql/order/top_n_limit_zero.test, test/sql/order/top_n_nulls.test. Done when: these pass unchanged.

- **E12.9** Sorted runs spill through the buffer manager and merge within memory_limit; temporary files are removed afterwards. Depends on: E12.4, E13. Tests: test/sql/outofcore/out_of_core_sort.test_slow, test/sql/order/persistent_list_of_varchar_order.test_slow. Done when: these pass unchanged under their memory limits.

### E12.s3 · Window operators and the window executor (2027-08-19 to 2027-09-20)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E12.10 | Window operator: sink, hash groups, tasks and source | feature | p1 | wi_V7GXE3DP16AE |
| E12.11 | Streaming window operator | feature | p1 | wi_0CJZTQ85Q9A5 |
| E12.12 | Window executor framework, collections and shared expressions | feature | p1 | wi_7Q2Z8ZJFNKHS |
| E12.13 | Frame boundaries: ROWS, RANGE, GROUPS and EXCLUDE | feature | p1 | wi_1SCARMP4MTP9 |

- **E12.10** Upstream: src/execution/operator/aggregate/physical_window.cpp, src/execution/physical_plan/plan_window.cpp. Loup: source/execution/operator/aggregate/physical_window.loup, source/execution/physical_plan/plan_window.loup. plan_window splits streaming from blocking expressions and orders window expressions so ones sharing PARTITION BY/ORDER BY share a sort; the operator sinks through a sort strategy, builds WindowHashGroups and runs SINK, FINALIZE and GETDATA tasks per group, evaluating all executors per group. Depends on: E12.5, E12.6, E09.s4. Tests: test/sql/window/test_basic_window.test, test/sql/window/test_window_clause.test, test/sql/window/test_window_fusion.test, test/sql/window/test_window_binding.test. Done when: these pass unchanged.

- **E12.11** Upstream: src/execution/operator/aggregate/physical_streaming_window.cpp. Loup: source/execution/operator/aggregate/physical_streaming_window.loup. Windows with no PARTITION BY/ORDER BY evaluated while streaming: row_number, rank, dense_rank, first_value, lead/lag with constant offsets (rows delayed across chunks), running aggregates over UNBOUNDED PRECEDING including DISTINCT. Depends on: E12.10, E19. Tests: test/sql/window/test_streaming_window.test, test/sql/window/test_streaming_lead_lag.test, test/sql/window/test_streaming_window_distinct.test, test/sql/window/test_streaming_window_list.test_slow. Done when: these pass unchanged.

- **E12.12** Upstream: src/function/window/window_executor.cpp, src/function/window/window_collection.cpp, src/function/window/window_shared_expressions.cpp, src/include/duckdb/function/window/window_collection.hpp. Loup: source/function/window/window_executor.loup, source/function/window/window_collection.loup. WindowExecutor global and local states, WindowCollection with its column cursors and the templated readers in the header, and the shared-expression table that evaluates identical argument expressions once per chunk. Depends on: E12.10. Tests: test/sql/window/test_window_cse.test, test/sql/window/test_volatile_independence.test. Done when: these pass unchanged.

- **E12.13** Upstream: src/function/window/window_boundaries_state.cpp. Loup: source/function/window/window_boundaries_state.loup. Partition and peer boundaries, frame start/end for every frame type and offset expression, RANGE with numeric and INTERVAL offsets searched in the sorted order key with NULL handling, the errors for negative or NULL offsets, EXCLUDE CURRENT ROW, GROUP and TIES, and the valid start/end clamps. Depends on: E12.12. Tests: test/sql/window/test_window_rows.test, test/sql/window/test_window_range.test_slow, test/sql/window/test_window_groups.test_slow, test/sql/window/test_window_exclude.test_slow, test/sql/window/test_negative_range.test, test/sql/window/test_boundary_expr.test, test/sql/window/test_empty_frames.test, test/sql/window/window_valid_end.test_slow, test/sql/window/test_window_interval.test, test/sql/window/test_range_optimisation.test. Done when: these pass unchanged.

### E12.s4 · Window functions (2027-09-21 to 2027-10-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E12.14 | ROW_NUMBER, NTILE, RANK, DENSE_RANK, PERCENT_RANK and CUME_DIST | feature | p1 | wi_ZSDQGEMWS7KM |
| E12.15 | Value functions: LEAD, LAG, FIRST_VALUE, LAST_VALUE, NTH_VALUE and FILL | feature | p1 | wi_APXHETAQZ8D5 |
| E12.16 | Window aggregates: executor, naive and constant aggregators | feature | p1 | wi_ZTV3BBGM0AV6 |
| E12.17 | Segment tree and custom window aggregators | feature | p1 | wi_A5D2RZDXD5AR |
| E12.18 | DISTINCT window aggregates | feature | p2 | wi_2VY45DKR6ZKA |
| E12.19 | Merge sort trees, index trees and token trees | feature | p1 | wi_F6PTWTNTJ2P7 |
| E12.20 | Loup skip list for windowed quantiles (replaces third_party/skiplist) | feature | p2 | wi_SN0ESTQ73KJT |

- **E12.14** Upstream: src/function/window/window_rownumber_function.cpp, src/function/window/window_rank_function.cpp. Loup: source/function/window/window_rownumber_function.loup, source/function/window/window_rank_function.loup. Peer-based ranks, NTILE bucket arithmetic and its argument errors, and the ORDER BY-argument forms (rank and row_number ordered differently from the frame) through token and index trees (E12.19). Depends on: E12.13, E12.19. Tests: test/sql/window/test_rank.test, test/sql/window/test_dense_rank.test, test/sql/window/test_ntile.test, test/sql/window/test_cume_dist_orderby.test, test/sql/window/test_rank_orderby.test, test/sql/window/test_rownumber_orderby.test. Done when: these pass unchanged.

- **E12.15** Upstream: src/function/window/window_value_function.cpp. Loup: source/function/window/window_value_function.loup. IGNORE NULLS through validity scans, default values and offset errors, ORDER BY arguments (lead/lag over a secondary order), and FILL interpolating missing values linearly over numeric and temporal order keys (TryExtrapolate). Depends on: E12.13, E12.19. Tests: test/sql/window/test_lead_lag.test, test/sql/window/test_leadlag_orderby.test, test/sql/window/test_nthvalue.test, test/sql/window/test_ignore_nulls.test, test/sql/window/test_fill.test_slow, test/sql/window/test_fill_orderby.test, test/sql/window/test_value_orderby.test. Done when: these pass unchanged.

- **E12.16** Upstream: src/function/window/window_aggregate_function.cpp, src/function/window/window_aggregator.cpp, src/function/window/window_aggregate_states.cpp, src/function/window/window_naive_aggregator.cpp, src/function/window/window_constant_aggregator.cpp. Loup: source/function/window/window_aggregate_function.loup, source/function/window/window_aggregator.loup. Aggregator selection (constant frames, custom window callbacks, segment tree, distinct, naive; forced by debug_window_mode), FILTER in window aggregates, the naive aggregator for order-sensitive aggregates, the constant aggregator for whole-partition frames. Depends on: E12.13, E19. Tests: test/sql/window/test_naive_aggregation.test, test/sql/window/test_window_constant_aggregate.test, test/sql/window/test_window_constant_allocator.test, test/sql/window/test_window_filter.test, test/sql/window/test_window_string_agg.test. Done when: these pass unchanged.

- **E12.17** Upstream: src/function/window/window_segment_tree.cpp, src/function/window/window_custom_aggregator.cpp. Loup: source/function/window/window_segment_tree.loup, source/function/window/window_custom_aggregator.loup. Segment trees of combined states with parallel level construction and frame evaluation by combining O(log n) nodes; the custom aggregator calling aggregates' own window callbacks (quantile, mode, MAD in E19). Depends on: E12.16. Tests: test/sql/window/test_custom_spooling.test_slow, test/sql/window/window_rolling_summation.test_slow, test/sql/window/test_window_wide_frame.test_slow. Done when: these pass unchanged.

- **E12.18** Upstream: src/function/window/window_distinct_aggregator.cpp. Loup: source/function/window/window_distinct_aggregator.loup. Distinct aggregates over frames via a merge sort tree of previous-occurrence indexes with state combining at tree levels, built in parallel. Depends on: E12.16, E12.19. Tests: test/sql/window/test_window_distinct.test, test/sql/window/test_window_distinct.test_slow. Done when: these pass unchanged.

- **E12.19** Upstream: src/include/duckdb/execution/merge_sort_tree.hpp, src/function/window/window_merge_sort_tree.cpp, src/function/window/window_index_tree.cpp, src/function/window/window_token_tree.cpp. Loup: source/execution/merge_sort_tree.loup, source/function/window/window_merge_sort_tree.loup. The generic merge sort tree with cascading pointers (template in the header: element and index types, fan-out, cascading), its parallel build, selectNth and range-count queries, and the window wrappers: index trees for ORDER BY arguments and token trees for ranks with secondary orders. Also used by windowed quantiles (E19). Depends on: E12.12. Tests: test/sql/window/test_rank_orderby.test, test/sql/window/test_quantile_window.test. Done when: these pass unchanged and unit tests (E12.22) cover selectNth and range counts.

- **E12.20** Upstream: third_party/skiplist/. Loup: source/lib/skiplist/. An indexable skip list (insert, remove, at-index, rolling median) for the quantile window state in core_functions (quantile_state.hpp, E19). Results must not depend on level randomness; use a seeded generator for reproducible structure. Depends on: E19. Tests: test/sql/window/test_quantile_window.test, test/sql/window/test_quantile_window.test_slow, test/sql/window/test_mad_window.test, test/sql/window/test_mode_window.test. Done when: these pass unchanged with the skip list.

### E12.s5 · QUALIFY, tests and performance (2027-10-24 to 2027-11-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E12.21 | QUALIFY, parallel and out-of-core windows | task | p2 | wi_F12HFJM10QV9 |
| E12.22 | Unit tests for sort, merge and window structures | task | p2 | wi_DNB7QV5HFD0J |
| E12.23 | test/sql/order and test/sql/topn pass unchanged | task | p1 | wi_CB340VT5D1V3 |
| E12.24 | test/sql/window passes unchanged | task | p1 | wi_7WTH6D1DD3E4 |
| E12.25 | Performance: sort, TopN and windows within 2x of the reference | task | p2 | wi_WJ7DJFSWVM7X |
| E12.26 | Native leak check of sort and windows | task | p2 | wi_B3QRS8NDFCQZ |

- **E12.21** QUALIFY filters above windows (binder in E07), partitions processed in parallel, partitions larger than memory paged through the buffer manager. Depends on: E12.10, E07, E13. Tests: test/sql/aggregate/qualify, test/sql/window/test_parallel_window.test_slow, test/sql/window/test_partition_flushing.test_slow, test/sql/window/window_partition_paging.test_slow, test/sql/window/test_thread_count.test, test/sql/window/test_window_finalize_race.test, test/sql/outofcore/out_of_core_window.test_slow. Done when: these pass unchanged.

- **E12.22** Loup: tests/unit/common/sort/, tests/unit/function/window/. Sorted runs and merges on random keys of every width against a reference sort, boundaries for every frame type on hand-made partitions, segment tree and merge sort tree queries against brute force, the skip list against a sorted list. Depends on: E12.4, E12.13, E12.17, E12.19, E12.20. Done when: the tests pass in interpreted and native modes.

- **E12.23** The LIMIT files in test/sql/order also need E09. Depends on: E09. Tests: test/sql/order (33), test/sql/topn (21). Done when: all 54 files pass unchanged.

- **E12.24** Depends on: E19. Tests: test/sql/window (78). Done when: all 78 files pass unchanged, including test_window_tpcds.test and test_window_walmart.test_slow.

- **E12.25** Depends on: E35. Tests: benchmark/micro/order, benchmark/micro/window, benchmark/tpcds. Done when: each micro benchmark and the window-heavy TPC-DS queries are within 2x of reference DuckDB v1.5.6 on the same host and threads.

- **E12.26** Loup: tools/leakcheck (E35). Repeated large ORDER BY, TopN and window queries, out-of-core sorts, queries cancelled during merge. Depends on: E35. Done when: memory is flat over the run and no temporary file is left.

## E13 Storage engine: byte-compatible .duckdb files, WAL, buffers

2027-05-03 to 2027-12-31 · `wi_D83G7DPMHSTJ`

### E13.s1 · Loup design and storage format foundations (2027-05-03 to 2027-05-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.1 | Design: byte buffers, pinned blocks and memory ownership in Loup | task | p1 | wi_2S19EWN0FG3E |
| E13.2 | Design: storage class hierarchies, segment trees and concurrency in Loup | task | p1 | wi_W9DTEMSGXKVP |
| E13.3 | Storage constants and version tables (generated from version_map.json) | feature | p1 | wi_V265X33QDGE0 |
| E13.4 | Main header, database headers and file creation/loading | feature | p1 | wi_NSR1CZBNVK2N |
| E13.5 | Block I/O, block checksums, free list and file truncation | feature | p1 | wi_Y8VS39CRZW6B |

- **E13.1** Upstream: src/include/duckdb/storage/buffer/buffer_handle.hpp, src/include/duckdb/storage/buffer/block_handle.hpp, src/include/duckdb/storage/buffer_manager.hpp. Loup: source/storage/buffer/. Decide how a pinned block (BufferHandle over a FileBuffer) is exposed to Loup code: a bounds-checked byte view whose lifetime is tied to the pin, little-endian unaligned Load/Store helpers, and no raw pointers that outlive an unpin. Decide how BlockHandle weak references from the eviction queue map onto Loup reference counting, and how memory comes from the platform allocator (no libc). Write it up in specs/ with a prototype of BufferHandle and MemoryStream over a pinned block. Depends on: E01, E02, E03. Done when: the design is reviewed and the prototype passes its unit tests in tests/unit/storage natively on the libOS lane.

- **E13.2** Upstream: src/include/duckdb/storage/table/column_data.hpp, src/include/duckdb/storage/table/row_group.hpp, src/include/duckdb/storage/table/row_group_collection.hpp. Loup: source/storage/table/. Map the virtual ColumnData hierarchy (standard, validity, list, array, struct, variant, geo, row id) and the CheckpointWriter/TableDataWriter/RowGroupWriter hierarchies onto Loup (closed sum types or interfaces), shared_ptr ownership of RowGroup and ColumnData inside collections that are swapped on ALTER, lazily loaded segment trees guarded by segment locks, and the threading model of checkpoint tasks and parallel scans on the E09 scheduler. Depends on: E01, E09. Done when: the design is reviewed and a lazily loading segment tree prototype passes concurrent unit tests in tests/unit/storage.

- **E13.3** Upstream: src/storage/storage_info.cpp, src/storage/version_map.json. Loup: source/storage/storage_info.loup. The storage and serialization version tables are generated from version_map.json (the E00 generator, as scripts/generate_storage_info.py does upstream): storage versions 64-68 readable, 64 written by default, serialization versions 1-7 with default 1. GetStorageVersionName, GetSerializationVersion, GetSerializationCandidates, GetDuckDBVersions, block allocation size checks (power of two, 16 KiB to 256 KiB) and block header size checks, with the reference error texts. Depends on: E00, E02. Tests: test/sql/storage/storage_versions.test, test/sql/storage/storage_version_65.test, test/sql/attach/attach_storage_version.test. Done when: the generated tables equal the upstream ones entry for entry and the tests pass unchanged.

- **E13.4** Upstream: src/storage/single_file_block_manager.cpp, src/storage/magic_bytes.cpp, src/include/duckdb/storage/magic_bytes.hpp. Loup: source/storage/single_file_block_manager.loup. The 4096-byte main header (checksum, DUCK magic at offset 8, version number, 4 flags, 32-byte library version and source id strings, encryption metadata, 16-byte db identifier, canary, IV, tag, zero-filled when unencrypted) and the two alternating database headers at 4096 and 8192 (iteration, meta block, free list, block count, block alloc size, vector size, serialization compatibility, which is absent and taken as 1 for version 64). The db identifier is random from version 67 on. Unsupported-version and not-a-DuckDB-file errors must match. Depends on: E01, E02. Tests: test/sql/storage/test_store_integers.test, test/sql/storage/test_empty_shutdown.test, test/sql/storage/unicode_filename.test, test/sql/storage/checkpoint_abort_before_header.test_slow, test/sql/attach/attach_custom_block_size.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.5** Upstream: src/storage/single_file_block_manager.cpp, src/storage/block.cpp. Loup: source/storage/single_file_block_manager.loup. Blocks start at 3*4096, each with an 8-byte checksum header (src/common/checksum.cpp, bit-exact) over block_alloc_size minus the header. Free-list and multi-use block bookkeeping (MarkBlockAsModified, reference counts, free blocks reused in ascending order), the free list written to metadata blocks, TrimFreeBlocks and Truncate of trailing free blocks, ReadBlocks batching and Prefetch, VerifyBlocks under block_verification. The corrupt-checksum error text must match. Depends on: E13.4, E02. Tests: test/sql/storage/checkpoint_abort_after_free_list.test_slow, test/sql/storage/checkpoint_abort_before_truncate.test_slow, test/sql/storage/reclaim_space, test/sql/storage/test_checksum.cpp, test/configs/block_verification.json. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

### E13.s2 · Buffer management and memory (2027-05-30 to 2027-06-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.6 | Blocks, block handles and the BlockManager interface | feature | p1 | wi_XJ9JS03TZDE1 |
| E13.7 | Buffer pool and eviction queues | feature | p1 | wi_SK389QHQR01A |
| E13.8 | StandardBufferManager | feature | p1 | wi_8SG97HP9QPZG |
| E13.9 | Block allocator and arena allocator | feature | p1 | wi_7CF510DGFDP5 |
| E13.10 | Temporary file manager and spilling to disk | feature | p1 | wi_QB7M84Y4F4ZF |
| E13.11 | Temporary memory manager | feature | p1 | wi_5PBDFWDEPT7H |
| E13.12 | Temporary files uncompressed until the codec package's zstd lands | feature | p2 | wi_63FDSD57RSX3 |

- **E13.6** Upstream: src/storage/buffer/block_handle.cpp, src/storage/buffer/buffer_handle.cpp, src/storage/buffer/block_manager.cpp, src/storage/buffer/buffer_pool_reservation.cpp, src/include/duckdb/storage/block.hpp, src/include/duckdb/storage/block_manager.hpp, src/include/duckdb/storage/in_memory_block_manager.hpp, src/include/duckdb/storage/database_size.hpp. Loup: source/storage/buffer/. BlockHandle states (loaded, unloaded), pin counts, MANAGED/BLOCK/TINY buffer types, RegisterBlock and ConvertToPersistent, memory reservations per handle, and the in-memory block manager that never writes. Depends on: E13.1, E02. Done when: unit tests in tests/unit/storage pass and blocks round-trip through pin, unpin, evict and reload.

- **E13.7** Upstream: src/storage/buffer/buffer_pool.cpp. Loup: source/storage/buffer/buffer_pool.loup. One eviction queue per FileBufferType with sequence numbers, dead-node purging (the purge queue thresholds), memory_limit enforcement with EvictBlocks, per-tag memory accounting for duckdb_memory(), and the exact Out of Memory Error texts. Depends on: E13.6, E01. Tests: test/sql/storage/test_eviction_queue_and_memory_blocks.test_slow, test/sql/storage/test_purge_queue.test_slow, test/sql/pragma/test_memory_limit.test, test/api/test_buffer_pool_eviction.cpp. Done when: the tests pass unchanged and memory use stays under memory_limit on the out-of-core suite.

- **E13.8** Upstream: src/storage/standard_buffer_manager.cpp, src/storage/buffer_manager.cpp. Loup: source/storage/standard_buffer_manager.loup. Allocate, Pin, Unpin, ReAllocate, temporary (spillable) buffers written to and read from the temporary file manager, small-buffer handling, max_memory and temp_directory settings, encrypted temporary buffers, and the GetMemoryUsageInfo view. Depends on: E13.7, E13.10. Tests: test/sql/storage/buffer_manager, test/sql/storage/buffer_manager.test_slow, test/sql/storage/buffer_manager_temp_dir.test, test/sql/storage/test_buffer_manager.cpp. Done when: the tests pass unchanged.

- **E13.9** Upstream: src/storage/block_allocator.cpp, src/storage/arena_allocator.cpp, src/include/duckdb/common/arena_containers/. Loup: source/storage/block_allocator.loup. The block allocator that hands out block-sized buffers from a reserved virtual range with thread-local caches and periodic flush to the OS (block_allocator_memory setting), and the arena allocator with chunk growth and arena containers. Uses the platform layer for virtual memory reservation. Depends on: E01. Tests: test/configs/block_allocator_100mib.json, test/api/test_block_allocator_tls.cpp. Done when: the suite passes under block_allocator_100mib.json and the allocator unit tests pass.

- **E13.10** Upstream: src/storage/temporary_file_manager.cpp, src/include/duckdb/storage/buffer/temporary_file_information.hpp. Loup: source/storage/temporary_file_manager.loup. Temporary files of size-classed slots (32 KiB to 224 KiB and full blocks), adaptive zstd compression of spilled buffers with the level search (Depends on ask A3), encryption of temporary files, max_temp_directory_size and its error text, cleanup on shutdown, and duckdb_temporary_files(). Temporary files are private to one process, so they need not be byte-identical. Depends on: E13.8, E01, E29. Tests: test/sql/storage/temp_directory, test/sql/outofcore, test/sql/storage/buffer_manager/larger_than_memory_aggregate.test_slow. Done when: the tests pass unchanged.

- **E13.11** Upstream: src/storage/temporary_memory_manager.cpp. Loup: source/storage/temporary_memory_manager.loup. Memory reservations that hash join, aggregate, sort and window states request and give back, with the fair-share optimisation over the active states and the minimum reservation rules. Depends on: E13.8. Tests: test/common/test_temporary_memory_manager.cpp, test/sql/outofcore/out_of_core_hash_join.test_slow, test/sql/outofcore/out_of_core_aggregation.test_slow. Done when: the unit test port passes and the out-of-core tests pass unchanged.

- **E13.12** Upstream: src/storage/temporary_file_manager.cpp. Loup: source/storage/temporary_file_manager.loup. Until the codec package's zstd (ask A8, accepted in E36.24) is reachable, write temporary buffers uncompressed. The format is process-private, so this is allowed. E29.16 then switches to zstd. Depends on: E13.10. Tests: test/sql/storage/temp_directory. Done when: the temp_directory and outofcore tests pass without the codec.

### E13.s3 · Metadata and partial blocks (2027-06-26 to 2027-07-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.13 | Metadata manager, reader and writer | feature | p1 | wi_QFM9DEAB03QE |
| E13.14 | Partial block manager | feature | p1 | wi_NPSEWGHXZ1FB |
| E13.15 | Per-column metadata blocks and metadata reuse | feature | p1 | wi_SCHVYDD33ZW4 |

- **E13.13** Upstream: src/storage/metadata/metadata_manager.cpp, src/storage/metadata/metadata_reader.cpp, src/storage/metadata/metadata_writer.cpp. Loup: source/storage/metadata/. Metadata blocks of 64 sub-blocks, MetaBlockPointer (56-bit block id, 8-bit index, offset), sub-block chains with next pointers, free sub-block tracking written in the free list, zero-filled leftover bytes, block relocation (ConvertToTransient) and pragma_metadata_info. Depends on: E13.5, E02. Tests: test/sql/storage/metadata, test/sql/pragma/test_metadata_info.test, test/sql/storage/relocate_metadata.test_slow. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.14** Upstream: src/storage/partial_block_manager.cpp, src/include/duckdb/storage/partial_block_manager.hpp. Loup: source/storage/partial_block_manager.loup. Packing several small segments into one block (the max_partial_block and fill-ratio rules), uninitialized regions and free space zeroed before the write exactly as upstream, merging partial blocks, and flushing on checkpoint end. Depends on: E13.13. Tests: test/sql/storage/partial_blocks, test/sql/storage/compact_block_size. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.15** Upstream: src/storage/table/per_column_metadata_blocks.cpp. Loup: source/storage/table/per_column_metadata_blocks.loup. The serialization-version-6 layout that writes each column of a row group to its own metadata chain so unchanged columns and tables keep their metadata across checkpoints. Older serialization versions keep the single-chain layout. Depends on: E13.13, E13.25. Tests: test/sql/storage/metadata/full_table_metadata_reuse_v7.test, test/sql/storage/metadata/partial_column_metadata_reuse_v7.test, test/sql/storage/metadata/partial_column_metadata_reuse_drop_column.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

### E13.s4 · Column data and segments (2027-07-23 to 2027-08-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.16 | Segment trees and column segments | feature | p1 | wi_GGGDMPSA8MJ1 |
| E13.17 | ColumnData base: append, scan, fetch and persistence | feature | p1 | wi_K2GSF0YF81ZA |
| E13.18 | Standard, validity and row-id column data | feature | p1 | wi_94QD44HNF4V6 |
| E13.19 | List, array and struct column data | feature | p1 | wi_E4RZG688P5VX |
| E13.20 | VARIANT column data | feature | p2 | wi_0R1QQR7A4N53 |
| E13.21 | VARIANT shredding and unshredding on checkpoint | feature | p2 | wi_J335528S6K5J |
| E13.22 | GEOMETRY column data | feature | p2 | wi_R9YBBCH2WZER |
| E13.23 | Update segments | feature | p1 | wi_7WKSQSQZ36SQ |
| E13.24 | Overflow strings written to disk | feature | p1 | wi_HQYJGQ689YX2 |

- **E13.16** Upstream: src/storage/table/column_segment.cpp, src/storage/data_pointer.cpp, src/include/duckdb/storage/table/segment_tree.hpp, src/include/duckdb/storage/table/segment_base.hpp, src/include/duckdb/storage/table/segment_lock.hpp, src/include/duckdb/storage/table/column_segment_tree.hpp, src/include/duckdb/storage/table/row_group_segment_tree.hpp. Loup: source/storage/table/column_segment.loup. The lazily loaded segment tree with binary search by row, transient and persistent column segments, ConvertToPersistent, segment state (overflow block ids) and DataPointer serialization. Depends on: E13.2, E13.6. Tests: test/sql/storage/storage_exceeds_single_block.test, test/sql/storage/test_unaligned_scan.test, test/sql/storage/issue3789_node_segment_tree.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.17** Upstream: src/storage/table/column_data.cpp. Loup: source/storage/table/column_data.loup. Per-column append states, vector-by-vector scans with skip and partial scans, FetchRow, filter pushdown into segments, statistics merging, update dispatch to update segments, PersistentColumnData serialization (data pointers, statistics, child columns) and the "Cannot create index with outstanding updates" check. Depends on: E13.16, E14. Tests: test/sql/storage/test_storage_scan.test, test/sql/storage/storage_types.test, test/sql/storage/test_store_nulls_strings.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.18** Upstream: src/storage/table/standard_column_data.cpp, src/storage/table/validity_column_data.cpp, src/storage/table/row_id_column_data.cpp. Loup: source/storage/table/standard_column_data.loup. A standard column is its data plus a validity child, row-id columns are virtual and never stored. Depends on: E13.17. Tests: test/sql/storage/types/test_hugeint_storage.test, test/sql/storage/types/test_interval_storage.test, test/sql/storage/types/test_bit_storage.test, test/sql/storage/null_byte_storage.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.19** Upstream: src/storage/table/list_column_data.cpp, src/storage/table/array_column_data.cpp, src/storage/table/struct_column_data.cpp. Loup: source/storage/table/list_column_data.loup. Lists store u64 offsets plus a child column, arrays a fixed-size child, structs one column per field plus validity, with struct field pushdown (only the scanned children are read). Depends on: E13.18. Tests: test/sql/storage/types/list, test/sql/storage/types/struct, test/sql/storage/types/map, test/sql/storage/nested, test/sql/storage/issue7582_list_storage.test, test/sql/storage/filter_pushdown_struct.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.20** Upstream: src/storage/table/variant_column_data.cpp, src/include/duckdb/storage/table/variant_column_data.hpp. Loup: source/storage/table/variant_column_data.loup. VARIANT stored as its unshredded struct representation plus optional shredded sub-columns, scans that reassemble values, and lookups of shredded fields for variant_extract pushdown. Depends on: E13.19, E03. Tests: test/sql/storage/types/variant, test/configs/variant_vector.json. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.21** Upstream: src/storage/table/variant/variant_shredding.cpp, src/storage/table/variant/variant_unshredding.cpp. Loup: source/storage/table/variant/. Choosing the shredded layout from the collected shredding statistics, writing typed sub-columns, and unshredding back for scans and ALTER. The chosen layout must be the reference's for byte compatibility. Depends on: E13.20, E14. Tests: test/sql/storage/types/variant/append_shredded.test, test/sql/storage/types/variant/variant_case_sensitive_fields_shredded.test, test/sql/storage/types/variant/variant_extract_stats.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.22** Upstream: src/storage/table/geo_column_data.cpp. Loup: source/storage/table/geo_column_data.loup. GEOMETRY stored as WKB with shredding into specialised point/line/polygon layouts on checkpoint, and below serialization version 7 rewritten as the legacy spatial GEOMETRY blob type. Depends on: E13.19, E03. Tests: test/sql/types/geo/geometry_persist.test, test/sql/types/geo/geometry_persist_wal.test, test/sql/types/geo/geometry_shred.test, test/sql/types/geo/geometry_storage_version.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.23** Upstream: src/storage/table/update_segment.cpp. Loup: source/storage/table/update_segment.loup. Per-vector UpdateInfo version chains with per-type fetch, merge and rollback functions, committed and uncommitted reads, update statistics, the "Conflict on update!" check, and cleanup when the lowest active transaction passes. Depends on: E13.17, E15. Tests: test/sql/storage/update, test/sql/storage/mix. Done when: the tests pass unchanged, including under test/configs/force_storage.json.

- **E13.24** Upstream: src/storage/checkpoint/write_overflow_strings_to_disk.cpp, src/include/duckdb/storage/checkpoint/string_checkpoint_state.hpp. Loup: source/storage/checkpoint/write_overflow_strings_to_disk.loup. Strings longer than the in-segment limit are written to overflow blocks as chained blocks with a length prefix, and the overflow block ids are kept in the segment state. Depends on: E13.16, E14. Tests: test/sql/storage/overflow_strings, test/sql/storage/test_big_strings.test_slow, test/sql/storage/storage_exceeds_block_large_string.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

### E13.s5 · Row groups and tables (2027-08-19 to 2027-09-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.25 | RowGroup: scans, zonemaps, fetch, append, update and alter (row_group.cpp, scan side) | feature | p1 | wi_KQWAV4E5R9NY |
| E13.26 | RowGroup: checkpoint and serialization (row_group.cpp, write side) | feature | p1 | wi_5SBY761G4ZW2 |
| E13.27 | RowGroupCollection: append, scan, fetch, delete and update | feature | p1 | wi_0MCCRPS4V1QD |
| E13.28 | RowGroupCollection: checkpoint tasks, vacuum and ALTER | feature | p1 | wi_24VJJ6B9RPGZ |
| E13.29 | Scan, append, delete and update states, storage index and table statistics | feature | p1 | wi_3S3N8QDQRVCM |
| E13.30 | Row group reordering for ordered scans | feature | p2 | wi_ATQQGXYAEAEN |
| E13.31 | DataTable: scans, appends and merging local storage (data_table.cpp, read/append side) | feature | p1 | wi_2WGEKV6X47Z7 |
| E13.32 | DataTable: deletes, updates, index hooks and checkpoint (data_table.cpp, write side) | feature | p1 | wi_Q8AQ48ZTEJNC |
| E13.33 | Optimistic writes of large uncommitted appends | feature | p1 | wi_FE1WRBFZB48H |

- **E13.25** Upstream: src/storage/table/row_group.cpp. Loup: source/storage/table/row_group.loup. Lazy column loading, InitializeScan with row-id filters, CheckZonemap and CheckZonemapSegments to skip vectors and segments, Scan/ScanCommitted, Fetch/FetchRow, append and revert, Update/UpdateColumn, AddColumn, RemoveColumn and AlterType producing a new row group. Depends on: E13.17, E15. Tests: test/sql/storage/test_storage_scan.test, test/sql/storage/lazy_load/lazy_load_limit.test, test/sql/storage/alter. Done when: the tests pass unchanged.

- **E13.26** Upstream: src/storage/table/row_group.cpp. Loup: source/storage/table/row_group.loup. WriteToDisk per column through the column checkpointer, CheckpointDeletes, RowGroupPointer serialization (column pointers, delete pointers, per-column writes from serialization version 6), Deserialize, metadata reuse for unchanged columns, GetColumnSegmentInfo for pragma_storage_info. Depends on: E13.25, E13.13, E13.35. Tests: test/sql/storage/delete, test/sql/storage/partial_delete_checkpoint_mask.test, test/sql/storage/full_vector_delete_checkpoint.test, test/sql/pragma/test_storage_info.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.27** Upstream: src/storage/table/row_group_collection.cpp. Loup: source/storage/table/row_group_collection.loup. Appends that open a new row group at row_group_size, parallel scan morsels, Chunks iteration, Fetch, Delete grouped by row group, Update and UpdateColumn, RemoveFromIndexes, CommitAppend/RevertAppend, MergeStorage of optimistic collections. Depends on: E13.25. Tests: test/sql/storage/parallel, test/sql/storage/checkpointed_self_append.test, test/sql/storage/many_self_append.test, test/sql/storage/test_large_inserts_single_transaction.test_slow. Done when: the tests pass unchanged.

- **E13.28** Upstream: src/storage/table/row_group_collection.cpp. Loup: source/storage/table/row_group_collection.loup. Checkpoint split into per-row-group tasks on the scheduler, vacuum that merges row groups with many deletes (the merge thresholds decide the output layout, so they must match), AddColumn/RemoveColumn/AlterType producing a new collection, VerifyNewConstraint, partition statistics. Depends on: E13.27, E13.26, E09. Tests: test/sql/storage/vacuum, test/sql/vacuum, test/sql/attach/attach_checkpoint_vacuum.test, test/sql/storage/checkpoint/keep_small_row_groups.test_slow. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.29** Upstream: src/storage/table/scan_state.cpp, src/storage/storage_index.cpp, src/storage/table/table_statistics.cpp, src/storage/table/persistent_table_data.cpp, src/include/duckdb/storage/table/append_state.hpp, src/include/duckdb/storage/table/delete_state.hpp, src/include/duckdb/storage/table/update_state.hpp, src/include/duckdb/storage/table_io_manager.hpp, src/include/duckdb/storage/table_storage_info.hpp. Loup: source/storage/table/scan_state.loup. Collection, row group and column scan states, StorageIndex paths into nested columns, TableStatistics with the persisted reservoir table sample (random, so pinned in E13.55). Depends on: E13.17, E14. Tests: test/sql/storage/distinct_statistics_storage.test, test/sql/storage/test_show_tables_persistent.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.30** Upstream: src/storage/table/row_group_reorderer.cpp. Loup: source/storage/table/row_group_reorderer.loup. Order row groups by min or max statistics (numeric or string, with NULLS FIRST/LAST and offsets) so that TopN and ORDER BY ... LIMIT scans stop early, for the optimizer's row group pruner. Depends on: E13.29, E08. Tests: test/sql/topn/test_top_n_nulls_row_group_pruner.test, test/sql/topn/test_top_n_distinct_row_group_pruner.test. Done when: the tests pass unchanged.

- **E13.31** Upstream: src/storage/data_table.cpp, src/include/duckdb/storage/table/data_table_info.hpp. Loup: source/storage/data_table.loup. DataTableInfo, constructors for new/added/removed/altered columns, InitializeScan and parallel scans, Fetch, LocalAppend and FinalizeLocalAppend, the append lock, LocalMerge of optimistic collections, CommitAppend/RevertAppend, WriteToLog, ScanTableSegment, and the "Transaction conflict: attempting to insert into table" errors. Depends on: E13.27, E15. Tests: test/sql/storage/append_strings_to_persistent.test, test/sql/storage/test_truncate_persistent.test, test/sql/storage/test_store_tpch_complex.test_slow. Done when: the tests pass unchanged.

- **E13.32** Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup. Delete and Update with their state, AppendToIndexes/RemoveFromIndexes/RevertIndexAppend, VacuumIndexes and RebuildIndexes hooks, Checkpoint, CommitDropColumn and CommitDropTable, GetStorageInfo. Constraint semantics are E16 and index structures E17; this item ports the storage side they call. Depends on: E13.31, E16, E17. Tests: test/sql/storage/commit_index_deletes.test, test/sql/storage/test_index_checkpoint.test, test/sql/storage/test_ignore_duplicate_deletes_unique_index.test. Done when: the tests pass unchanged.

- **E13.33** Upstream: src/storage/optimistic_data_writer.cpp, src/include/duckdb/storage/optimistic_data_writer.hpp. Loup: source/storage/optimistic_data_writer.loup. Large transaction-local appends written to blocks before commit, per-row-group flushing, and freeing the blocks on rollback. Depends on: E13.27, E15. Tests: test/sql/storage/optimistic_write. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

### E13.s6 · Checkpointing (2027-09-15 to 2027-10-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.34 | Checkpoint manager and catalog checkpoint | feature | p1 | wi_FFRZFXJSXTKF |
| E13.35 | Table data writer, table data reader and row group writer | feature | p1 | wi_1049B68QHSW3 |
| E13.36 | Column data checkpointer and column checkpoint state | feature | p1 | wi_317MR5025Z78 |
| E13.37 | In-memory checkpoints and compressed in-memory databases | feature | p2 | wi_1CR1ZCHRQYNE |

- **E13.34** Upstream: src/storage/checkpoint_manager.cpp, src/include/duckdb/storage/checkpoint/checkpoint_options.hpp, src/function/table/checkpoint.cpp. Loup: source/storage/checkpoint_manager.loup. CHECKPOINT and FORCE CHECKPOINT, the catalog written in dependency order (schemas, types, sequences, tables with their data, views, macros, indexes) to the metadata chain, LoadCheckpoint reading it back, the checkpoint/abort debug hooks (checkpoint_abort), and the "Could not checkpoint" errors. Depends on: E13.13, E06. Tests: test/sql/storage/checkpoint, test/sql/storage/many_checkpoints.test, test/sql/storage/checkpoint_abort.test_slow, test/sql/storage/catalog. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.35** Upstream: src/storage/checkpoint/table_data_writer.cpp, src/storage/checkpoint/table_data_reader.cpp, src/storage/checkpoint/row_group_writer.cpp, src/include/duckdb/storage/index_storage_info.hpp. Loup: source/storage/checkpoint/. Table statistics serialized as one unit, row group pointers, index storage infos after the data, and the reader that defers row group loading. Depends on: E13.34, E17. Tests: test/sql/storage/test_unique_index_checkpoint.test, test/sql/storage/shutdown_unique_index.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.36** Upstream: src/storage/table/column_data_checkpointer.cpp, src/storage/table/column_checkpoint_state.cpp. Loup: source/storage/table/column_data_checkpointer.loup. Analysis over every candidate compression method, choosing the smallest estimate with the reference tie-breaking and forced or disabled methods, compressing into segments that go into partial blocks, zeroing unused bytes, and skipping unchanged columns. Depends on: E13.14, E14. Tests: test/sql/storage/partial_delete_pending_compress.test, test/sql/storage/piecemeal_delete_checkpoint_compress.test, test/sql/storage/checkpoint_with_pending_updates.test_slow, test/sql/storage/compact_block_size/ensure_bitpacking.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.37** Upstream: src/storage/table/in_memory_checkpoint.cpp. Loup: source/storage/table/in_memory_checkpoint.loup. The in-memory checkpointer that compresses row groups into in-memory blocks when compression is enabled for in-memory databases. Depends on: E13.36. Tests: test/sql/storage/memory, test/configs/compressed_in_memory.json, test/sql/storage/attach/attach_autocheckpoint_in_memory.test. Done when: the tests pass unchanged and the suite passes under compressed_in_memory.json.

### E13.s7 · Write-ahead log, recovery and the storage manager (2027-10-12 to 2027-11-07)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.38 | WAL writer | feature | p1 | wi_MEGSH48E0RBF |
| E13.39 | WAL replay and recovery | feature | p1 | wi_H3D3JA09H3G4 |
| E13.40 | Storage manager: open, load, WAL lifecycle and automatic checkpoints | feature | p1 | wi_XVQR4EMJDZMG |

- **E13.38** Upstream: src/storage/write_ahead_log.cpp, src/transaction/wal_write_state.cpp, src/include/duckdb/storage/write_ahead_log.hpp. Loup: source/storage/write_ahead_log.loup. The version entry (WAL version 2, 3 when encrypted, with the checkpoint iteration), every WALType entry (catalog, USE_TABLE, INSERT_TUPLE, ROW_GROUP_DATA for optimistic writes, DELETE_TUPLE, UPDATE_TUPLE, ALTER_INFO, SEQUENCE_VALUE, CHECKPOINT, WAL_FLUSH), each framed as u64 size, u64 checksum, payload, and the commit-time WAL write of a transaction's undo buffer. Depends on: E13.31, E15, E02. Tests: test/sql/storage/wal, test/configs/wal_verification.json, test/persistence/test_file_matches_wal.cpp. Done when: .wal files are byte-identical to the reference's for the same workload, each side replays the other's WAL, and the tests pass unchanged.

- **E13.39** Upstream: src/storage/wal_replay.cpp. Loup: source/storage/wal_replay.loup. Two-pass replay (scan for the last complete flush, then apply), checksum mismatch and torn tail handling, version errors, replay of every entry type including index data, and recovery of a checkpoint interrupted mid-way through .wal.checkpoint merged into .wal.recovery and moved over the main WAL. Depends on: E13.38, E13.34. Tests: test/sql/storage/wal, test/sql/storage/concurrent_wal, test/sql/storage/test_read_only_wal_replay.test, test/sql/storage/commit_abort.test, test/sql/storage/shutdown_running_transaction.test. Done when: the tests pass unchanged and WALs written by the reference replay to the same database state.

- **E13.40** Upstream: src/storage/storage_manager.cpp, src/include/duckdb/storage/storage_options.hpp, src/include/duckdb/storage/object_cache.hpp. Loup: source/storage/storage_manager.loup. Opening or creating the file, loading the checkpoint then replaying the WAL, WAL paths and size, commit state with row group data, IsCheckpointClean, automatic checkpoint at checkpoint_threshold, the row_group_size limits (above 122880 needs serialization version 4), GetDatabaseSize, and the per-database ObjectCache. Depends on: E13.39, E24. Tests: test/sql/storage/attach, test/sql/storage/test_empty_table.test, test/sql/attach/attach_database_size.test, test/sql/storage/test_database_size.cpp. Done when: the tests pass unchanged.

### E13.s8 · Storage versions, ATTACH and encryption (2027-11-08 to 2027-12-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.41 | Reading storage versions 64 to 68 | feature | p1 | wi_W1FTATFQQAWT |
| E13.42 | Writing chosen storage versions | feature | p1 | wi_T7S6GARTG51Y |
| E13.43 | ATTACH and DETACH of database files | feature | p1 | wi_EY1N7EQG7ZA9 |
| E13.44 | read_duckdb table function | feature | p2 | wi_WB6H76FD5R6E |
| E13.45 | Encryption at rest: encrypted database files and blocks | feature | p2 | wi_HBAD0BFJE7BA |
| E13.46 | Encryption at rest: encrypted WAL and temporary files | feature | p2 | wi_JP9N6MNQXP12 |
| E13.47 | If ask A9 is declined: AES-GCM from source/lib/crypto (E33) | feature | p3 | wi_XX5BJRRPV41R |
| E13.48 | External file cache and caching file system | feature | p3 | wi_6KWJHKSF7BA2 |
| E13.49 | Lazy loading, concurrent loading and corruption errors | feature | p2 | wi_720PW7WQGWP6 |

- **E13.41** Upstream: src/storage/storage_info.cpp. Loup: source/storage/. Every version-gated read path: files from v0.9.0 to v1.5.6 with serialization versions 1-7 (HLL v1 and v2 statistics, DICTIONARY/FSST segments, single-chain and per-column metadata, legacy geometry), and the reference error for versions outside 64-68. Depends on: E13.40, E14. Tests: test/sql/storage_version, test/sql/storage/bc, test/storage/bc, test/configs/storage_compatibility.json. Done when: the database files in test/sql/storage_version and test/storage/bc open with identical query results, and files written by the reference at each serialization version open in loup-duckdb.

- **E13.42** Upstream: src/storage/storage_info.cpp. Loup: source/storage/. storage_compatibility_version and ATTACH ... (STORAGE_VERSION ...) select the serialization version, which picks the header version number (64 to 68) and every version-gated writer: HLL_V1 below 3, zstd and roaring from 4 (roaring for BOOL from 7), DICT_FSST from 5 replacing DICTIONARY and FSST, per-column metadata from 6, GEOMETRY and VARIANT layouts from 7, the db identifier from 67. Depends on: E13.41. Tests: test/sql/attach/attach_storage_version.test, test/sql/attach/attach_new_compression.test, test/configs/latest_storage.json, test/configs/latest_storage_block_size_16kB.json. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass unchanged.

- **E13.43** Upstream: src/storage/open_file_storage_extension.cpp, src/include/duckdb/storage/storage_extension.hpp. Loup: source/main/attached_database.loup. Attach options (READ_ONLY, BLOCK_SIZE, ROW_GROUP_SIZE, STORAGE_VERSION, TYPE), database type detection from the file header, the one-process-per-file path registry with its "already attached" errors, OR REPLACE and IF NOT EXISTS, DETACH with a final checkpoint, and attach invalidation. Database manager and catalog search path are E24 and E06. Depends on: E13.40, E24, E06. Tests: test/sql/attach, test/sql/storage/concurrent_attach.test_slow, test/sql/storage/concurrent_attach_or_replace.test_slow. Done when: the tests pass unchanged.

- **E13.44** Upstream: src/function/table/read_duckdb.cpp. Loup: source/function/table/read_duckdb.loup. Scanning tables of one or many .duckdb files through the multi-file reader (globs, union_by_name, virtual columns, filter and TopN pushdown) without attaching them as catalogs. Depends on: E13.43, E21. Tests: test/sql/storage/read_duckdb. Done when: the tests pass unchanged.

- **E13.45** Upstream: src/include/duckdb/storage/single_file_block_manager.hpp, src/include/duckdb/storage/storage_manager.hpp. Loup: source/storage/single_file_block_manager.loup. The encryption paths of the block manager and storage manager: ATTACH ... (ENCRYPTION_KEY, ENCRYPTION_CIPHER), key derivation with SHA-256 salted by the db identifier, the encrypted canary in the main header (V0_0 with a zero nonce, V0_1 with IV and tag), 40-byte encrypted block headers (nonce and tag) around AES-GCM blocks (CTR when asked), the plaintext main header, and the downgrade-prevention and wrong-key errors. Depends on ask A4 (AES-GCM). Nonces are random, so byte comparison is after decryption. Depends on: E13.5, E02, E33. Tests: test/sql/storage/encryption, test/sql/attach/attach_encrypted_db_key_test.test, test/sql/attach/attach_encryption_block_header.test, test/sql/attach/attach_encryption_downgrade_prevention.test, test/sql/attach/attach_encryption_fallback_readonly.test, test/configs/encryption.json. Done when: encrypted files written by either side open in the other with the same key, decrypted blocks are byte-identical for storage versions 65-68, and the tests pass unchanged.

- **E13.46** Upstream: src/include/duckdb/storage/write_ahead_log.hpp, src/include/duckdb/storage/temporary_file_manager.hpp. Loup: source/storage/write_ahead_log.loup. Encrypted WAL entries (WAL version 3: per-entry nonce, ciphertext of length plus payload, tag, checksum over the plaintext) written and replayed, and encrypted temporary buffers when the database is encrypted (temp_file_encryption). Depends on ask A4 (AES-GCM). Depends on: E13.45, E13.38, E13.39, E13.10. Tests: test/sql/storage/encryption, test/configs/encryption.json. Done when: encrypted WALs written by either side replay in the other, and the suite passes under encryption.json.

- **E13.47** Loup: source/lib/crypto/. Wire E13.45 and E13.46 to the Loup AES-GCM written in E33 instead of the runtime (constant-time, streaming and one-shot, 12-byte nonces, 16-byte tags), with the CSPRNG from the platform layer for nonces and salts. Depends on: E33, E01. Tests: test/sql/storage/encryption. Done when: E13.45 and E13.46 pass on the fallback cipher, including files written by the reference.

- **E13.48** Upstream: src/storage/external_file_cache.cpp, src/storage/external_file_cache_util.cpp, src/storage/caching_file_system.cpp, src/storage/caching_file_system_wrapper.cpp, src/include/duckdb/storage/caching_mode.hpp. Loup: source/storage/external_file_cache.loup. Buffer-managed caching of ranges read from external files (Parquet, CSV) with validation by modification time or etag, enable_external_file_cache, and duckdb_external_file_cache(). Depends on: E13.8, E01. Tests: test/sql/storage/external_file_cache, test/common/test_external_file_cache.cpp, test/common/test_caching_file_system_wrapper.cpp, test/api/test_object_cache.cpp. Done when: the tests pass unchanged and the C++ tests pass as Loup unit tests.

- **E13.49** Upstream: src/include/duckdb/storage/table/row_group_segment_tree.hpp. Loup: source/storage/table/. Row groups, columns and zonemaps load on first use from many threads at once, and corrupt files fail with the reference's errors (catalog entry corruption, overflow encoding, the corrupted ALP/ALPRD/Patas files in test/sql/storage/compression). Depends on: E13.28, E13.34. Tests: test/sql/storage/lazy_load, test/sql/storage/corrupt. Done when: the tests pass unchanged.

### E13.s9 · Verification, sweeps and performance (2027-12-05 to 2027-12-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E13.50 | Unit tests for the storage engine (ports of the C++ storage tests) | task | p1 | wi_HZ7MD907NTTE |
| E13.51 | Sweep: test/sql/storage (415 files outside compression) passes unchanged | task | p1 | wi_NKPMXN78WJP6 |
| E13.52 | Sweep: test/sql/attach (86 files) and test/sql/storage_version passes unchanged | task | p1 | wi_C4MQY96PV7P8 |
| E13.53 | Sweep: test/sql/outofcore (10 files) under a memory limit | task | p1 | wi_87NBE71F8RX0 |
| E13.54 | Whole suite under the storage configs | task | p1 | wi_38KSNFH4VKC3 |
| E13.55 | Byte-compatibility harness (tools/storage-diff) | task | p1 | wi_ABWEZGWS5S4V |
| E13.56 | Cross-version corpus: files from every storage version both ways | task | p1 | wi_688E3MKZNKHR |
| E13.57 | Performance: persistent ingestion, checkpoint and scans against the reference | task | p2 | wi_DT4ADS8PZKFF |
| E13.58 | Native leak check of long-running storage paths | task | p2 | wi_3QHJ8FM6PD0M |

- **E13.50** Upstream: src/include/duckdb/storage/storage_manager.hpp. Loup: tests/unit/storage/. Port to Loup the C++ tests sqllogictest cannot run: test/sql/storage/test_storage.cpp, test/sql/storage/test_buffer_manager.cpp, test/sql/storage/test_checksum.cpp, test/sql/storage/test_database_size.cpp, test/persistence, test/common/test_storage_fuzz.cpp, test/api/test_read_only.cpp, test/api/test_dbdir.cpp, test/api/test_data_table_scan_without_row_groups.cpp, plus header/free-list/metadata pointer round trips. Depends on: E00, E13.40. Tests: test/sql/storage/test_storage.cpp, test/persistence/test_persistence.cpp, test/persistence/test_locking.cpp, test/persistence/test_sequence_crash.cpp. Done when: every ported case passes on the host libOS lane.

- **E13.51** Loup: tests/harness. Run test/sql/storage except test/sql/storage/compression (E14) under the Loup runner, including the top-level files (81 .test/.test_slow), wal (60), types (49), optimistic_write (28), catalog (26), parallel (19), vacuum (12), read_duckdb (11), partial_blocks (10), and the rest. Depends on: E13.s1, E13.s2, E13.s3, E13.s4, E13.s5, E13.s6, E13.s7, E13.s8. Tests: test/sql/storage, test/sql/storage/tpch, test/sql/storage/tpcds, test/sql/storage/extensions, test/sql/storage/constraints. Done when: every file the reference passes also passes, with the same skips.

- **E13.52** Loup: tests/harness. Depends on: E13.43, E13.41. Tests: test/sql/attach, test/sql/storage_version. Done when: every file the reference passes also passes.

- **E13.53** Loup: tests/harness. Larger-than-memory aggregation, joins, sort and window spill through E13.10 and E13.11. Depends on: E13.10, E13.11, E10, E11, E12. Tests: test/sql/outofcore, test/sql/storage/buffer_manager. Done when: every file passes unchanged and peak resident memory stays within memory_limit plus the reference's overshoot.

- **E13.54** Loup: tests/harness. Run the sqllogictest suite with test/configs/force_storage.json, test/configs/force_storage_restart.json, test/configs/wal_verification.json, test/configs/block_size_16kB.json, test/configs/latest_storage.json and test/configs/vector_size_512.json (vector size is fixed at build time, so that config needs a second build profile). Depends on: E13.51. Tests: test/configs/force_storage.json, test/configs/block_size_16kB.json. Done when: each config passes the files the reference passes under it.

- **E13.55** Loup: tools/storage-diff/. Run the same deterministic workload with threads=1 on the reference build (E00) and on loup-duckdb, compare .duckdb files block by block and .wal files entry by entry, decode the first difference (header field, metadata chain, segment), and cross-open each side's files in the other. Random fields are pinned: the 16-byte db identifier (versions 67 and 68), the reservoir table sample in table statistics and encryption nonces come from a fixed RandomEngine seed in both builds (the deterministic reference build of E00.47); they are never masked (decided 2026-12-19: byte-identical files), and the 32-byte library version strings are set to v1.5.6 and its source id. Depends on: E00, E00.47, E13.40. Tests: test/sql/storage/storage_types.test. Done when: the harness reports identical bytes for a corpus covering every type, codec and serialization version 1-7.

- **E13.56** Loup: tools/storage-diff/corpus/. Generate with the reference a corpus of databases at storage versions 64-68 and serialization versions 1-7 (every type, nested types, deletes, updates, indexes, views, macros, sequences, a pending WAL), open each in loup-duckdb and compare query results, then let loup-duckdb checkpoint each and open the result in the reference. Depends on: E13.55, E13.42. Tests: test/sql/storage_version, test/storage/bc. Done when: every corpus file round-trips both ways with identical results and identical bytes after a checkpoint by either side.

- **E13.57** Loup: tools/bench. Run benchmark/ingestion/persistent_storage/tpch, benchmark/tpch/storage/partial_checkpoint.benchmark, benchmark/micro/zonemaps and the TPC-H SF1 queries on a persistent database. Depends on: E13.51, E26, E35. Tests: test/sql/storage/storage_tpch.test_slow. Done when: each is within 2x of reference DuckDB v1.5.6 (proposed factor) on the same machine and thread count.

- **E13.58** Loup: tools/leakcheck. Run the checkpoint, WAL and spill loops (test/sql/storage/many_checkpoints_leak.test_slow, test/sql/storage/partial_blocks/many_columns_drop_table_leak.test_slow, test/sql/storage/test_repeated_checkpoint.test_slow, test/sql/outofcore) under the E35 leak checker. Depends on: E35, E13.51. Tests: test/sql/storage/many_checkpoints_leak.test_slow. Done when: no block, buffer or temporary file is leaked and resident memory is flat across iterations.

## E14 Compression and statistics: byte-compatible column segments

2027-07-05 to 2028-02-25 · `wi_V0NJZZMP0WY6`

### E14.s1 · Framework and uncompressed segments (2027-07-05 to 2027-08-06)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.1 | Design: compression functions and bit-level kernels in Loup | task | p1 | wi_K1CZEFYJ3DD6 |
| E14.2 | Compression framework, method registry and selection settings | feature | p1 | wi_5D6ZMG205P66 |
| E14.3 | Uncompressed fixed-size segments | feature | p1 | wi_CWGDRSR75072 |
| E14.4 | Uncompressed string segments with overflow blocks | feature | p1 | wi_9NBE3DPMQJBF |
| E14.5 | Uncompressed validity segments | feature | p1 | wi_JBKC5KHCAVW8 |
| E14.6 | Constant segments and empty validity | feature | p1 | wi_YM42M1JTGPSW |

- **E14.1** Upstream: src/include/duckdb/function/compression/compression.hpp, src/include/duckdb/storage/compression/bitpacking.hpp. Loup: source/storage/compression/. CompressionFunction is a record of eleven function pointers (init/analyze/final analyze, init/compress/finalize, init scan/scan/scan partial/fetch row/skip, plus select, filter and serialize-state hooks) instantiated per physical type from C++ templates. Decide how Loup generics or code generation produce the per-type instances, how analyze and compression states are owned, and how unaligned little-endian bit packing and 128-bit integers are written without SIMD intrinsics and still fast. Depends on: E13.s1, E03. Done when: the design is reviewed and an RLE prototype for int32 compresses and scans through it in tests/unit/compression.

- **E14.2** Upstream: src/function/compression_config.cpp, src/include/duckdb/function/compression_function.hpp. Loup: source/function/compression_config.loup. The CompressionFunctionSet of 19 physical-type slots, the method order (constant, uncompressed, RLE, bitpacking, dictionary, Chimp, Patas, ALP, ALPRD, FSST, ZSTD, roaring, empty, DICT_FSST) that decides ties, which methods are offered as candidates, force_compression, disabled_compression_methods and their errors, and the CompressionType values stored on disk. Depends on: E14.1, E24. Tests: test/sql/storage/compression/compression_selection.test, test/sql/storage/compression/simple_compression.test, test/sql/storage/compression/test_using_compression.test, test/sql/pragma/test_force_compression.test, test/sql/pragma/test_disabled_compression.test. Done when: for the same data the analysis picks the same method as the reference, and the tests pass unchanged.

- **E14.3** Upstream: src/storage/compression/uncompressed.cpp, src/storage/compression/fixed_size_uncompressed.cpp, src/include/duckdb/storage/segment/uncompressed.hpp. Loup: source/storage/compression/fixed_size_uncompressed.loup. Plain little-endian values for every fixed-width physical type including INT128/UINT128 and INTERVAL, appends that fill a block, scans, partial scans and fetch. Depends on: E14.2. Tests: test/sql/storage/compression/compression_null.test_slow. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.4** Upstream: src/storage/compression/string_uncompressed.cpp, src/include/duckdb/storage/string_uncompressed.hpp. Loup: source/storage/compression/string_uncompressed.loup. Segment header with the dictionary end, i32 offsets growing forward and string bytes growing backward from the end of the block, big strings as a marker plus overflow block id and offset (written by E13), in-memory string heaps for transient segments. Depends on: E14.2, E13.s4. Tests: test/sql/storage/compression/string, test/sql/storage/null_byte_storage.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.5** Upstream: src/storage/compression/validity_uncompressed.cpp. Loup: source/storage/compression/validity_uncompressed.loup. Validity bitmaps in 64-bit words, appends at arbitrary bit offsets with the shift masks, scans into validity masks at unaligned offsets, and the fast paths for all-valid words. Depends on: E14.2. Tests: test/sql/storage/compression/compression_null.test_slow, test/sql/storage/test_unaligned_scan.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.6** Upstream: src/storage/compression/numeric_constant.cpp, src/storage/compression/empty_validity.cpp, src/include/duckdb/storage/compression/empty_validity.hpp. Loup: source/storage/compression/numeric_constant.loup. Constant segments store no data (the value comes from the segment statistics, also for constant validity), and the EMPTY method writes no validity segment when a column has no NULLs. Depends on: E14.2, E14.10. Tests: test/sql/storage/compression/constant. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

### E14.s2 · Integer codecs (2027-08-07 to 2027-09-09)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.7 | RLE | feature | p1 | wi_YRR7DXFHKQRQ |
| E14.8 | Bit-packing kernels (generated, replaces third_party/fastpforlib) | feature | p1 | wi_1YHX7Y5CM01C |
| E14.9 | Bitpacking compression | feature | p1 | wi_561CASJZVXFN |
| E14.10 | Bitpacking for HUGEINT and UHUGEINT | feature | p2 | wi_VNEKF78TDGF8 |

- **E14.7** Upstream: src/storage/compression/rle.cpp. Loup: source/storage/compression/rle.loup. Values then u16 run lengths with the offset of the counts in the segment header, runs split at the u16 limit, NULLs folded into the run of the previous value, and RLE selection/filter pushdown during scans. Depends on: E14.2. Tests: test/sql/storage/compression/rle. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.8** Upstream: third_party/fastpforlib/, src/include/duckdb/common/bitpacking.hpp. Loup: source/lib/fastpforlib/. Pack and unpack of 32-value groups at every width 0-64 for 8/16/32/64-bit and 128-bit integers, generated by a script into unrolled Loup code as fastpforlib is (its 1,284-line bitpacking.cpp is generated), plus BitpackingPrimitives (width search, FOR and delta helpers, sign handling). Depends on: E14.1. Tests: test/sql/storage/compression/bitpacking. Done when: unit tests in tests/unit/compression round-trip every width and type, and packed bytes equal fastpforlib's for the same input.

- **E14.9** Upstream: src/storage/compression/bitpacking.cpp. Loup: source/storage/compression/bitpacking.loup. Groups of 2048 values compressed as CONSTANT, CONSTANT_DELTA, DELTA_FOR or FOR, the mode chosen per group with the reference rules, metadata entries (mode in the top byte, offset below) growing backward from the end of the segment, force_bitpacking_mode, and skip/fetch inside a group. Depends on: E14.8. Tests: test/sql/storage/compression/bitpacking, test/sql/storage/compact_block_size/ensure_bitpacking.test, test/sql/storage/compact_block_size/ensure_no_bitpacking.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.10** Upstream: src/storage/compression/bitpacking_hugeint.cpp. Loup: source/storage/compression/bitpacking_hugeint.loup. The 128-bit pack and unpack paths that bitpacking uses for INT128/UINT128 and DECIMAL(38). Depends on: E14.9. Tests: test/sql/storage/compression/bitpacking, test/sql/storage/types/test_hugeint_storage.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

### E14.s3 · String codecs (2027-09-10 to 2027-10-13)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.11 | Dictionary compression (serialization versions below 5) | feature | p1 | wi_7CRVH6BVPX3C |
| E14.12 | FSST library port (replaces third_party/fsst) | feature | p1 | wi_JGESEMW4JWFJ |
| E14.13 | FSST segment compression (serialization versions below 5) | feature | p1 | wi_PXDWT0SEP400 |
| E14.14 | DICT_FSST analysis and compression | feature | p1 | wi_94Y7BF635CY0 |
| E14.15 | DICT_FSST scan and decompression | feature | p1 | wi_3V3VBECFJNP5 |
| E14.16 | ZSTD segment compression | feature | p2 | wi_C2YCMCGK74MR |
| E14.17 | If ask A8 is declined: zstd in source/lib/zstd | feature | p3 | wi_3XWXT2EYZC6C |

- **E14.11** Upstream: src/storage/compression/dictionary_compression.cpp, src/storage/compression/dictionary/. Loup: source/storage/compression/dictionary/. Bit-packed selection indexes into a per-segment dictionary with offsets, analysis by distinct count, dictionary vectors emitted on scan. From serialization version 5 the method is read-only and DICT_FSST is written instead. Depends on: E14.8, E14.4. Tests: test/sql/storage/compression/dictionary. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage version 64 at serialization versions 1-4 (write) and all versions (read), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.12** Upstream: third_party/fsst/, src/common/fsst.cpp, src/include/duckdb/common/fsst.hpp. Loup: source/lib/fsst/. Symbol table construction from the deterministic sample (FSST_HASH-based line selection), the five build rounds and gain heuristics, symbol table export/import format, and bulk compress/decompress. The symbol table must be bit-identical to libfsst's for the same input, since it is stored in segments. Depends on: E14.1. Tests: test/sql/storage/compression/fsst. Done when: for a corpus of string columns the exported symbol tables and compressed bytes equal libfsst's, checked by unit tests in tests/unit/compression.

- **E14.13** Upstream: src/storage/compression/fsst.cpp. Loup: source/storage/compression/fsst.loup. Segment header with the symbol table, bit-packed compressed lengths in groups, compressed strings growing from the end, late decompression into FSST vectors (E03) and fetch. From serialization version 5 it is read-only. Depends on: E14.12, E14.8. Tests: test/sql/storage/compression/fsst. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage version 64 at serialization versions 1-4 (write) and all versions (read), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.14** Upstream: src/storage/compression/dict_fsst/compression.cpp, src/storage/compression/dict_fsst/analyze.cpp. Loup: source/storage/compression/dict_fsst/. The combined method of serialization version 5 and later: a dictionary of distinct strings, optionally FSST-encoded, with bit-packed indexes and lengths, the mode switches (dictionary only, FSST only, both) decided while appending, and segment layout. Depends on: E14.12, E14.8. Tests: test/sql/storage/compression/dict_fsst, test/sql/storage/compression/compression_selection_dict_fsst.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 5-7 (storage versions 66-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.15** Upstream: src/storage/compression/dict_fsst.cpp, src/storage/compression/dict_fsst/decompression.cpp. Loup: source/storage/compression/dict_fsst/. Function registration, scans that emit dictionary vectors (or FSST vectors for late decompression), fetch row, skip, and the select/filter hooks. Depends on: E14.14. Tests: test/sql/storage/compression/dict_fsst, test/sql/storage/update/dictionary_update_null.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 5-7 (storage versions 66-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.16** Upstream: src/storage/compression/zstd.cpp, src/include/duckdb/storage/compression/zstd/zstd.hpp. Loup: source/storage/compression/zstd.loup. Strings compressed per vector (2048 rows) with streaming zstd at the library default level (ZSTD_defaultCLevel, 3), string lengths before the compressed stream, page-spanning output across segment and overflow blocks, and analysis that only picks it for long strings. Offered from serialization version 4. Depends on ask A3 (zstd, which must produce frames byte-identical to libzstd 1.5.6 at level 3 through the streaming API). Depends on: E14.4, E29. Tests: test/sql/storage/compression/zstd, test/sql/storage/memory/in_memory_disabled_zstd.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 4-7 (storage versions 65-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.17** Upstream: third_party/zstd/. Loup: source/lib/zstd/. A Loup Zstandard port (frame format, streaming compression at the levels DuckDB uses including negative levels for temporary files, decompression with checksums), byte-compatible with libzstd 1.5.6. Shared with E13 (temporary files), E23 and E29. Depends on: E14.1. Tests: test/sql/storage/compression/zstd. Done when: E14.16 passes on the Loup port and its frames equal libzstd's for the same input and level.

### E14.s4 · Floating-point codecs (2027-10-14 to 2027-11-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.18 | ALP | feature | p1 | wi_ZCXWKM4DE8BG |
| E14.19 | ALPRD | feature | p1 | wi_TH38KKHNETD4 |
| E14.20 | Chimp scan (deprecated, read-only) | feature | p2 | wi_ZGEXBF6TCY7T |
| E14.21 | Patas scan (deprecated, read-only) | feature | p2 | wi_8G2HAC3BE4N4 |

- **E14.18** Upstream: src/storage/compression/alp/, src/include/duckdb/storage/compression/alp/. Loup: source/storage/compression/alp/. Adaptive lossless floating point: sampling to choose the (exponent, factor) combinations per row group, per-vector encoding with frame-of-reference bit packing, exceptions with positions, and the exact double arithmetic (fast rounding, the magic-number trick) that makes the choice and the bytes reproducible. Depends on: E14.8. Tests: test/sql/storage/compression/alp. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.19** Upstream: src/storage/compression/alprd.cpp, src/include/duckdb/storage/compression/alprd/. Loup: source/storage/compression/alprd/. ALP for real doubles: splitting values into left and right parts at the best bit position, a left-part dictionary of up to 8 entries with exceptions, and bit-packed right parts. Depends on: E14.8. Tests: test/sql/storage/compression/alprd. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.20** Upstream: src/storage/compression/chimp/, src/include/duckdb/storage/compression/chimp/. Loup: source/storage/compression/chimp/. v1.5.6 can no longer write Chimp (analyze returns nothing and compress throws "Chimp has been deprecated"), but files from v0.9-v1.1 with Chimp segments must scan: the bit reader, leading-zero and flag buffers, packed data and the Chimp128 ring-buffer decoder. Depends on: E14.2. Tests: test/sql/storage/compression/chimp. Done when: the chimp.db file in that directory reads with the reference's results and chimp_read.test_slow passes unchanged.

- **E14.21** Upstream: src/storage/compression/patas.cpp, src/include/duckdb/storage/compression/patas/. Loup: source/storage/compression/patas/. Read-only like Chimp: byte-aligned XOR decoding with the packed trailing-zero/byte-count/index triples, and the corrupted-file error. Depends on: E14.20. Tests: test/sql/storage/compression/patas. Done when: patas.db reads with the reference's results and the corrupted-file test fails with the same error.

### E14.s5 · Roaring validity compression (2027-11-16 to 2027-12-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.22 | Roaring containers, metadata and common code | feature | p1 | wi_RXRPGDZGAX6K |
| E14.23 | Roaring analysis and compression | feature | p1 | wi_9E2WWC1KDKZA |
| E14.24 | Roaring scan, fetch and skip | feature | p1 | wi_N3XA7GWD3EBR |

- **E14.22** Upstream: src/include/duckdb/storage/compression/roaring/roaring.hpp, src/storage/compression/roaring/common.cpp, src/storage/compression/roaring/metadata.cpp. Loup: source/storage/compression/roaring/. Containers of 2048 rows as run, array (valid or invalid positions) or bitset, chosen by size with the reference thresholds, the container metadata (type bits, run and array counts, bit-packed), and the function registration. Offered from serialization version 4, and for BOOL from 7. Depends on: E14.8. Tests: test/sql/storage/compression/roaring. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 4-7 (storage versions 65-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.23** Upstream: src/storage/compression/roaring/analyze.cpp, src/storage/compression/roaring/compress.cpp, src/include/duckdb/storage/compression/roaring/appender.hpp. Loup: source/storage/compression/roaring/. The analyze state that sizes every container type, the appender that walks validity masks, and segment writing with metadata at the end. Depends on: E14.22. Tests: test/sql/storage/compression/roaring. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 4-7 (storage versions 65-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.24** Upstream: src/storage/compression/roaring/scan.cpp. Loup: source/storage/compression/roaring/. Container scan states for each container type into validity masks and booleans, partial scans and FetchRow. Depends on: E14.22. Tests: test/sql/storage/compression/roaring. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 4-7 (storage versions 65-68), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

### E14.s6 · Statistics, zonemaps and HyperLogLog (2027-12-20 to 2028-01-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.25 | BaseStatistics and numeric statistics, zonemap checks | feature | p1 | wi_EPCSECNN2XDN |
| E14.26 | String, list, struct, array, column and distinct statistics | feature | p1 | wi_PYAH0304J8DS |
| E14.27 | GEOMETRY and VARIANT statistics | feature | p2 | wi_BYR1R2A35D11 |
| E14.28 | HyperLogLog, bit-exact in both stored formats (replaces third_party/hyperloglog for storage) | feature | p1 | wi_WCNHTVG09JC9 |

- **E14.25** Upstream: src/storage/statistics/base_statistics.cpp, src/storage/statistics/numeric_stats.cpp, src/include/duckdb/storage/statistics/numeric_stats_union.hpp, src/storage/statistics/segment_statistics.cpp, src/include/duckdb/storage/statistics/node_statistics.hpp. Loup: source/storage/statistics/. has_null, has_no_null, distinct count, typed min/max per physical type, merge and copy, serialization (field ids and defaults as on disk), CheckZonemap against table filters with FilterPropagateResult, and stats_to_string output. Depends on: E02, E03. Tests: test/sql/function/generic/test_stats.test, test/sql/pragma/test_storage_info.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.26** Upstream: src/storage/statistics/string_stats.cpp, src/storage/statistics/list_stats.cpp, src/storage/statistics/struct_stats.cpp, src/storage/statistics/array_stats.cpp, src/storage/statistics/column_statistics.cpp, src/storage/statistics/distinct_statistics.cpp. Loup: source/storage/statistics/. String statistics with 8-byte min/max prefixes, max string length and the unicode flag, child statistics for nested types, ColumnStatistics pairing BaseStatistics with distinct statistics, and the sampling rate of DistinctStatistics. Depends on: E14.25, E14.28. Tests: test/sql/storage/distinct_statistics_storage.test, test/sql/storage/compression/string/filter_pushdown.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization versions 1-7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.27** Upstream: src/storage/statistics/geometry_stats.cpp, src/storage/statistics/variant_stats.cpp. Loup: source/storage/statistics/. Geometry bounding boxes and geometry-type sets (written only from serialization version 7), variant shredding statistics that drive E13 shredding, and their zonemap checks. Depends on: E14.25, E03. Tests: test/sql/types/geo/geometry_stats.test, test/sql/types/geo/geometry_stats_prune.test, test/sql/storage/types/variant/variant_extract_stats.test. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 1-7 (GEOMETRY layout from 7), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

- **E14.28** Upstream: src/common/types/hyperloglog.cpp, src/include/duckdb/common/types/hyperloglog.hpp, third_party/hyperloglog/. Loup: source/common/types/hyperloglog.loup, source/lib/hyperloglog/. DuckDB's own 64-register HLL is HLL_V2 (serialization version 3 and later). Below 3, which is the default, statistics are written as HLL_V1: the Redis dense HLL from third_party/hyperloglog, filled by HLLV1::FromNew with its five-round search that calls hll_count, so the Redis estimator (tau/sigma, doubles) must be ported bit-exact; the sparse encoding and sds strings are not needed. Shared with E19 (approx_count_distinct). Depends on: E02. Tests: test/sql/storage/distinct_statistics_storage.test, test/common/test_hyperlog.cpp. Done when: byte compatibility with the reference DuckDB v1.5.6 for serialization versions 1-2 (HLL_V1) and 3-7 (HLL_V2), checked by round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests pass unchanged.

### E14.s7 · Verification, sweep and performance (2028-01-23 to 2028-02-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E14.29 | Unit tests for codecs and statistics | task | p1 | wi_VF2VVMT1906Q |
| E14.30 | Compression byte-compatibility sweep across storage versions | task | p1 | wi_D06QHEKGW7N3 |
| E14.31 | Sweep: test/sql/storage/compression (186 files) passes unchanged | task | p1 | wi_H247PT62YMAB |
| E14.32 | Performance: compression and scan benchmarks against the reference | task | p2 | wi_ARFFNRHCE1DQ |

- **E14.29** Upstream: src/include/duckdb/function/compression/compression.hpp. Loup: tests/unit/compression/. Per codec: round trips at the edges (empty, single row, all NULL, exactly one vector, a full block at 16 KiB and 256 KiB block sizes, maximum widths, NaN and -0.0 for ALP/ALPRD, 4 GiB strings for ZSTD), golden segment bytes captured from the reference, and ports of test/common/test_hyperlog.cpp and the codec parts of test/common/test_storage_fuzz.cpp. Depends on: E14.s1, E00. Tests: test/common/test_hyperlog.cpp, test/common/test_storage_fuzz.cpp. Done when: every case passes natively on the libOS lane.

- **E14.30** Loup: tools/storage-diff/. Every method over the E13 corpus at every serialization version 1-7 and both block sizes (16 KiB and 256 KiB), forced with force_compression and chosen automatically, written by each side and read by the other. Depends on: E13.s9, E14.s2, E14.s3, E14.s4, E14.s5, E14.s6. Tests: test/configs/latest_storage.json, test/configs/block_size_16kB.json. Done when: segment bytes are identical and each side reads the other's files with identical results.

- **E14.31** Loup: tests/harness. alp (25), alprd (22), bitpacking (22), roaring (31), rle (17), dict_fsst (17), string (14), zstd (12), fsst (7), dictionary (6), constant (5), patas (3), chimp (2) and the top-level files, also under test/configs/block_size_16kB.json and test/configs/latest_storage.json. Depends on: E14.30. Tests: test/sql/storage/compression. Done when: every file the reference passes also passes, under each config.

- **E14.32** Loup: tools/bench. Run benchmark/micro/compression (alp, alprd, bitpacking, bitpacking_hugeint, dictionary, fsst, rle, roaring, string, zstd and store_tpch_sf1.benchmark) and benchmark/micro/zonemaps, and run store_tpch_sf1 under the E35 leak checker. Depends on: E14.31, E35. Tests: test/sql/storage/compression/compression_selection.test. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 (proposed factor) on the same machine and thread count, and no leaks are reported.

## E15 Transactions and MVCC

2027-06-07 to 2027-11-12 · `wi_0TWQK2E0ZCF4`

### E15.s1 · Design and transaction lifecycle (2027-06-07 to 2027-07-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E15.1 | Design: MVCC version chains, undo buffer and locking in Loup | task | p1 | wi_P40PT3CGTWD3 |
| E15.2 | Transaction, TransactionManager and TransactionContext | feature | p1 | wi_35WFJB2GWN5S |
| E15.3 | MetaTransaction across attached databases | feature | p1 | wi_Z0MXXKEPSGKV |
| E15.4 | DuckTransactionManager: start, commit, rollback and cleanup | feature | p1 | wi_RAE7TST1KTY6 |
| E15.5 | DuckTransaction: recording changes and writing them at commit | feature | p1 | wi_GHANZ71JBRBF |
| E15.6 | Undo buffer and its allocator | feature | p1 | wi_TEDVZDFWMWDG |
| E15.7 | Commit, rollback and cleanup states | feature | p1 | wi_DZN2ZJRYWBNH |

- **E15.1** Upstream: src/include/duckdb/transaction/duck_transaction.hpp, src/include/duckdb/transaction/undo_buffer.hpp, src/include/duckdb/storage/table/chunk_info.hpp. Loup: source/transaction/. Transaction ids start at 2^62 and commit ids count up from 0, version chains (UpdateInfo lists, ChunkVectorInfo inserted/deleted arrays) are reached from undo buffer entries by raw pointer and read concurrently with atomics. Decide the Loup representation (arena-allocated entries and typed handles, or owned nodes with weak back references), the atomic and memory-order guarantees needed, and the lock order (start-transaction lock, checkpoint lock, table append lock, segment locks) so that E13 and E15 agree. Depends on: E01, E13.s1. Done when: the design is reviewed and a prototype version chain passes concurrent reader/writer unit tests in tests/unit/transaction.

- **E15.2** Upstream: src/transaction/transaction.cpp, src/transaction/transaction_manager.cpp, src/transaction/transaction_context.cpp, src/include/duckdb/transaction/transaction_data.hpp. Loup: source/transaction/transaction_context.loup. Auto-commit per statement, BEGIN/COMMIT/ROLLBACK and ABORT, invalidated transactions after an error, and the exact errors ("cannot start a transaction within a transaction", "failed to commit: no transaction active", "Current transaction is aborted"). Depends on: E15.1, E24. Tests: test/sql/transactions/test_basic_transactions.test, test/sql/transactions/transaction_errors.test, test/sql/transactions/test_transaction_abort.test, test/sql/transactions/aborted_transaction_commit.test. Done when: the tests pass unchanged.

- **E15.3** Upstream: src/transaction/meta_transaction.cpp. Loup: source/transaction/meta_transaction.loup. One transaction per attached database started lazily, commit in reverse start order, the single-writer rule ("Attempting to write to database ... in a transaction that has already modified database ..."), read-only transactions and their errors, and the referenced-database tracking. Depends on: E15.2, E13.s8. Tests: test/sql/transactions/test_read_only_transactions.test, test/sql/attach/attach_transactionality.test, test/sql/attach/attach_read_only_transaction.test, test/sql/attach/attach_modify_multiple_databases.test. Done when: the tests pass unchanged.

- **E15.4** Upstream: src/transaction/duck_transaction_manager.cpp, src/include/duckdb/transaction/duck_transaction_manager.hpp. Loup: source/transaction/duck_transaction_manager.loup. Start timestamps and ids, the lowest active start and id, commit-id assignment under the transaction lock, the decision to checkpoint at commit (WAL size over checkpoint_threshold, no other transactions, no conflicts) and its fallbacks, old transactions kept until no reader can see them, and cleanup in commit order. Depends on: E15.2, E13.s7. Tests: test/sql/transactions/test_multi_version.test, test/sql/transactions/test_interleaved_versions.test, test/sql/storage/checkpoint/test_checkpoint_failure_delayed_commit.test. Done when: the tests pass unchanged.

- **E15.5** Upstream: src/transaction/duck_transaction.cpp. Loup: source/transaction/duck_transaction.loup. PushCatalogEntry, PushAppend, PushDelete, PushUpdate and sequence usage into the undo buffer, modified-table tracking, local storage ownership, WriteToWAL through the commit state, Commit/Rollback/Cleanup, and the storage commit state that undoes a WAL write when commit fails. Depends on: E15.4, E15.6. Tests: test/sql/transactions/test_transaction_functionality.test, test/sql/storage/test_large_commits.test. Done when: the tests pass unchanged.

- **E15.6** Upstream: src/transaction/undo_buffer.cpp, src/transaction/undo_buffer_allocator.cpp, src/include/duckdb/transaction/append_info.hpp, src/include/duckdb/transaction/delete_info.hpp, src/include/duckdb/transaction/update_info.hpp. Loup: source/transaction/undo_buffer.loup. Typed entries (catalog entry, insert, delete, update, sequence value, attached database) in buffer-managed slabs, iterated forward for commit and cleanup and backward for rollback, and the change statistics used by the checkpoint decision. Depends on: E15.1, E13.s2. Tests: test/sql/transactions/test_index_huge_aborted_append.test. Done when: unit tests in tests/unit/transaction pass and the test passes unchanged.

- **E15.7** Upstream: src/transaction/commit_state.cpp, src/transaction/rollback_state.cpp, src/transaction/cleanup_state.cpp. Loup: source/transaction/commit_state.loup. Committing each undo entry (stamping commit ids on catalog entries, inserts, deletes and updates, writing catalog changes to the WAL in order, the "Failed to alter table" check), rolling back in reverse, and cleanup that frees version info and index entries once invisible. Depends on: E15.6, E06. Tests: test/sql/transactions/test_transaction_local_data.test, test/sql/transactions/rollback_drop_table_with_delete.test. Done when: the tests pass unchanged.

### E15.s2 · Versions and transaction-local storage (2027-07-16 to 2027-08-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E15.8 | Chunk version info and row visibility | feature | p1 | wi_6FND337M4YV2 |
| E15.9 | RowVersionManager and persisted deletes | feature | p1 | wi_3VBP7K1F8G6D |
| E15.10 | Transaction-local storage | feature | p1 | wi_VA0VY957F44Q |
| E15.11 | Storage lock and checkpoint lock | feature | p1 | wi_A2PARSGKAAVC |

- **E15.8** Upstream: src/storage/table/chunk_info.cpp. Loup: source/storage/table/chunk_info.loup. ChunkConstantInfo and ChunkVectorInfo with inserted and deleted ids per row, the visibility rules for a transaction (committed before start, or own id), committed-only reads for checkpoints, "Conflict on tuple deletion!", and the serialized delete format (constant or vector entries) persisted in row group delete pointers. Depends on: E15.1, E13.s5. Tests: test/sql/transactions/count_star_transactions.test, test/sql/transactions/transaction_insert_mixed_deletes.test, test/sql/transactions/test_null_version.test. Done when: the tests pass unchanged and persisted deletes are byte-compatible with the reference DuckDB v1.5.6 for storage versions 64-68, checked by round-tripping files both ways.

- **E15.9** Upstream: src/storage/table/row_version_manager.cpp. Loup: source/storage/table/row_version_manager.loup. Per-row-group version info keyed by vector, append/commit/revert of insert versions, delete vectors written to metadata blocks on checkpoint and reused when unchanged, and cleanup of fully committed vectors. Depends on: E15.8, E13.s3. Tests: test/sql/transactions/min_max_deletes.test, test/sql/transactions/min_max_updates.test, test/sql/storage/delete/test_unchanged_deletes.test. Done when: the tests pass unchanged and delete metadata is byte-compatible with the reference DuckDB v1.5.6 for storage versions 64-68, checked by round-tripping files both ways.

- **E15.10** Upstream: src/storage/local_storage.cpp, src/include/duckdb/transaction/local_storage.hpp. Loup: source/storage/local_storage.loup. Uncommitted appends kept in a local row group collection with local indexes, updates and deletes of local rows, flushing large appends through optimistic writes, local ALTER (add/drop column, change type), and merging into the table at commit with the constraint checks. Depends on: E15.5, E13.s5, E17. Tests: test/sql/transactions/test_transaction_local_add.test, test/sql/transactions/test_transaction_local_alter_type.test, test/sql/transactions/test_transaction_local_drop.test, test/sql/transactions/test_transaction_local_unique.test, test/sql/transactions/test_index_transaction_local.test. Done when: the tests pass unchanged.

- **E15.11** Upstream: src/storage/storage_lock.cpp, src/include/duckdb/storage/storage_lock.hpp. Loup: source/storage/storage_lock.loup. Shared/exclusive locks with TryGetExclusiveLock and TryUpgradeCheckpointLock used for the checkpoint lock and per-table append locks. Depends on: E15.1, E01. Tests: test/sql/attach/attach_checkpoint_deadlock.test_slow, test/sql/attach/attach_force_checkpoint_deadlock.test_slow. Done when: the tests pass unchanged and a stress test in tests/unit/transaction shows no deadlock.

### E15.s3 · Conflicts, rollback and concurrency (2027-08-25 to 2027-10-03)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E15.12 | Write-write conflict detection | feature | p1 | wi_3PR8ZPFW89PN |
| E15.13 | Transactional DDL and catalog rollback | feature | p1 | wi_D7CWV25M1W1F |
| E15.14 | Index versioning inside transactions | feature | p2 | wi_0BQFSX327GD6 |
| E15.15 | Statement atomicity and the multi-statement preprocessor | feature | p2 | wi_VQYVZK4WNE5C |
| E15.16 | Checkpoints alongside running transactions | feature | p1 | wi_6YAFGH70NT0J |

- **E15.12** Upstream: src/include/duckdb/transaction/update_info.hpp. Loup: source/transaction/. The conflict checks spread over update segments, chunk info, the catalog set and DataTable (E13, E06), checked end to end: "Conflict on update!", "Conflict on tuple deletion!", "Catalog write-write conflict on create/alter", and "Transaction conflict: attempting to insert into table", raised at the same statement as the reference. Depends on: E15.8, E13.s4, E06. Tests: test/sql/transactions/conflict_drop_then_delete.test, test/sql/transactions/conflict_rename_append.test, test/sql/transactions/test_create_drop_conflict.test, test/sql/transactions/test_from_update_conflict.test, test/sql/transactions/test_alter_sequence_ownership_conflict.test. Done when: the tests pass unchanged.

- **E15.13** Upstream: src/include/duckdb/transaction/transaction.hpp. Loup: source/transaction/. DROP, ALTER and CREATE inside a transaction rolled back with their data, indexes and dependent objects, stacked schema changes, and drop-then-delete interleavings. Depends on: E15.7, E06. Tests: test/sql/transactions/rollback_drop.test, test/sql/transactions/rollback_drop_table.test, test/sql/transactions/rollback_drop_index.test, test/sql/transactions/test_stacked_schema_change.test, test/sql/catalog/drop_create_rollback.test. Done when: the tests pass unchanged.

- **E15.14** Upstream: src/include/duckdb/transaction/delete_info.hpp. Loup: source/transaction/. Pending inserts, deletes and updates of indexed rows (deleted rows kept in the ART until cleanup), aborted appends removed from indexes, and versioned lookups, together with E17. Depends on: E15.10, E17. Tests: test/sql/transactions/test_index_pending_delete.test, test/sql/transactions/test_index_pending_update.test, test/sql/transactions/test_index_versioned_deletes.test, test/sql/transactions/test_index_rollback_flushed_data.test, test/sql/transactions/revert_commit_index_corruption_drop_table.test. Done when: the tests pass unchanged.

- **E15.15** Upstream: src/transaction/transaction_context.cpp. Loup: source/transaction/transaction_context.loup. A statement that expands into several (COPY FROM DATABASE, PIVOT, PRAGMA) runs in one transaction and rolls back as a whole, also after BEGIN and with chained statements, respecting the invalidation policy. Depends on: E15.2, E24. Tests: test/sql/transactions/statement-preprocessor. Done when: the 10 files pass unchanged.

- **E15.16** Upstream: src/include/duckdb/transaction/duck_transaction_manager.hpp. Loup: source/transaction/. A checkpoint runs while readers continue and blocks writers only at the start, transactions commit into .wal.checkpoint meanwhile, automatic checkpoints are skipped when other transactions are active, and shutdown with running transactions loses nothing committed. Depends on: E15.4, E15.11, E13.s7. Tests: test/sql/attach/attach_concurrent_checkpoint.test_slow, test/sql/storage/concurrent_wal, test/sql/storage/multiple_clients_checkpoint_pending_updates.test, test/sql/storage/shutdown_running_transaction_updates.test. Done when: the tests pass unchanged.

### E15.s4 · Verification, sweeps and performance (2027-10-04 to 2027-11-12)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E15.17 | Unit tests for MVCC and the undo buffer | task | p1 | wi_SKYV77JYBGJ6 |
| E15.18 | Sweep: test/sql/transactions (70 files) passes unchanged | task | p1 | wi_KMB921XFN8DF |
| E15.19 | Concurrency sweep: every concurrentloop/concurrentforeach file, repeated | task | p2 | wi_CBCQ9S1950CQ |
| E15.20 | Performance and leak check of transactional workloads | task | p2 | wi_SP0PPFZD45S5 |

- **E15.17** Upstream: src/include/duckdb/transaction/undo_buffer_allocator.hpp. Loup: tests/unit/transaction/. A visibility matrix (insert/delete/update by committed, aborted, own and concurrent transactions at every start time), undo buffer commit/rollback/cleanup order, lowest-active-id cleanup, and multi-threaded append/delete/update races with invariant checks. Depends on: E15.s1, E15.s2. Tests: test/sql/transactions/test_multi_version_large.test. Done when: every case passes natively on the libOS lane, repeated 1,000 times without failure.

- **E15.18** Loup: tests/harness. Including types (3) and statement-preprocessor (10). Depends on: E15.s1, E15.s2, E15.s3. Tests: test/sql/transactions. Done when: every file the reference passes also passes.

- **E15.19** Loup: tests/harness. The 100 files in test/sql that use concurrentloop or concurrentforeach (25 of them in transactions, storage and attach) run ten times in a row with threads above 1. Depends on: E15.18, E09. Tests: test/sql/storage/concurrent_table_insertion.test_slow, test/sql/transactions/rollback_drop_table_with_delete_concurrent.test. Done when: ten consecutive runs pass with no failure, hang or crash.

- **E15.20** Loup: tools/bench. Run benchmark/tpch/delete/delete_lineitem_half.benchmark, benchmark/tpch/upsert and benchmark/micro/update against the reference, and the transaction loops of test/sql/transactions/test_multi_version_large.test and test/sql/storage/test_large_interleaved_transactions.test_slow under the E35 leak checker. Depends on: E15.18, E35. Tests: test/sql/storage/test_large_interleaved_updates_deletes.test_slow. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 (proposed factor) on the same machine and thread count, and no undo buffer, version info or local storage is leaked.

## E16 DML and DDL execution

2027-06-21 to 2027-11-26 · `wi_FQPM54V7RJJ1`

### E16.s1 · INSERT and upsert (2027-06-21 to 2027-07-21)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E16.1 | INSERT operator and its plan: column mapping, defaults, parallel append, CTAS | feature | p1 | wi_EQP1FPZ9ERWX |
| E16.2 | Batch insert: order-preserving parallel insert with optimistic writes | feature | p1 | wi_4PZGJY5DBA0Z |
| E16.3 | ON CONFLICT DO NOTHING / DO UPDATE and INSERT OR REPLACE | feature | p1 | wi_WR0VWAPGQM7S |

- **E16.1** Upstream: src/execution/operator/persistent/physical_insert.cpp, src/execution/physical_plan/plan_insert.cpp, src/include/duckdb/execution/operator/persistent/physical_insert.hpp. Loup: source/execution/operator/persistent/physical_insert.loup, source/execution/physical_plan/plan_insert.loup. Column mapping (BY NAME, BY POSITION, DEFAULT VALUES, defaults and generated columns), sequential insert into the transaction-local storage, parallel insert with optimistic row-group writes when insertion order need not be kept, CREATE TABLE AS inserting into the new table, the row count or RETURNING rows as the source. Constraint errors come from storage (E13) and must keep the reference's text. ON CONFLICT handling in the same file is E16.3. Depends on: E09.s5, E13, E15. Tests: test/sql/insert (17), test/sql/returning/returning_insert.test, test/sql/create/create_as.test. Done when: these pass unchanged.

- **E16.2** Upstream: src/execution/operator/persistent/physical_batch_insert.cpp, src/include/duckdb/execution/operator/persistent/batch_memory_manager.hpp, src/include/duckdb/execution/operator/persistent/batch_task_manager.hpp. Loup: source/execution/operator/persistent/physical_batch_insert.loup, source/execution/operator/persistent/batch_memory_manager.loup. Per-batch row-group collections written optimistically, merge tasks that combine small batches in batch order (CollectionMerger), the batch memory manager that throttles sinks when unflushed batches exceed their share of memory (also used by batch COPY in E21), final append in order. Depends on: E16.1, E09.s5. Tests: test/sql/insert/insert_non_order_preserving.test_slow, test/sql/append, test/sql/parallelism/interquery/concurrent_batch_append.test_slow, test/sql/parallelism/interquery/concurrent_batch_append_pk.test_slow. Done when: these pass unchanged and row order of a batch-inserted table matches the reference.

- **E16.3** Upstream: src/common/types/conflict_manager.cpp, src/common/types/conflict_info.cpp. Loup: source/common/types/conflict_manager.loup, source/execution/operator/persistent/physical_insert.loup. OnConflictHandling in physical_insert.cpp: find conflicts against transaction-local and global indexes (E17) through the ConflictManager, reject two rows of one command hitting the same key (CheckDistinctness, "ON CONFLICT DO UPDATE can not update the same row twice in the same command"), evaluate DO UPDATE SET with excluded.* and the WHERE condition, update in place or delete and re-insert when indexed columns change, DO NOTHING counting skipped rows. Depends on: E16.1, E17. Tests: test/sql/upsert (46), test/sql/upsert/insert_or_replace, test/sql/upsert/postgres. Done when: test/sql/upsert passes unchanged.

### E16.s2 · UPDATE, DELETE, RETURNING and MERGE (2027-07-22 to 2027-08-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E16.4 | UPDATE operator | feature | p1 | wi_S0EHZQHB3KTY |
| E16.5 | DELETE operator and TRUNCATE | feature | p1 | wi_WJ6FFB1DYRN6 |
| E16.6 | RETURNING for INSERT, UPDATE, DELETE and MERGE | feature | p2 | wi_VDCV8N256P9Q |
| E16.7 | MERGE INTO | feature | p1 | wi_R7KDRXRBEPFA |

- **E16.4** Upstream: src/execution/operator/persistent/physical_update.cpp, src/execution/physical_plan/plan_update.cpp. Loup: source/execution/operator/persistent/physical_update.loup. In-place updates through storage (update segments, E13), updates touching indexed columns done as delete plus insert, DEFAULT in SET, the error when one row is updated twice by an UPDATE ... FROM join, RETURNING. Depends on: E13, E15, E17. Tests: test/sql/update (35), test/sql/returning/returning_update.test. Done when: these pass unchanged.

- **E16.5** Upstream: src/execution/operator/persistent/physical_delete.cpp, src/execution/physical_plan/plan_delete.cpp. Loup: source/execution/operator/persistent/physical_delete.loup. Delete by row id (local and global storage), DELETE USING with duplicate matches deleting once, index entries removed, RETURNING fetching the deleted rows first, TRUNCATE as an unconditional delete. Depends on: E13, E15, E17. Tests: test/sql/delete (22), test/sql/returning/returning_delete.test, test/sql/returning/returning_delete_same_transaction.test. Done when: these pass unchanged.

- **E16.6** Each DML operator's source emits the affected rows, projected by the RETURNING list (binder in E07); large results stream through a ColumnDataCollection. Depends on: E16.1, E16.4, E16.5, E16.7. Tests: test/sql/returning (7), test/sql/merge/merge_into_returning.test, test/sql/upsert/upsert_returning.test. Done when: these pass unchanged.

- **E16.7** Upstream: src/execution/operator/persistent/physical_merge_into.cpp, src/execution/physical_plan/plan_merge_into.cpp. Loup: source/execution/operator/persistent/physical_merge_into.loup. Actions per WHEN MATCHED / NOT MATCHED [BY SOURCE | BY TARGET] with conditions evaluated in order, routing rows to embedded insert, update and delete operators, the error when a target row matches more than one source row, INSERT * and UPDATE SET *, RETURNING with merge_action. The binder part is shared with E07. Depends on: E16.1, E16.4, E16.5, E07. Tests: test/sql/merge (22). Done when: test/sql/merge passes unchanged.

### E16.s3 · Constraints (2027-08-23 to 2027-09-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E16.8 | NOT NULL and CHECK constraints | feature | p1 | wi_RP4GGAB3TZCS |
| E16.9 | PRIMARY KEY and UNIQUE constraints | feature | p1 | wi_Y16D3ZSGS5V9 |
| E16.10 | FOREIGN KEY constraints | feature | p1 | wi_37WDWJB7N46V |

- **E16.8** Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/. Constraint objects (with E05) and their enforcement on append and update through the storage DataTable verification (E13): "NOT NULL constraint failed: t.c", CHECK errors naming the expression, CHECK only re-evaluated for updates touching its columns. Depends on: E05, E13. Tests: test/sql/constraints/test_not_null.test, test/sql/constraints/check, test/sql/constraints/test_constraint_with_updates.test. Done when: these pass unchanged.

- **E16.9** Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/unique_constraint.loup. Index-backed (E17): duplicates within one chunk, against transaction-local rows and against committed rows, conflicts across concurrent transactions, NULLs allowed in UNIQUE, the reference's "Duplicate key ... violates primary key constraint" texts. Depends on: E17, E15, E05. Tests: test/sql/constraints/primarykey, test/sql/constraints/unique. Done when: both directories pass unchanged.

- **E16.10** Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/foreign_key_constraint.loup. Append checks against the referenced key index, delete and update checks against referencing rows (including transaction-local ones), self-referencing and cross-schema keys, the restrictions on ALTER and DROP of referenced tables, eager constraint checking. Depends on: E16.9, E06, E05. Tests: test/sql/constraints/foreignkey (25). Done when: the directory passes unchanged.

### E16.s4 · Schema operators (2027-09-24 to 2027-10-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E16.11 | CREATE operators: table, schema, view, sequence, type, macro | feature | p1 | wi_XPRP2WH476GM |
| E16.12 | ALTER operator and ALTER info objects | feature | p1 | wi_WEZHR57RC7NK |
| E16.13 | DROP, ATTACH and DETACH operators | feature | p1 | wi_DXTNRE88J4NV |
| E16.14 | Sequences: CREATE/ALTER SEQUENCE, nextval and currval | feature | p1 | wi_QPWXYMEC6W18 |

- **E16.11** Upstream: src/execution/operator/schema/physical_create_table.cpp, src/execution/operator/schema/physical_create_schema.cpp, src/execution/operator/schema/physical_create_view.cpp, src/execution/operator/schema/physical_create_sequence.cpp, src/execution/operator/schema/physical_create_type.cpp, src/execution/operator/schema/physical_create_function.cpp, src/execution/physical_plan/plan_create.cpp, src/execution/physical_plan/plan_create_table.cpp. Loup: source/execution/operator/schema/. Thin operators over the catalog (E06): IF NOT EXISTS and OR REPLACE semantics, CREATE TYPE ... AS ENUM (SELECT ...) collecting distinct non-NULL strings in order as a sink, CTAS planned as insert or batch insert into the new table. Depends on: E06, E16.1, E16.2. Tests: test/sql/create (16), test/sql/catalog/test_if_not_exists.test, test/sql/catalog/view. Done when: test/sql/create passes unchanged.

- **E16.12** Upstream: src/execution/operator/schema/physical_alter.cpp. Loup: source/execution/operator/schema/physical_alter.loup. The AlterInfo family (rename, add/drop/alter column, set default, add primary key, set/drop not null, partitioned/sorted by, nested field changes) with Copy, ToString and serialization, executed through the catalog (E06) and table rewrites in storage (E13). Depends on: E05, E06, E13. Tests: test/sql/alter (107). Done when: test/sql/alter passes unchanged.

- **E16.13** Upstream: src/execution/operator/schema/physical_drop.cpp, src/execution/operator/schema/physical_attach.cpp, src/execution/operator/schema/physical_detach.cpp. Loup: source/execution/operator/schema/. DROP of every catalog entry kind (CASCADE through the dependency manager, DROP SECRET via E24), ATTACH with its options (TYPE, READ_ONLY, STORAGE_VERSION, ENCRYPTION_KEY, BLOCK_SIZE, IF NOT EXISTS, OR REPLACE) and DETACH, calling the database manager (E13, E24). Depends on: E06, E13, E24, E09. Tests: test/sql/catalog/drop_create_rollback.test, test/sql/attach. Done when: these pass unchanged (test/sql/attach with E13).

- **E16.14** Upstream: src/function/scalar/sequence/nextval.cpp. Loup: source/function/scalar/sequence/nextval.loup. Sequence state under a lock, cycle and bounds errors, usage logged to the WAL and replayed (byte-compatible), currval before nextval errors, nextval in defaults. Depends on: E06, E13, E18. Tests: test/sql/catalog/sequence. Done when: the directory passes unchanged.

### E16.s5 · Tests, sweeps and performance (2027-10-26 to 2027-11-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E16.15 | Unit tests for the conflict manager and DML sinks | task | p2 | wi_WVWDP7EEQ4GS |
| E16.16 | test/sql/insert, update, delete, returning and append pass unchanged | task | p1 | wi_XGP4X35EMXGT |
| E16.17 | test/sql/upsert, merge and constraints pass unchanged | task | p1 | wi_PDQKG5WAC8DR |
| E16.18 | Performance: bulk insert, update, upsert and delete within 2x of the reference | task | p2 | wi_WHC7RCYPQEGV |
| E16.19 | Native leak check of DML | task | p2 | wi_496FSSHTMRD4 |

- **E16.15** Loup: tests/unit/execution/conflict_manager_test.lpscr, tests/unit/execution/dml_test.lpscr. Conflict registration and lookup, distinctness checks, batch merge ordering, the batch memory manager's throttling. Depends on: E16.2, E16.3. Done when: the tests pass in interpreted and native modes.

- **E16.16** Tests: test/sql/insert (17), test/sql/update (35), test/sql/delete (22), test/sql/returning (7), test/sql/append (1). Done when: all 82 files pass unchanged.

- **E16.17** Depends on: E17. Tests: test/sql/upsert (46), test/sql/merge (22), test/sql/constraints (50). Done when: all 118 files pass unchanged.

- **E16.18** Depends on: E35. Tests: benchmark/micro/update, benchmark/ingestion, benchmark/micro/index/insert. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.

- **E16.19** Loup: tools/leakcheck (E35). Long loops of INSERT, UPDATE, DELETE, upsert and MERGE with commits and rollbacks, and parallel batch inserts cancelled midway. Depends on: E35. Done when: memory is flat over the run.

## E17 Indexes: ART and the index framework

2027-08-02 to 2028-01-28 · `wi_GF7W1MR070R7`

### E17.s1 · Design and node memory (2027-08-02 to 2027-09-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E17.1 | Design: ART node pointers and node layouts over fixed-size buffers in Loup | task | p1 | wi_2DA359Q8WDA0 |
| E17.2 | IndexPointer, FixedSizeAllocator and FixedSizeBuffer | feature | p1 | wi_RWGJWZW5WYAR |

- **E17.1** Upstream: src/include/duckdb/execution/index/art/node.hpp, src/include/duckdb/execution/index/fixed_size_allocator.hpp. Loup: source/execution/index/art/. An ART node is a 64-bit IndexPointer (type and gate bits in the metadata byte, buffer id, offset); node structs (Node4/16/48/256, Node7/15/256 leaves, prefixes) are reinterpreted bytes inside fixed-size buffer segments, and those bytes are written to disk as they are. Decide typed views over byte buffers in Loup (no reinterpret_cast), how ARTOperator's and ARTScanner's templates over node types become Loup code, and the lock discipline (IndexLock). Depends on: E13. Done when: the note is agreed and E17.2 and E17.4 are written on it.

- **E17.2** Upstream: src/include/duckdb/execution/index/index_pointer.hpp, src/execution/index/fixed_size_allocator.cpp, src/execution/index/fixed_size_buffer.cpp. Loup: source/execution/index/fixed_size_allocator.loup, source/execution/index/fixed_size_buffer.loup. Segment allocation with per-buffer bitmasks, buffers loaded lazily from their block pointers, partial-block serialization through the partial block manager (E13), vacuum candidates by fill ratio, in-memory size accounting. Byte layout identical to the reference. Depends on: E17.1, E13. Tests: test/sql/index/art/memory, test/sql/index/art/storage/test_art_mem_limit.test. Done when: these pass and buffers written by the reference read back identically.

### E17.s2 · Adaptive radix tree (2027-09-16 to 2027-10-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E17.3 | ART keys and the lookup, insert and delete operator | feature | p1 | wi_Z0RHS9ZFNTMG |
| E17.4 | ART inner nodes: Node4, Node16, Node48, Node256 and node dispatch | feature | p1 | wi_RTFW9E5VCABS |
| E17.5 | ART leaves and prefixes: inlined row ids, gate nodes, Node7/15/256 leaves | feature | p1 | wi_YHMBMCCB65JA |
| E17.6 | ART iterator and scanner: range scans and full scans | feature | p1 | wi_F1DDN56R2FWM |
| E17.7 | ART: insert, delete, search and constraint verification | feature | p1 | wi_MENYDG76JMCJ |
| E17.8 | ART bulk build and merge | feature | p1 | wi_6FWNZJ8F6QBH |
| E17.9 | ART serialization, deprecated-format writes and vacuum | feature | p1 | wi_8DMRHB3FDEFA |

- **E17.3** Upstream: src/execution/index/art/art_key.cpp, src/include/duckdb/execution/index/art/art_operator.hpp. Loup: source/execution/index/art/art_key.loup, source/execution/index/art/art_operator.loup. Order-preserving key encoding per type (big-endian with flipped sign bit, float and double mapping, strings with escaped zero bytes and a terminator, compound keys concatenated, row-id keys), and the templated Lookup, Insert and Delete walks with prefix splits and node growth/shrink. Depends on: E17.4, E17.5. Tests: test/sql/index/art/types, test/sql/index/art/multi_column. Done when: these pass unchanged and E17.16 ports test_art_keys.cpp.

- **E17.4** Upstream: src/execution/index/art/node.cpp, src/execution/index/art/base_node.cpp, src/execution/index/art/node48.cpp, src/execution/index/art/node256.cpp. Loup: source/execution/index/art/node.loup, source/execution/index/art/base_node.loup. Child insert and delete with grow (4 to 16 to 48 to 256) and shrink thresholds as upstream, GetChild/GetNextChild, Free, the verification and ToString used by tests. Depends on: E17.2. Tests: test/sql/index/art/nodes/test_art_node_4.test, test/sql/index/art/nodes/test_art_node_16.test, test/sql/index/art/nodes/test_art_node_48.test, test/sql/index/art/nodes/test_art_node_256.test. Done when: these pass unchanged.

- **E17.5** Upstream: src/execution/index/art/leaf.cpp, src/execution/index/art/base_leaf.cpp, src/execution/index/art/node256_leaf.cpp, src/execution/index/art/prefix.cpp, src/execution/index/art/prefix_handle.cpp, src/execution/index/art/const_prefix_handle.cpp. Loup: source/execution/index/art/leaf.loup, source/execution/index/art/prefix.loup. Single row ids inlined in the pointer, duplicates in a nested ART under a gate node with byte leaves, prefix segments of fixed capacity (prefix count from storage info), and the deprecated leaf format kept for v1.0 storage (TransformToDeprecated and back). Depends on: E17.4. Tests: test/sql/index/art/nodes/test_art_leaf_coverage.test, test/sql/index/art/nodes/test_art_nested_leaf_coverage.test, test/sql/index/art/nodes/test_art_prefixes.test_slow, test/sql/index/art/nodes/test_art_prefix_transform_deprecated.test_slow. Done when: test/sql/index/art/nodes passes unchanged.

- **E17.6** Upstream: src/execution/index/art/iterator.cpp, src/include/duckdb/execution/index/art/art_scanner.hpp. Loup: source/execution/index/art/iterator.loup, source/execution/index/art/art_scanner.loup. Iterator to the lower bound, Scan up to an upper bound with inclusive/exclusive ends and a max count, nested-leaf traversal; ARTScanner, the explicit-stack traversal used by vacuum, merge, serialization and verification. Depends on: E17.5. Tests: test/sql/index/art/scan/test_art_range_scan.test, test/sql/index/art/scan/test_art_negative_range_scan.test, test/sql/index/art/test_art_empty_close_range.test. Done when: these pass unchanged.

- **E17.7** Upstream: src/execution/index/art/art.cpp. Loup: source/execution/index/art/art.loup. ART construction, TryInitializeScan turning filter expressions into ranges, Search{Equal,Greater,Less,CloseRange}, Insert/Append with ConflictManager reporting, TryDelete, VerifyAppend/VerifyConstraint with the reference's messages for primary key, unique and foreign key violations, delta indexes for transaction-local changes. Serialization and vacuum in the same file are E17.9. Depends on: E17.3, E17.6, E16.s1. Tests: test/sql/index/art/insert_update_delete, test/sql/index/art/constraints. Done when: these pass unchanged.

- **E17.8** Upstream: src/execution/index/art/art_builder.cpp, src/execution/index/art/art_merger.cpp. Loup: source/execution/index/art/art_builder.loup, source/execution/index/art/art_merger.loup. Build an ART from sorted keys without per-key inserts, merge thread-local ARTs (buffer id offsets, prefix and leaf merges), InsertMerge and RemovalMerge used by delta indexes and CREATE INDEX. Depends on: E17.7. Tests: test/sql/index/art/nodes/test_art_sparse_merge.test, test/sql/index/art/create_drop/test_art_create_many_duplicates.test. Done when: these pass unchanged.

- **E17.9** Upstream: src/include/duckdb/execution/index/art/art.hpp. Loup: source/execution/index/art/art.loup. SerializeToDisk and SerializeToWAL with IndexStorageInfo, PrepareSerialize writing the deprecated leaf format for storage version 64 (v1.0.0), Deserialize and prefix-count detection, WritePartialBlocks, Vacuum moving segments out of sparse buffers. Byte-identical index blocks for storage versions 64-68. Depends on: E17.7, E17.2, E13. Tests: test/sql/index/art/storage, test/sql/index/art/vacuum. Done when: these pass unchanged and indexes written by the reference read back, and vice versa.

### E17.s3 · Index framework and operators (2027-10-31 to 2027-12-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E17.10 | Bound and unbound indexes, index types and the ART index type | feature | p1 | wi_8Y1DJP4GPJ5P |
| E17.11 | Table index lists: binding, lookup and constraint indexes per table | feature | p1 | wi_AV4CC741BF2X |
| E17.12 | Index-backed constraint checks and conflict reporting | feature | p1 | wi_SYKQ1EAKFJ3Q |
| E17.13 | CREATE INDEX operator and plan | feature | p1 | wi_83N67A902E4G |
| E17.14 | Index scans in the table scan function | feature | p1 | wi_QXM9DXXC494V |
| E17.15 | Index persistence, WAL replay and vacuum rebuild | feature | p1 | wi_1JWEEPNW6JAR |

- **E17.10** Upstream: src/execution/index/bound_index.cpp, src/execution/index/unbound_index.cpp, src/execution/index/index_type_set.cpp, src/execution/index/art/art_index.cpp, src/include/duckdb/execution/index/index_type.hpp, src/storage/index.cpp. Loup: source/execution/index/bound_index.loup, source/execution/index/unbound_index.loup. BoundIndex (locking, append, delete, verify, expression evaluation), UnboundIndex holding storage info and buffering replays (append/delete) until it is bound, the index type registry with ART as the built-in type and its create-plan callback, unknown index types kept unbound as the reference does. Depends on: E17.7, E06. Tests: test/sql/index/art/storage/test_art_buffered_replays_interleaved.test, test/sql/index/art/storage/test_art_buffered_replays_multi_col.test. Done when: these pass unchanged.

- **E17.11** Upstream: src/storage/table_index_list.cpp. Loup: source/storage/table_index_list.loup. Per-table index list: bind unbound indexes on first use, find foreign-key indexes, verify foreign keys, merge checkpoint and delta indexes, collect storage infos for serialization, name lookups for DROP INDEX. Depends on: E17.10, E13. Tests: test/sql/index/art/constraints/test_art_eager_constraint_checking.test, test/sql/index/art/storage/test_art_names.test. Done when: these pass unchanged.

- **E17.12** PRIMARY KEY, UNIQUE and FOREIGN KEY checks for E16 through the table index list: transaction-local delta indexes (deleted and appended keys in the same transaction), eager checking, the conflict manager's matches for upsert, and the reference's error texts. Depends on: E17.7, E17.11, E15. Tests: test/sql/index/art/constraints (26), test/sql/upsert/upsert_conflict_target_index.test. Done when: these pass unchanged.

- **E17.13** Upstream: src/execution/operator/schema/physical_create_index.cpp, src/execution/physical_plan/plan_create_index.cpp. Loup: source/execution/operator/schema/physical_create_index.loup, source/execution/physical_plan/plan_create_index.loup. Plan: projection of key expressions plus row id, ordering, dispatch to the index type; operator: thread-local ARTs from sorted keys merged at the end, duplicate detection for UNIQUE ("Data contains duplicates on indexed column(s)"), expression indexes, IF NOT EXISTS, index options. Depends on: E17.8, E17.10. Tests: test/sql/index/art/create_drop, test/sql/index/create_index_options.test, test/sql/create/create_index_on_issue_13643.test. Done when: these pass unchanged.

- **E17.14** The index-scan path of the seq_scan table function (table_scan.cpp, ported in E09): DuckIndexScanState, TryScanIndex turning equality, IN and range filters on an indexed column into ART lookups, the index_scan_percentage and index_scan_max_count thresholds, and fetching rows by id. Depends on: E17.7, E09.s6. Tests: test/sql/index/art/scan (14). Done when: the directory passes unchanged and EXPLAIN shows index scans where the reference does.

- **E17.15** Indexes checkpointed with their tables, CREATE INDEX and index changes replayed from the WAL (buffered replays for unbound indexes), indexes rebuilt by vacuum when requested. Depends on: E17.9, E17.10, E13. Tests: test/sql/index/art/storage (24), test/configs/vacuum_rebuild_indexes_force_storage.json, test/sql/transactions/revert_commit_index_corruption_drop_table.test. Done when: these pass unchanged.

### E17.s4 · Tests, sweep and performance (2027-12-15 to 2028-01-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E17.16 | Port test_art_index.cpp and test_art_keys.cpp as Loup unit tests | task | p2 | wi_A4XXPJBW7VPK |
| E17.17 | Unit tests for the fixed-size allocator and node layouts | task | p2 | wi_A1C1R6S83QE5 |
| E17.18 | test/sql/index passes unchanged | task | p1 | wi_3RXQZAAY04NY |
| E17.19 | Performance: index lookups, range scans, inserts and CREATE INDEX within 2x | task | p2 | wi_TD03JJBCPW57 |
| E17.20 | Native leak check of indexes | task | p2 | wi_FBX7RCZV66CF |

- **E17.16** Loup: tests/unit/execution/index/. The same assertions as the upstream C++ tests (key encoding order, node transitions, concurrent appends with lookups). Depends on: E17.3, E17.7. Tests: test/sql/index/test_art_index.cpp, test/sql/index/test_art_keys.cpp. Done when: the ported tests pass in interpreted and native modes.

- **E17.17** Loup: tests/unit/execution/index/fixed_size_allocator_test.lpscr. Allocation, free, vacuum and serialization round trips of buffers; byte images of each node type compared with images produced by the reference build. Depends on: E17.2, E17.4, E17.5. Done when: the tests pass in interpreted and native modes.

- **E17.18** Depends on: E13, E15, E16. Tests: test/sql/index (145: art 144, create_index_options.test). Done when: all 145 files pass unchanged.

- **E17.19** Depends on: E35. Tests: benchmark/micro/index. Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.

- **E17.20** Loup: tools/leakcheck (E35). Long loops of inserts, deletes and updates on indexed tables with checkpoints, vacuum and rollbacks, repeated CREATE and DROP INDEX. Depends on: E35. Done when: memory is flat over the run and in-memory index size returns to its baseline.

## E18 Scalar functions and casts

2027-05-03 to 2028-01-28 · `wi_FYHRW3JMSNK5`

### E18.s1 · Function framework, registry, binding and macros (2027-05-03 to 2027-06-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.1 | Loup design: scalar kernels, callbacks and FunctionData without C++ templates | task | p1 | wi_59Q6S9SJ900G |
| E18.2 | Function objects, function sets and function serialization | feature | p1 | wi_Q2T57JSH3JZT |
| E18.3 | Overload resolution, implicit cast costs and template types | feature | p1 | wi_Z8G06WTVWWZ9 |
| E18.4 | Built-in function registry and core_functions registration | feature | p1 | wi_MDHF5RQ6NGY1 |
| E18.5 | Generated function declaration lists (generated) | task | p1 | wi_2SF0AYCX8R35 |
| E18.6 | Scalar and table macros | feature | p1 | wi_BFM2FCH1NS9E |
| E18.7 | Unit tests for the function framework | task | p2 | wi_2MYRSEG89WQ7 |

- **E18.1** Upstream: src/include/duckdb/function/scalar_function.hpp, src/include/duckdb/function/function.hpp. Loup: docs/design/functions.md, source/function/kernel.loup. Decide how the C++ template kernels (UnaryExecutor/BinaryExecutor instantiated per physical type, GetScalarUnaryFunction<OP>(type)) become Loup code: one generic kernel per physical-type class over the E03 vector buffers, or generated per-type kernels; how bind, bind_extended, init_local_state, statistics, serialize and bind_lambda callbacks become function values; how virtual FunctionData (Equals, Copy) maps to a Loup interface; how result strings are written into a vector (StringVector::AddString / EmptyString + Finalize) and NULL handling (DEFAULT vs SPECIAL_HANDLING). Per-row paths must not return Result or Option (each heap-allocates natively): errors go through the CastParameters-style error slot or throw once per chunk. Depends on: E03, E04. Done when: reviewed, and the string length, abs and list_extract kernels are written on it and pass their tests.

- **E18.2** Upstream: src/function/function.cpp, src/function/scalar_function.cpp, src/function/function_set.cpp, src/include/duckdb/function/function_set.hpp, src/include/duckdb/function/function_serialization.hpp. Loup: source/function/function.loup, source/function/scalar_function.loup, source/function/function_set.loup. SimpleFunction, BaseScalarFunction, ScalarFunction with stability, null handling and errors flags; Function::CallToString (the text of every "No function matches" and candidate error); FunctionSerializer writes a function by name, arguments and bind data so plans and WAL entries round-trip; the CompressionFunction callback struct that E14's codecs implement. Depends on: E03, E05, E14. Tests: test/sql/function/generic/test_stats.test. Done when: unit tests for CallToString output and function equality pass.

- **E18.3** Upstream: src/include/duckdb/function/function_binder.hpp, src/include/duckdb/function/cast_rules.hpp. Loup: source/function/function_binder.loup. BindFunctionCost and varargs cost, ties raising the "Could not choose a best candidate function" error with the candidate list in upstream order, CastToFunctionArguments, collation propagation (PushCollations / PropagateCollations), template type inference and substitution (ResolveTemplateTypes, CheckTemplateTypesResolved), BindScalarFunction and BindAggregateFunction. The implicit cast cost table of cast_rules.cpp is SQL-visible through can_cast_implicitly and every overload choice, so it is ported number for number. Depends on: E07, E18.s2. Tests: test/sql/function/generic/can_cast_implicitly.test, test/sql/function/generic/test_least_greatest.test, test/sql/function/numeric/test_type_resolution.test, test/sql/types/null. Done when: those files pass and a unit table of ImplicitCast(from, to) for every type pair matches the reference.

- **E18.4** Upstream: src/function/built_in_functions.cpp, src/function/register_function_list.cpp, src/include/duckdb/function/register_function_list_helper.hpp, src/function/function_list.cpp, src/include/duckdb/function/function_list.hpp, src/include/duckdb/function/built_in_functions.hpp, extension/core_functions/function_list.cpp, extension/core_functions/core_functions_extension.cpp, extension/core_functions/include/core_functions/function_list.hpp, extension/core_functions/include/core_functions_extension.hpp. Loup: source/function/built_in_functions.loup, source/extension/core_functions/function_list.loup. BuiltinFunctions::Initialize order (table scan, SQLite, read, table, arrow, pragma, copy functions, then the nocase/noaccent/nfc collations), StaticFunctionDefinition lists with alias_of, descriptions, examples and categories (all shown by duckdb_functions()), and the extension-overload placeholders. core_functions is statically linked (D7): it registers at database start and `LOAD core_functions` is a no-op. Depends on: E06, E24. Tests: test/sql/table_function/duckdb_functions.test_slow. Done when: the set of (name, type, parameters, return type, alias_of) rows of duckdb_functions() equals the reference dump.

- **E18.5** Upstream: src/include/duckdb/function/scalar/*_functions.hpp, src/include/duckdb/function/aggregate/distributive_functions.hpp, extension/core_functions/include/core_functions/scalar/*_functions.hpp, extension/core_functions/include/core_functions/aggregate/*_functions.hpp, src/function/scalar/*/functions.json, src/function/aggregate/distributive/functions.json, extension/core_functions/scalar/*/functions.json, extension/core_functions/aggregate/*/functions.json. Loup: source/function/generated/, source/extension/core_functions/generated/. Generated, not hand-written: run E00's port of scripts/generate_functions.py over the 33 functions.json files to emit the Loup declarations (name, parameters, description, example, categories, aliases) and the two static function lists, in upstream order. Depends on: E00. Done when: regeneration is deterministic, checked in CI, and the emitted names and aliases equal the reference duckdb_functions() list.

- **E18.6** Upstream: src/function/macro_function.cpp, src/function/scalar_macro_function.cpp, src/function/table_macro_function.cpp, src/include/duckdb/function/macro_function.hpp. Loup: source/function/macro_function.loup. Macro overloads by parameter count and default parameters, BindMacroFunction argument matching and its error texts, typed macro parameters, the dummy binding used by lambdas, ToSQL (what duckdb_functions() and EXPORT DATABASE print), and serialization of positional parameters across storage versions. Depends on: E05, E06, E07. Tests: test/sql/catalog/function. Done when: test/sql/catalog/function (32) passes unchanged.

- **E18.7** Loup: tests/unit/function/. Unit tests where sqllogictest does not reach: cost of each overload candidate for a fixed set of calls, template type resolution, CallToString for varargs and named parameters, FunctionData Equals/Copy for every bind data type, and function serialization round trips. Depends on: E18.2, E18.3. Done when: `loup test tests/unit/function` passes in CI.

### E18.s2 · Casts (2027-06-05 to 2027-07-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.8 | Loup design: cast dispatch, cast state and cast errors | task | p1 | wi_A9Z4BGRTG9EJ |
| E18.9 | Cast function set, default dispatch and simple casts | feature | p1 | wi_AKAE73QNA8FF |
| E18.10 | Numeric, DECIMAL and BIGNUM casts | feature | p1 | wi_90BJMAQNW3K7 |
| E18.11 | VARCHAR to scalar and nested types | feature | p1 | wi_HNYY1N41WK48 |
| E18.12 | Date, time and ENUM casts | feature | p1 | wi_5CWHPM85HB2X |
| E18.13 | LIST, ARRAY, STRUCT and MAP casts | feature | p1 | wi_WZWSEAAGDDPY |
| E18.14 | UNION casts | feature | p2 | wi_X5HBYGPA7V72 |
| E18.15 | Casts into VARIANT | feature | p2 | wi_HYJ201HADCPR |
| E18.16 | Casts out of VARIANT and VARIANT to and from JSON | feature | p2 | wi_GEPBAHCBPTC5 |
| E18.17 | If ask A7 is declined: VARIANT and JSON casts on the E22 fallback JSON library | task | p3 | wi_4KTJR26W1YD5 |
| E18.18 | Cast suite and cast performance | task | p1 | wi_522KPXV6BR6F |

- **E18.8** Upstream: src/include/duckdb/function/cast/default_casts.hpp, src/include/duckdb/function/cast/cast_function_set.hpp. Loup: docs/design/casts.md. How BoundCastInfo (function, cast data, local-state init) and CastParameters (strict, error_message, nullify_parent, cast source location) map to Loup; TRY_CAST and implicit casts share one kernel with an error slot instead of a per-row Result; how the conversion error text and its query location reach the client. Depends on: E04, E18.1. Done when: reviewed and E18.9 is written on it.

- **E18.9** Upstream: src/function/cast/cast_function_set.cpp, src/function/cast/default_casts.cpp, src/include/duckdb/function/cast/bound_cast_data.hpp, src/function/cast/type_cast.cpp, src/function/cast/pointer_cast.cpp, src/function/cast/blob_cast.cpp, src/function/cast/bit_cast.cpp, src/function/cast/uuid_casts.cpp. Loup: source/function/cast/. GetDefaultCastFunction per source type, user-registered casts with relaxed type matching (MapCastInfo), ImplicitCastCost, TRY_CAST and TRY(), NULL-type and aggregate-state casts, BLOB, BIT and UUID to and from VARCHAR. Depends on: E04, E18.8. Tests: test/sql/cast/test_try_cast.test, test/sql/cast/cast_error_location.test, test/sql/cast/dot_function_missing_error.test, test/sql/cast/test_string_binary_cast.test, test/sql/cast/test_bit_cast.test, test/sql/cast/test_boolean_cast.test, test/sql/cast/boolean_autocast.test, test/sql/types/uuid, test/sql/types/blob, test/sql/types/bit. Done when: those files pass unchanged.

- **E18.10** Upstream: src/function/cast/numeric_casts.cpp, src/function/cast/decimal_cast.cpp, src/function/cast/bignum_casts.cpp. Loup: source/function/cast/numeric_casts.loup, source/function/cast/decimal_cast.loup, source/function/cast/bignum_casts.loup. Integer, float and DECIMAL widths among each other with rounding (half away from zero for DECIMAL scale-down), overflow messages with the value and both types, DECIMAL to VARCHAR with trailing zeros kept, BIGNUM to and from every numeric type and VARCHAR. Depends on: E03, E04, E32. Tests: test/sql/cast/decimal_cast.test, test/sql/cast/decimal_float_cast.test, test/sql/cast/decimal_integer_cast.test, test/sql/cast/double_float_cast.test, test/sql/cast/float_decimal_cast.test, test/sql/cast/float_integer_cast.test, test/sql/cast/test_exponent_in_cast.test, test/sql/cast/string_to_integer_decimal_cast.test, test/sql/cast/string_to_integer_exponent_cast.test, test/sql/types/decimal, test/sql/types/bignum, test/sql/types/hugeint, test/sql/types/uhugeint, test/sql/types/float, test/sql/types/numeric, test/sql/types/unsigned. Done when: those files pass unchanged.

- **E18.11** Upstream: src/function/cast/string_cast.cpp, src/function/cast/vector_cast_helpers.cpp, src/include/duckdb/function/cast/vector_cast_helpers.hpp. Loup: source/function/cast/string_cast.loup, source/function/cast/vector_cast_helpers.loup. The string-literal grammar for LIST, STRUCT, MAP and ARRAY: brackets and braces, quoting and backslash escapes, NULL vs 'NULL', whitespace trimming, unnamed structs, nested levels, and error texts for malformed input; VARCHAR to every numeric, temporal and ENUM type through the E04 cast operators. Depends on: E04, E18.9. Tests: test/sql/cast/string_to_list_cast.test, test/sql/cast/string_to_list_escapes.test, test/sql/cast/string_to_list_roundtrip.test, test/sql/cast/string_to_map_cast.test_slow, test/sql/cast/string_to_map_escapes.test, test/sql/cast/string_to_nested_types_cast.test_slow, test/sql/cast/string_to_struct_cast.test, test/sql/cast/string_to_struct_escapes.test, test/sql/cast/string_to_struct_roundtrip.test, test/sql/cast/string_to_unnamed_struct.test, test/sql/cast/test_string_cast.test, test/sql/types/string. Done when: those files pass unchanged.

- **E18.12** Upstream: src/function/cast/time_casts.cpp, src/function/cast/enum_casts.cpp. Loup: source/function/cast/time_casts.loup, source/function/cast/enum_casts.loup. DATE, TIME, TIME_NS, TIMETZ, TIMESTAMP_S/MS/NS, TIMESTAMP and TIMESTAMPTZ (UTC only without ICU) among each other and to VARCHAR, infinity handling, ENUM to VARCHAR and to other ENUMs (values missing in the target are errors, or NULL under TRY_CAST). Depends on: E03, E04. Tests: test/sql/cast/timestamp_casts.test, test/sql/cast/timestamp_date_cast.test, test/sql/types/date, test/sql/types/time, test/sql/types/timestamp, test/sql/types/interval, test/sql/types/enum. Done when: those files pass unchanged.

- **E18.13** Upstream: src/function/cast/list_casts.cpp, src/function/cast/array_casts.cpp, src/function/cast/struct_cast.cpp, src/function/cast/map_cast.cpp, src/function/cast/nested_to_varchar_cast.cpp, src/include/duckdb/function/cast/nested_to_varchar_cast.hpp. Loup: source/function/cast/. Child casts bound recursively; STRUCT casts by name with the unnamed-struct and missing-field rules; LIST to ARRAY size checks; STRUCT to MAP; nested values to VARCHAR with quoting of strings that need it (the text the shell prints). Depends on: E18.11. Tests: test/sql/cast/struct_to_map.test, test/sql/types/list, test/sql/types/struct, test/sql/types/map, test/sql/types/nested. Done when: those files pass unchanged.

- **E18.14** Upstream: src/function/cast/union_casts.cpp, src/function/cast/union/from_struct.cpp. Loup: source/function/cast/union_casts.loup. Member-to-union casts with the unique-member rule, union-to-union by tag name, STRUCT to UNION, and the ambiguity errors. Depends on: E18.13. Tests: test/sql/types/union. Done when: test/sql/types/union passes unchanged.

- **E18.15** Upstream: src/function/cast/variant/to_variant.cpp, src/include/duckdb/function/cast/variant/to_variant_fwd.hpp, src/include/duckdb/function/cast/variant/primitive_to_variant.hpp, src/include/duckdb/function/cast/variant/array_to_variant.hpp, src/include/duckdb/function/cast/variant/list_to_variant.hpp, src/include/duckdb/function/cast/variant/struct_to_variant.hpp, src/include/duckdb/function/cast/variant/union_to_variant.hpp, src/include/duckdb/function/cast/variant/variant_to_variant.hpp. Loup: source/function/cast/variant/. Every type to VARIANT: the keys, children and values dictionaries and the binary value encoding exactly as v1.5.6 lays them out, because VARIANT columns are stored on disk and in Parquet. Depends on: E03. Tests: test/sql/types/variant. Done when: test/sql/types/variant passes and variant bytes equal the reference for a seeded value set.

- **E18.16** Upstream: src/function/cast/variant/from_variant.cpp, src/function/cast/variant/to_json.cpp, src/include/duckdb/function/cast/variant/json_to_variant.hpp. Loup: source/function/cast/variant/. VARIANT to every type with TRY semantics, VARIANT to JSON text and JSON to VARIANT. Upstream uses yyjson; here the runtime's JSON library (depends on ask A2, through E22). Depends on: E18.15, E22. Tests: test/sql/function/variant/variant_extract_try_cast.test, test/sql/types/variant. Done when: those files pass unchanged.

- **E18.17** Loup: source/function/cast/variant/. Point E18.16's JSON reading and writing at the source/lib JSON reader and writer E22 writes when ask A7 is declined; number text and escaping must stay byte-identical. Depends on: E22. Done when: E18.16 passes on the fallback library.

- **E18.18** Tests: test/sql/cast. Done when: test/sql/cast (30 files) passes unchanged, and benchmark/micro/cast/*.benchmark (31) run by tools/bench (E35) are within 2x of the reference DuckDB v1.5.6 build on the same machine and thread count.

### E18.s3 · Operators and math (2027-07-09 to 2027-08-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.19 | Addition, subtraction and multiplication kernels | feature | p1 | wi_ZTB162NKTCCK |
| E18.20 | Arithmetic operator binding: +, -, *, /, //, % | feature | p1 | wi_T98ZTBAGH2MR |
| E18.21 | Bitwise operators and BIT functions | feature | p1 | wi_FPRY5P7M9CDE |
| E18.22 | Math functions I: rounding, sign and integer functions (numeric.cpp) | feature | p1 | wi_W43QJ734J32S |
| E18.23 | Math functions II: transcendental and floating-point functions | feature | p1 | wi_3EXVRPG2ZBAH |
| E18.24 | libm with glibc-identical results, from the runtime (ask A5) | task | p1 | wi_ZCE0WHWTWXCD |
| E18.25 | Operator and numeric suites | task | p1 | wi_J40MFD9XY5RX |
| E18.65 | If ask A5 is declined: the pure-Loup libm in source/lib/libm | task | p3 | wi_57PWNK9Q8HED |

- **E18.19** Upstream: src/function/scalar/operator/add.cpp, src/function/scalar/operator/subtract.cpp, src/function/scalar/operator/multiply.cpp. Loup: source/function/scalar/operator/. Checked integer and hugeint arithmetic with the exact "Overflow in addition of INT32 (2147483647 + 1)!" texts, DECIMAL(38) overflow, DATE + INTEGER, DATE/TIME/TIMESTAMP +/- INTERVAL, interval arithmetic, and the unchecked variants chosen when statistics prove no overflow. Depends on: E03, E04. Tests: test/sql/function/operator/test_arithmetic.test, test/sql/function/operator/test_date_arithmetic.test, test/sql/overflow. Done when: those pass unchanged.

- **E18.20** Upstream: src/function/scalar/operator/arithmetic.cpp, src/include/duckdb/function/scalar/operators.hpp. Loup: source/function/scalar/operator/arithmetic.loup. Overload sets per type, DECIMAL result width and scale rules, statistics propagation that picks the overflow-free kernel, float vs integer division and the integer_division setting, division by zero giving NULL, modulo sign rules, the integer division overflow (INT_MIN // -1), and arithmetic aliases (add, subtract, multiply, divide, mod). Depends on: E18.19, E14. Tests: test/sql/function/operator/test_arithmetic_sqllogic.test, test/sql/function/operator/test_division_overflow.test, test/sql/function/numeric/test_mod.test, test/sql/function/numeric/decimal_mod.test, test/sql/function/numeric/test_fdiv_fmod.test, test/sql/function/numeric/test_arithmetic_aliases.test, test/sql/settings/integer_division_setting.test. Done when: those pass unchanged.

- **E18.21** Upstream: extension/core_functions/scalar/operators/bitwise.cpp, extension/core_functions/scalar/bit/bitstring.cpp. Loup: source/extension/core_functions/scalar/operators/bitwise.loup, source/extension/core_functions/scalar/bit/bitstring.loup. &, |, xor, ~, <<, >> on all integer widths and BIT strings (shift out-of-range errors, unequal BIT lengths), get_bit, set_bit, bit_position, bitstring. Depends on: E03. Tests: test/sql/function/operator/test_bitwise_ops.test, test/sql/function/operator/test_bitwise_ops_types.test, test/sql/types/bit. Done when: those pass unchanged.

- **E18.22** Upstream: extension/core_functions/scalar/math/numeric.cpp. Loup: source/extension/core_functions/scalar/math/numeric.loup. This one upstream file is 1,746 lines, split by content: this item ports abs/@ (with statistics propagation), sign, signbit, ceil/ceiling, floor, round, round_even, trunc (all with the DECIMAL variants that change scale), even, factorial/!, gcd, lcm, bit_count, isnan, isinf, isfinite (also on DATE and TIMESTAMP), nextafter. Depends on: E03, E04. Tests: test/sql/function/numeric/abs.test, test/sql/function/numeric/test_floor_ceil.test, test/sql/function/numeric/test_round.test, test/sql/function/numeric/test_round_even.test, test/sql/function/numeric/test_round_integers.test, test/sql/function/numeric/test_trunc.test, test/sql/function/numeric/test_trunc_precision.test, test/sql/function/numeric/test_even.test, test/sql/function/numeric/test_factorial.test, test/sql/function/numeric/test_gcd_lcm.test, test/sql/function/numeric/test_bit_count.test, test/sql/function/numeric/test_is_nan.test, test/sql/function/numeric/test_sign_bit.test, test/sql/function/numeric/test_nextafter.test, test/sql/function/numeric/test_unary.test. Done when: those pass unchanged.

- **E18.23** Upstream: the second half of numeric.cpp, the core_functions math file E18.22 carries (its lines are counted there). Loup: source/extension/core_functions/scalar/math/numeric.loup. sin, cos, tan, cot, asin, acos, atan, atan2, sinh, cosh, tanh, asinh, acosh, atanh, exp, ln, log, log2, log10, pow/power/**/^, sqrt, cbrt, gamma, lgamma, degrees, radians, pi: domain errors ("cannot take logarithm of zero", out-of-range input to asin) exactly as upstream, NaN and infinity results, all on the E18.24 libm so printed doubles match. Depends on: E18.24, E32. Tests: test/sql/function/numeric/test_trigo.test, test/sql/function/numeric/test_pow.test, test/sql/function/numeric/test_gamma.test, test/sql/function/numeric/test_invalid_math.test, test/sql/function/numeric/test_pg_math.test, test/sql/function/numeric/test_geomean.test. Done when: those pass unchanged.

- **E18.24** Loup: source/lib/libm/ (adapter). DuckDB calls the C math library (std::sin, std::exp, std::lgamma, std::pow, ...); the reference build links glibc, and tests print doubles, so results must be glibc's bits. Loup's core.math on the libOS lane is not glibc-accurate. Decided 2026-12-19: ask Loup for a glibc-identical libm in the runtime (A5, E00.48); until it lands, source/lib/libm is a thin adapter that callers use, so the switch is local. What DuckDB needs: the functions of E18.23 plus nextafter, log2, cot, tgamma and lgamma sign rules, fmod, ldexp and nearbyint. Also used by E19 (stddev, kurtosis, regression), E14 (ALP) and E32. Depends on ask A5. Done when: a differential test over 10^6 seeded arguments per function matches the reference build bit for bit (known glibc non-correctly-rounded cases listed), interpreted and native.

- **E18.25** Tests: test/sql/function/operator, test/sql/function/numeric. Done when: test/sql/function/operator (9 files) and test/sql/function/numeric (28) pass unchanged, and benchmark/micro/arithmetic/multiplications.benchmark is within 2x of the reference.

- **E18.65** Loup: source/lib/libm/. If ask A5 is declined: reuse the pure-Loup libm of the sibling loup-postgresql project (source/port/libm*.loup: exact, glibc-algorithm and CORE-MATH correctly rounded functions) behind the E18.24 adapter, adding what DuckDB needs beyond it. Depends on: E18.24. Done when: the E18.24 differential test passes on it, interpreted and native.

### E18.s4 · Strings, LIKE, regex and hashing (2027-08-12 to 2027-09-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.26 | Case conversion, length and string predicates | feature | p1 | wi_QYW1PK7F4PBA |
| E18.27 | Concatenation and splitting | feature | p1 | wi_VWGNCHY0CACQ |
| E18.28 | Substring, left/right, reverse, repeat, padding and trimming | feature | p1 | wi_AHKTQZP7X2AT |
| E18.29 | replace, translate, code points, bar, to_base and hex/bin | feature | p1 | wi_070XTM13TRPH |
| E18.30 | String similarity functions (replaces third_party/jaro_winkler) | feature | p2 | wi_R8M6MF5XKK5T |
| E18.31 | URL, path and byte-size functions | feature | p2 | wi_49TDDS841QRQ |
| E18.32 | printf and format | feature | p1 | wi_8ZFCCQ73C4YA |
| E18.33 | LIKE, ILIKE, GLOB and SIMILAR TO | feature | p1 | wi_3YCJSSRXGGG7 |
| E18.34 | Regular expression functions | feature | p1 | wi_PYKBBJW4ZGGV |
| E18.35 | Unicode normalization functions and the built-in collations | feature | p1 | wi_HEDZGGGAZTSE |
| E18.36 | Hash and digest functions | feature | p1 | wi_PWETXHHX753C |
| E18.37 | String suite and string performance | task | p1 | wi_WEF51S9MXV2S |

- **E18.26** Upstream: src/function/scalar/string/caseconvert.cpp, src/function/scalar/string/length.cpp, src/function/scalar/string/contains.cpp, src/function/scalar/string/prefix.cpp, src/function/scalar/string/suffix.cpp, extension/core_functions/scalar/string/starts_with.cpp, extension/core_functions/scalar/string/instr.cpp, src/include/duckdb/function/scalar/string_common.hpp. Loup: source/function/scalar/string/, source/extension/core_functions/scalar/string/. upper/ucase, lower/lcase (ASCII fast path, Unicode case mapping from E30), length/len/char_length/character_length (code points), strlen, octet_length, bit_length, length_grapheme, array_length, contains (on strings, lists and maps), prefix, suffix/ends_with, starts_with/^@, instr/strpos/position (character positions, not bytes). Strings may contain NUL bytes. Depends on: E03, E30. Tests: test/sql/function/string/test_caseconvert.test, test/sql/function/string/test_length.test, test/sql/function/string/test_bit_length.test, test/sql/function/string/test_contains.test, test/sql/function/string/test_contains_utf8.test, test/sql/function/string/test_prefix.test, test/sql/function/string/test_suffix.test, test/sql/function/string/test_starts_with_function.test, test/sql/function/string/test_starts_with_function_utf8.test, test/sql/function/string/test_starts_with_operator.test, test/sql/function/string/test_starts_with_operator_utf8.test, test/sql/function/string/test_instr.test, test/sql/function/string/test_instr_utf8.test, test/sql/function/string/null_byte.test, test/sql/function/list/array_length.test, test/sql/function/array/array_length.test. Done when: those pass unchanged.

- **E18.27** Upstream: src/function/scalar/string/concat.cpp, src/function/scalar/string/concat_ws.cpp, src/function/scalar/string/string_split.cpp. Loup: source/function/scalar/string/. concat (NULLs skipped), || (NULL-propagating; also on BLOB and lists), list_concat/list_cat/array_concat/array_cat, concat_ws (NULL separator gives NULL), string_split/str_split/string_to_array/split (empty separator splits into characters), string_split_regex/regexp_split_to_array (through E28). Depends on: E03, E28. Tests: test/sql/function/string/test_concat.test, test/sql/function/string/test_concat_binding.test, test/sql/function/string/test_concat_function.test, test/sql/function/string/test_concat_ws.test, test/sql/function/string/test_string_split.test, test/sql/function/string/test_string_split_large.test_slow, test/sql/function/string/test_split_part.test, test/sql/function/list/list_concat.test, test/sql/function/blob/test_concat_blob.test. Done when: those pass unchanged.

- **E18.28** Upstream: src/function/scalar/string/substring.cpp, extension/core_functions/scalar/string/left_right.cpp, extension/core_functions/scalar/string/reverse.cpp, extension/core_functions/scalar/string/repeat.cpp, extension/core_functions/scalar/string/pad.cpp, extension/core_functions/scalar/string/trim.cpp. Loup: source/function/scalar/string/substring.loup, source/extension/core_functions/scalar/string/. substring/substr with negative and out-of-range offsets and the "Substring offset outside of supported range" errors, substring_grapheme, left, right, left_grapheme, right_grapheme, reverse (by grapheme cluster), repeat (strings, blobs and lists), lpad, rpad, trim, ltrim, rtrim with a character set. Depends on: E30. Tests: test/sql/function/string/test_substring.test, test/sql/function/string/test_substring_utf8.test, test/sql/function/string/test_left.test, test/sql/function/string/test_right.test, test/sql/function/string/test_reverse.test, test/sql/function/string/test_repeat.test, test/sql/function/list/repeat_list.test, test/sql/function/string/test_pad.test, test/sql/function/string/test_trim.test, test/sql/function/string/test_subscript.test. Done when: those pass unchanged.

- **E18.29** Upstream: extension/core_functions/scalar/string/replace.cpp, extension/core_functions/scalar/string/translate.cpp, extension/core_functions/scalar/string/ascii.cpp, extension/core_functions/scalar/string/chr.cpp, extension/core_functions/scalar/string/unicode.cpp, extension/core_functions/scalar/string/bar.cpp, extension/core_functions/scalar/string/to_base.cpp, extension/core_functions/scalar/string/hex.cpp. Loup: source/extension/core_functions/scalar/string/. replace, translate, ascii, chr (invalid code point error), unicode/ord, bar (the Unicode block characters and width rounding), to_base with padding, hex/to_hex, unhex/from_hex, bin/to_binary, unbin/from_binary on strings, blobs and every integer width incl. hugeint. Tests: test/sql/function/string/test_replace.test, test/sql/function/string/test_translate.test, test/sql/function/string/test_ascii.test, test/sql/function/string/test_unicode.test, test/sql/function/string/test_bar.test, test/sql/function/string/test_to_base.test, test/sql/function/string/hex.test. Done when: those pass unchanged.

- **E18.30** Upstream: extension/core_functions/scalar/string/levenshtein.cpp, extension/core_functions/scalar/string/damerau_levenshtein.cpp, extension/core_functions/scalar/string/hamming.cpp, extension/core_functions/scalar/string/jaccard.cpp, extension/core_functions/scalar/string/jaro_winkler.cpp, third_party/jaro_winkler/. Loup: source/extension/core_functions/scalar/string/, source/lib/jaro_winkler/. levenshtein/editdist3, damerau_levenshtein, hamming/mismatches (equal-length error), jaccard, jaro_similarity, jaro_winkler_similarity with the score_cutoff argument. The header-only jaro_winkler library is rewritten in Loup (its bit-parallel path is an optimisation; results must be identical doubles). Tests: test/sql/function/string/test_levenshtein.test, test/sql/function/string/test_damerau_levenshtein.test, test/sql/function/string/test_mismatches.test, test/sql/function/string/test_jaccard.test, test/sql/function/string/test_jaro_winkler.test. Done when: those pass unchanged.

- **E18.31** Upstream: extension/core_functions/scalar/string/url_encode.cpp, extension/core_functions/scalar/string/parse_path.cpp, extension/core_functions/scalar/string/format_bytes.cpp, extension/core_functions/scalar/string/parse_formatted_bytes.cpp. Loup: source/extension/core_functions/scalar/string/. url_encode, url_decode, parse_path, parse_dirname, parse_dirpath, parse_filename (separator options system/both_slash/forward_slash/backslash), format_bytes/formatReadableSize (KiB), formatReadableDecimalSize (kB), parse_formatted_bytes. Depends on: E32. Tests: test/sql/function/string/test_url_encode.test, test/sql/function/string/parse_path.test, test/sql/function/string/parse_path_windows.test, test/sql/function/string/format_bytes.test, test/sql/function/string/parse_formatted_bytes.test. Done when: those pass unchanged.

- **E18.32** Upstream: extension/core_functions/scalar/string/printf.cpp. Loup: source/extension/core_functions/scalar/string/printf.loup. Binding (every argument type cast to the type the format engine takes, nested values formatted as text) and the per-row call into the E32 fmt-style engine for format() and its printf-style engine for printf(); upstream's error texts for bad specifiers and argument counts. Depends on: E32. Tests: test/sql/function/string/test_printf.test, test/sql/function/string/test_format.test, test/sql/function/string/test_format_extensions.test. Done when: those pass unchanged.

- **E18.33** Upstream: src/function/scalar/string/like.cpp. Loup: source/function/scalar/string/like.loup. The LikeMatcher segment matcher for constant patterns, the generic matcher with ESCAPE (like_escape, not_like_escape, ilike_escape, not_ilike_escape, ~~, !~~, ~~*, !~~*, ~~~ for GLOB), the ASCII ILIKE fast path and Unicode case folding otherwise, "Like pattern must not end with escape character!" and the invalid-escape error. SIMILAR TO binds to regexp_full_match (E18.34). Depends on: E30, E18.34. Tests: test/sql/function/string/test_like.test, test/sql/function/string/test_like_escape.test, test/sql/function/string/test_ilike.test, test/sql/function/string/test_ilike_escape.test, test/sql/function/string/test_glob.test, test/sql/function/string/test_similar_to.test, test/sql/function/string/like_unicode.test, test/sql/function/string/test_issue_1812.test, test/sql/collate/collate_like.test. Done when: those pass unchanged.

- **E18.34** Upstream: src/function/scalar/string/regexp.cpp, src/function/scalar/string/regexp/regexp_extract_all.cpp, src/function/scalar/string/regexp/regexp_util.cpp, src/function/scalar/string/regexp_escape.cpp, src/include/duckdb/function/scalar/regexp.hpp. Loup: source/function/scalar/string/regexp.loup. regexp_matches, regexp_full_match, regexp_replace (g option), regexp_extract (group index 0-9 or a list of names giving a STRUCT), regexp_extract_all (also with names), regexp_escape; the options string ('c', 'i', 'l', 'm', 'n', 'p', 's', 'g') and its errors; constant patterns compiled at bind, others per row with a cache. Engine from E28. Depends on: E28. Tests: test/sql/function/string/regex_capture.test, test/sql/function/string/regex_escape.test, test/sql/function/string/regex_extract.test, test/sql/function/string/regex_extract_all.test, test/sql/function/string/regex_extract_all_struct.test, test/sql/function/string/regex_replace.test, test/sql/function/string/regex_search.test, test/sql/function/string/regex_filter_pushdown.test, test/sql/function/string/regexp_unicode_literal.test, test/sql/function/string/regexp_split_to_table.test. Done when: those pass unchanged.

- **E18.35** Upstream: src/function/scalar/string/nfc_normalize.cpp, src/function/scalar/string/strip_accents.cpp, src/include/duckdb/planner/collation_binding.hpp. Loup: source/function/scalar/string/. nfc_normalize and strip_accents (on E30), and the collations they back: nocase (lower), noaccent (strip_accents), nfc, combinable as NOCASE.NOACCENT, with default_collation; the binder side is E07, ICU collations are E31. Depends on: E07, E30. Tests: test/sql/function/string/strip_accents.test, test/sql/function/string/test_complex_unicode.test, test/sql/collate, test/sql/settings/setting_collation.test. Done when: test/sql/collate passes unchanged apart from the ICU files (with E31), and the two string files pass.

- **E18.36** Upstream: src/function/scalar/string/md5.cpp, src/function/scalar/string/sha1.cpp, src/function/scalar/string/sha256.cpp, extension/core_functions/scalar/generic/hash.cpp. Loup: source/function/scalar/string/, source/extension/core_functions/scalar/generic/hash.loup. md5, md5_number (UHUGEINT from the digest bytes in upstream byte order), sha1, sha256 on VARCHAR and BLOB, hash() of any number of arguments of any type with DuckDB's own bit-exact hash (E02). MD5 and SHA-1 come from E33 (not in Loup Lite), SHA-256 from loup.crypto.hash. Depends on: E02, E33. Tests: test/sql/function/string/md5.test, test/sql/function/string/sha1.test, test/sql/function/string/sha256.test, test/sql/function/generic/hash_func.test. Done when: those pass unchanged.

- **E18.37** Tests: test/sql/function/string. Done when: test/sql/function/string (76 files) passes unchanged, and benchmark/micro/string/*.benchmark (25) plus benchmark/micro/list/string_split*.benchmark are within 2x of the reference build.

### E18.s5 · Dates and times (2027-09-15 to 2027-10-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.38 | strftime/strptime format engine | feature | p1 | wi_5GP17921K2SE |
| E18.39 | strftime, strptime and try_strptime functions | feature | p1 | wi_0HEHKN0WB835 |
| E18.40 | date_part and the extract specifier functions | feature | p1 | wi_DJXNARW74P6T |
| E18.41 | date_part with a list of parts, and date_part statistics | feature | p1 | wi_HWSFMW7XG27Q |
| E18.42 | date_trunc and time_bucket | feature | p1 | wi_SFQSB5CYT8M0 |
| E18.43 | date_diff and date_sub | feature | p1 | wi_3FTFME3215QC |
| E18.44 | Date constructors, epoch conversions, intervals, age and current time | feature | p1 | wi_TKARCJPM7Q64 |
| E18.45 | Date and time suites and performance | task | p1 | wi_RSWYC3KCZBCZ |

- **E18.38** Upstream: src/function/scalar/strftime_format.cpp, src/include/duckdb/function/scalar/strftime_format.hpp. Loup: source/function/scalar/strftime_format.loup. One upstream file of 1,631 lines that cannot be split by path: StrTimeFormat specifier parsing (%a..%Z, %-d style unpadded forms, %f, %n, %g, %G ISO year, %j, %U/%W/%V weeks, %z/%Z), StrfTimeFormat length pre-computation and writing, and StrpTimeFormat parsing with strict and lenient modes and the "Could not parse string ... according to format specifier" error with the caret position. Also used by E21 (CSV dateformat) and E31 (ICU strftime). Depends on: E03. Tests: test/sql/function/date/test_strftime.test, test/sql/function/date/test_strftime_exhaustive.test, test/sql/function/timestamp/test_strptime.test. Done when: unit tests for every specifier both ways pass and those files pass unchanged.

- **E18.39** Upstream: src/function/scalar/date/strftime.cpp. Loup: source/function/scalar/date/strftime.loup. Bind-time format parsing for constant formats, a list of formats for strptime (first match wins), TIMESTAMP_NS results for %n, TIMESTAMPTZ results when %z/%Z appear, try_strptime giving NULL. Depends on: E18.38. Tests: test/sql/function/timestamp/test_strftime_timestamp.test, test/sql/function/timestamp/test_strftime_timestamp_ns.test, test/sql/function/timestamp/test_try_strptime.test. Done when: those pass unchanged, and benchmark/micro/cast/strftime.benchmark and strptime.benchmark are within 2x of the reference.

- **E18.40** Upstream: extension/core_functions/scalar/date/date_part.cpp. Loup: source/extension/core_functions/scalar/date/date_part.loup. One upstream file of 2,433 lines that cannot be split by path; this item ports the per-specifier kernels: year, month, day, dayofmonth, decade, century, millennium, quarter, dayofweek, isodow, dayofyear, week, weekofyear, weekday, isoyear, yearweek, era, julian, epoch, epoch_ms, epoch_us, epoch_ns, microsecond, millisecond, second, minute, hour, nanosecond, last_day, dayname, monthname, timezone, timezone_hour, timezone_minute, make_timestamp_ms, for DATE, TIMESTAMP(_NS), TIME(_NS), TIMETZ and INTERVAL, with infinite inputs giving NULL. Depends on: E03. Tests: test/sql/function/date/test_extract.test, test/sql/function/date/test_extract_year.test, test/sql/function/date/test_extract_month.test, test/sql/function/date/test_extract_edge_cases.test, test/sql/function/time/test_extract.test, test/sql/function/timetz/test_extract.test, test/sql/function/interval/test_extract.test, test/sql/function/timestamp/test_extract.test, test/sql/function/timestamp/test_extract_ms.test, test/sql/function/timestamp/epoch.test, test/sql/function/time/epoch.test. Done when: those pass unchanged.

- **E18.41** Upstream: StructDatePart and the statistics propagation in date_part.cpp, the file E18.40 carries. Loup: source/extension/core_functions/scalar/date/date_part.loup. date_part(['year', 'month', ...], ts) returning a STRUCT, part-name validation errors, datepart/extract binding by constant specifier, and statistics propagation (min/max of the part from the column zone map) that the optimizer uses for pruning. Depends on: E18.40, E14. Tests: test/sql/function/date/test_date_part.test, test/sql/function/date/date_part_stats.test, test/sql/function/time/test_date_part.test, test/sql/function/time/test_extract_stats.test, test/sql/function/timetz/test_date_part.test, test/sql/function/interval/test_date_part.test, test/sql/function/timestamp/test_date_part.test. Done when: those pass unchanged and benchmark/micro/date/extract_struct.benchmark is within 2x of the reference.

- **E18.42** Upstream: extension/core_functions/scalar/date/date_trunc.cpp, extension/core_functions/scalar/date/time_bucket.cpp. Loup: source/extension/core_functions/scalar/date/. date_trunc/datetrunc for every specifier on DATE, TIMESTAMP and INTERVAL (DATE results for constant date-level specifiers, statistics propagation); time_bucket with width, offset and origin, the default origin 2000-01-03, and month-based widths. Depends on: E18.40. Tests: test/sql/function/date/test_date_trunc.test, test/sql/function/date/date_trunc_4202.test, test/sql/function/date/date_trunc_stats.test, test/sql/function/interval/test_interval_trunc.test, test/sql/function/date/test_time_bucket_date.test, test/sql/function/timestamp/test_time_bucket_timestamp.test. Done when: those pass unchanged.

- **E18.43** Upstream: extension/core_functions/scalar/date/date_diff.cpp, extension/core_functions/scalar/date/date_sub.cpp. Loup: source/extension/core_functions/scalar/date/. date_diff/datediff counts boundaries crossed, date_sub/datesub counts full units elapsed, per specifier for DATE, TIME and TIMESTAMP, with overflow at extreme dates. Depends on: E18.40. Tests: test/sql/function/date/date_add.test, test/sql/function/date/date_diff_extreme_dates.test, test/sql/function/timestamp/date_diff.test_slow, test/sql/function/timestamp/date_sub.test_slow, test/sql/function/timestamp/test_date_diff_epoch.test. Done when: those pass unchanged.

- **E18.44** Upstream: extension/core_functions/scalar/date/make_date.cpp, extension/core_functions/scalar/date/epoch.cpp, extension/core_functions/scalar/date/to_interval.cpp, src/include/duckdb/function/to_interval.hpp, extension/core_functions/scalar/date/age.cpp, extension/core_functions/scalar/date/current.cpp. Loup: source/extension/core_functions/scalar/date/. make_date (also from a STRUCT), make_time, make_timestamp, make_timestamp_ns, to_timestamp, normalized_interval, timetz_byte_comparable, to_years ... to_microseconds with overflow errors, age, get_current_timestamp/now/transaction_timestamp (fixed per transaction). Depends on: E03, E15. Tests: test/sql/function/timestamp/make_date.test, test/sql/function/timestamp/age.test, test/sql/function/timestamp/current_timestamp.test, test/sql/function/timestamp/current_time.test, test/sql/function/timestamp/test_now.test, test/sql/function/timestamp/test_now_prepared.test, test/sql/function/interval/test_interval_muldiv.test, test/sql/function/timetz/timetz_group_by.test. Done when: those pass unchanged.

- **E18.45** Tests: test/sql/function/date, test/sql/function/time, test/sql/function/timetz, test/sql/function/interval, test/sql/function/timestamp. Done when: test/sql/function/date (14), time (4), timetz (4, the ICU cast file with E31), interval (4) and the 17 non-ICU files of test/sql/function/timestamp pass unchanged, and benchmark/micro/date/*.benchmark (non-ICU) and benchmark/micro/timestamp/*.benchmark are within 2x of the reference.

### E18.s6 · Lists, arrays and lambdas (2027-10-19 to 2027-11-21)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.46 | List element access and search | feature | p1 | wi_RV26D4TZ1S51 |
| E18.47 | List construction, slicing, flatten and range | feature | p1 | wi_4NN73Z6KY0WB |
| E18.48 | list_sort, list_distinct, list_aggregate and list_has_any/all | feature | p1 | wi_Q6YQ24BH56MJ |
| E18.49 | ARRAY functions and vector distances | feature | p2 | wi_F2JKHEBFPMZA |
| E18.50 | Lambda functions: list_transform, list_filter, list_reduce | feature | p1 | wi_01ZTET3Y720H |
| E18.51 | List suite and list performance | task | p1 | wi_KS48JMX0DE54 |

- **E18.46** Upstream: src/function/scalar/list/list_extract.cpp, src/function/scalar/list/contains_or_position.cpp, src/include/duckdb/function/scalar/list/contains_or_position.hpp, src/function/scalar/list/list_select.cpp, src/function/scalar/list/list_zip.cpp, src/function/scalar/list/list_resize.cpp, src/function/scalar/list/list_intersect.cpp, src/function/scalar/nested_functions.cpp, src/include/duckdb/function/scalar/nested_functions.hpp. Loup: source/function/scalar/list/. list_extract/list_element/array_extract (1-based, negative from the end, also on strings), list_contains/list_has/array_contains/array_has, list_position/list_indexof (NaN and NULL semantics), list_select, list_where, list_zip (truncate flag), list_resize, list_intersect. Depends on: E03, E04. Tests: test/sql/function/list/list_contains.test, test/sql/function/list/list_position.test, test/sql/function/list/list_position_nan.test, test/sql/function/list/list_select.test_slow, test/sql/function/list/list_where.test, test/sql/function/list/list_zip.test, test/sql/function/list/list_resize.test, test/sql/function/list/list_resize.test_slow, test/sql/function/list/list_resize_error.test, test/sql/function/list/list_resize_types.test_slow, test/sql/function/list/list_intersect.test, test/sql/function/string/test_array_extract.test, test/sql/function/nested/array_extract_unnamed_struct.test. Done when: those pass unchanged and benchmark/micro/list/list_extract*.benchmark are within 2x of the reference.

- **E18.47** Upstream: extension/core_functions/scalar/list/list_value.cpp, extension/core_functions/scalar/list/array_slice.cpp, extension/core_functions/scalar/list/flatten.cpp, extension/core_functions/scalar/list/range.cpp. Loup: source/extension/core_functions/scalar/list/. list_value/list_pack and [..] literals over every child type, unpivot_list, list_slice/array_slice with step and negative bounds (also on strings and blobs), flatten, range and generate_series returning lists (integer and timestamp, inclusive vs exclusive end, the "too many elements" error). Depends on: E03. Tests: test/sql/function/list/list_value_arrays.test, test/sql/function/list/list_value_nested_lists.test, test/sql/function/list/list_value_primitive.test_slow, test/sql/function/list/list_value_structs.test, test/sql/function/list/list_value.test_slow, test/sql/function/list/flatten.test, test/sql/function/list/generate_series.test, test/sql/function/list/generate_series_timestamp.test, test/sql/function/list/generate_subscripts.test, test/sql/function/string/test_string_slice.test, test/sql/function/string/test_string_array_slice.test, test/sql/function/blob/test_blob_array_slice.test. Done when: those pass unchanged and benchmark/micro/list/list_value*.benchmark are within 2x of the reference.

- **E18.48** Upstream: extension/core_functions/scalar/list/list_sort.cpp, extension/core_functions/scalar/list/list_aggregates.cpp, extension/core_functions/scalar/list/list_has_any_or_all.cpp. Loup: source/extension/core_functions/scalar/list/. list_sort/array_sort, list_reverse_sort, list_grade_up (on sort keys, with ASC/DESC and NULLS FIRST/LAST arguments and the default_order settings), list_aggregate/list_aggr/aggregate and the list_<aggregate> shorthands running any E19 aggregate over each list, list_distinct, list_unique, list_has_any/&&, list_has_all/@>/<@. Depends on: E04, E12, E19. Tests: test/sql/function/list/list_sort.test_slow, test/sql/function/list/list_sort_having.test, test/sql/function/list/list_sort_vector_types.test, test/sql/function/list/list_grade_up.test_slow, test/sql/function/list/list_reverse.test, test/sql/function/list/list_reverse.test_slow, test/sql/function/list/list_reverse_all_types.test_slow, test/sql/function/list/list_distinct.test, test/sql/function/list/list_unique.test, test/sql/function/list/list_has_any_and_has_all.test, test/sql/function/list/list_has_any_and_all.test_slow, test/sql/function/list/aggregates. Done when: those pass unchanged.

- **E18.49** Upstream: extension/core_functions/scalar/array/array_functions.cpp, extension/core_functions/scalar/array/array_value.cpp, extension/core_functions/scalar/list/list_distance.cpp, extension/core_functions/include/core_functions/array_kernels.hpp. Loup: source/extension/core_functions/scalar/array/, source/extension/core_functions/scalar/list/. array_value, array_cross_product, array_cosine_similarity, array_cosine_distance, array_distance, array_inner_product/array_dot_product, array_negative_inner_product, and the list_ variants with <=> and <-> operators; float and double kernels summed in upstream order so results are bit-identical. Depends on: E03, E18.24. Tests: test/sql/function/array, test/sql/function/list/list_distance.test, test/sql/function/list/list_cosine_similarity.test, test/sql/function/list/list_inner_product.test, test/sql/types/nested/array. Done when: test/sql/function/array (9) and those files pass unchanged.

- **E18.50** Upstream: extension/core_functions/lambda_functions.cpp, src/include/duckdb/function/lambda_functions.hpp, extension/core_functions/scalar/list/list_transform.cpp, extension/core_functions/scalar/list/list_filter.cpp, extension/core_functions/scalar/list/list_reduce.cpp. Loup: source/extension/core_functions/lambda_functions.loup. Executing a bound lambda expression over list children in slices of STANDARD_VECTOR_SIZE with captured columns, the index parameter, list comprehensions, reduce with and without an initial value ("Cannot perform list_reduce on an empty input list"), and the deprecated single-arrow syntax warnings. Depends on: E07, E09. Tests: test/sql/function/list/lambdas, test/sql/function/list/lambda_constant_null.test, test/sql/function/list/test_lambda_with_struct_aliases.test. Done when: test/sql/function/list/lambdas (incl. arrow/) passes unchanged, and benchmark/micro/lambdas are within 2x of the reference.

- **E18.51** Tests: test/sql/function/list. Done when: test/sql/function/list (114 files, the ICU generate_series file with E31) passes unchanged and benchmark/micro/list/*.benchmark are within 2x of the reference build.

### E18.s7 · Structs, maps, unions and other types (2027-11-22 to 2027-12-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.52 | STRUCT functions | feature | p1 | wi_9FR51SGCV1ZB |
| E18.53 | remap_struct | feature | p2 | wi_H0NVT1SBTP88 |
| E18.54 | MAP and UNION functions | feature | p1 | wi_1EC1F2H6RKSW |
| E18.55 | Blob encoding and ENUM functions | feature | p2 | wi_G4QQ8QFE682Z |
| E18.56 | random, setseed and UUID functions | feature | p1 | wi_GCC5R3H88Q2P |
| E18.57 | GEOMETRY functions and casts | feature | p2 | wi_V1Z93NB8GX5T |
| E18.58 | VARIANT functions and shredding | feature | p2 | wi_XB5NFTFNVJR3 |

- **E18.52** Upstream: src/function/scalar/struct/struct_extract.cpp, src/function/scalar/struct/struct_pack.cpp, src/function/scalar/struct/struct_concat.cpp, src/function/scalar/struct/struct_contains.cpp, src/include/duckdb/function/scalar/struct_utils.hpp, extension/core_functions/scalar/struct/struct_insert.cpp, extension/core_functions/scalar/struct/struct_keys.cpp, extension/core_functions/scalar/struct/struct_update.cpp, extension/core_functions/scalar/struct/struct_values.cpp. Loup: source/function/scalar/struct/, source/extension/core_functions/scalar/struct/. struct_extract (by name, case-insensitive, and by index), struct_extract_at, struct_pack and row (unnamed), struct_concat, struct_contains/struct_has, struct_position/struct_indexof, struct_insert, struct_update, struct_keys, struct_values; statistics propagation through struct_extract. Depends on: E03. Tests: test/sql/function/nested/test_struct_insert.test, test/sql/function/nested/test_struct_update.test, test/sql/function/nested/test_issue_5437.test, test/sql/types/struct. Done when: test/sql/function/nested (4) and test/sql/types/struct pass unchanged.

- **E18.53** Upstream: src/function/scalar/struct/remap_struct.cpp. Loup: source/function/scalar/struct/remap_struct.loup. remap_struct(input, target_type, mapping, defaults): recursive renaming, reordering, dropping and defaulting of STRUCT fields inside LISTs and MAPs, with its validation errors; the multi-file readers use it for schema evolution (E21, E23). Depends on: E18.52. Tests: test/sql/types/struct. Done when: unit tests covering every mapping case pass and the remap_struct cases in test/sql/types/struct pass unchanged.

- **E18.54** Upstream: extension/core_functions/scalar/map/map.cpp, extension/core_functions/scalar/map/map_concat.cpp, extension/core_functions/scalar/map/map_entries.cpp, extension/core_functions/scalar/map/map_extract.cpp, extension/core_functions/scalar/map/map_from_entries.cpp, extension/core_functions/scalar/map/map_keys_values.cpp, extension/core_functions/scalar/map/cardinality.cpp, extension/core_functions/scalar/map/switch.cpp, src/function/scalar/map/map_contains.cpp, extension/core_functions/scalar/union/union_extract.cpp, extension/core_functions/scalar/union/union_tag.cpp, extension/core_functions/scalar/union/union_value.cpp. Loup: source/extension/core_functions/scalar/map/, source/extension/core_functions/scalar/union/, source/function/scalar/map/. map (duplicate and NULL key errors), map_concat (last wins), map_entries, map_extract/element_at, map_extract_value, map_from_entries, map_keys, map_values, map_contains, cardinality, switch; union_extract, union_tag (an ENUM of the member names), union_value. Depends on: E03. Tests: test/sql/function/array/array_and_map.test, test/sql/types/map, test/sql/types/union. Done when: test/sql/types/map and test/sql/types/union pass unchanged, and benchmark/micro/map/*.benchmark are within 2x of the reference.

- **E18.55** Upstream: extension/core_functions/scalar/blob/base64.cpp, extension/core_functions/scalar/blob/encode.cpp, extension/core_functions/scalar/enum/enum_functions.cpp. Loup: source/extension/core_functions/scalar/blob/, source/extension/core_functions/scalar/enum/. to_base64/base64 and from_base64 (padding errors), encode and decode (invalid UTF-8 error), enum_first, enum_last, enum_code, enum_range, enum_range_boundary (bound on the type only). Tests: test/sql/function/blob/base64.test, test/sql/function/blob/encode.test, test/sql/function/enum. Done when: those pass unchanged.

- **E18.56** Upstream: extension/core_functions/scalar/random/random.cpp, extension/core_functions/scalar/random/setseed.cpp. Loup: source/extension/core_functions/scalar/random/. random (per-thread PCG state from E02), setseed (range check, then the same sequence as the reference), uuid/gen_random_uuid/uuidv4, uuidv7 (millisecond timestamp and monotonic counter bits), uuid_extract_version, uuid_extract_timestamp. Depends on: E02. Tests: test/sql/function/uuid, test/sql/function/numeric/test_random.test, test/sql/function/numeric/set_seed_for_sample.test. Done when: those pass unchanged and benchmark/micro/functions/random*.benchmark are within 2x of the reference.

- **E18.57** Upstream: src/function/scalar/geometry/geometry_functions.cpp, src/function/cast/geo_casts.cpp, src/include/duckdb/function/scalar/geometry_functions.hpp. Loup: source/function/scalar/geometry/, source/function/cast/geo_casts.loup. st_geomfromwkb, st_aswkb/st_asbinary, st_astext/st_aswkt, st_intersects_extent/&&, st_crs, st_setcrs, and GEOMETRY to and from WKB and WKT text (on the E03 geometry type, with CRS handling). Depends on: E03. Tests: test/sql/types/geo. Done when: test/sql/types/geo (28) passes unchanged.

- **E18.58** Upstream: src/function/scalar/variant/variant_extract.cpp, src/function/scalar/variant/variant_normalize.cpp, src/function/scalar/variant/variant_typeof.cpp, src/function/scalar/variant/variant_utils.cpp, src/include/duckdb/function/scalar/variant_utils.hpp, src/function/variant/variant_shredding.cpp, src/include/duckdb/function/variant/variant_shredding.hpp, src/include/duckdb/function/variant/variant_normalize.hpp, src/include/duckdb/function/variant/variant_value_convert.hpp. Loup: source/function/scalar/variant/, source/function/variant/. variant_extract by key and index paths, variant_typeof, variant_normalize (sorted keys, deduplicated dictionaries), and shredding into typed columns as storage and Parquet write it (layout byte-compatible). Depends on: E18.15. Tests: test/sql/function/variant/variant_extract.test, test/sql/function/variant/variant_typeof.test, test/sql/function/variant/variant_shredded_extract_nested.test, test/sql/types/variant. Done when: test/sql/function/variant (4) passes unchanged.

### E18.s8 · Generic and system functions, and the function suite (2027-12-26 to 2028-01-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E18.59 | Generic functions | feature | p1 | wi_V6CPKN2BV6MS |
| E18.60 | Session, transaction and logging functions | feature | p1 | wi_C52ATZG9DQ9K |
| E18.61 | equi_width_bins, sleep_ms and vector_type | feature | p2 | wi_VSH1X4MGYF3H |
| E18.62 | Function suite sweep | task | p1 | wi_D0PD6GSRV92T |
| E18.63 | Unit tests for function kernels | task | p2 | wi_183BEDDTQ7BS |
| E18.64 | Native leak check over the function suite | task | p2 | wi_THA3B0EENWH1 |

- **E18.59** Upstream: src/function/scalar/generic/constant_or_null.cpp, src/function/scalar/generic/error.cpp, src/include/duckdb/function/scalar/generic_common.hpp, extension/core_functions/scalar/generic/alias.cpp, extension/core_functions/scalar/generic/can_implicitly_cast.cpp, extension/core_functions/scalar/generic/cast_to_type.cpp, extension/core_functions/scalar/generic/current_setting.cpp, extension/core_functions/scalar/generic/least.cpp, extension/core_functions/scalar/generic/replace_type.cpp, extension/core_functions/scalar/generic/stats.cpp, extension/core_functions/scalar/generic/type_functions.cpp. Loup: source/function/scalar/generic/, source/extension/core_functions/scalar/generic/. constant_or_null, error (throws at execution, not at bind), alias, can_cast_implicitly, cast_to_type, replace_type, current_setting (did-you-mean error for unknown settings), least and greatest over every type incl. nested and ENUM (NULLs ignored), stats (the statistics text format of E14), typeof, get_type, make_type. Depends on: E14, E18.3, E24. Tests: test/sql/function/generic/constant_or_null.test, test/sql/function/generic/error.test, test/sql/function/generic/cast_to_type.test, test/sql/function/generic/replace_type.test, test/sql/function/generic/test_set.test, test/sql/function/generic/test_least_greatest.test, test/sql/function/generic/least_greatest_enum.test, test/sql/function/generic/least_greatest_types.test, test/sql/function/generic/test_stats.test, test/sql/types/test_typeof.test, test/sql/types/alias. Done when: those pass unchanged.

- **E18.60** Upstream: extension/core_functions/scalar/generic/system_functions.cpp, src/function/scalar/system/current_connection_id.cpp, src/function/scalar/system/current_query_id.cpp, src/function/scalar/system/current_transaction_id.cpp, src/function/scalar/system/write_log.cpp, src/function/scalar/system/parse_log_message.cpp, src/include/duckdb/function/scalar/system_functions.hpp, src/include/duckdb/function/scalar/sequence_utils.hpp. Loup: source/function/scalar/system/, source/extension/core_functions/scalar/generic/. current_query, current_schema, current_schemas, current_database, in_search_path, txid_current, version (the reference version string), current_connection_id, current_query_id, current_transaction_id, write_log (levels, scopes and the return-value pass-through), parse_duckdb_log_message; plus the NextvalBindData header that E16's nextval/currval bind with. Depends on: E15, E24. Tests: test/sql/function/generic/test_connection_count.test, test/sql/logging. Done when: those pass unchanged.

- **E18.61** Upstream: extension/core_functions/scalar/generic/binning.cpp, extension/core_functions/scalar/debug/sleep.cpp, extension/core_functions/scalar/debug/vector_type.cpp. Loup: source/extension/core_functions/scalar/generic/binning.loup, source/extension/core_functions/scalar/debug/. equi_width_bins with nice_rounding for integers, doubles and timestamps (bin boundaries must be bit-identical), sleep_ms (through the E01 clock), vector_type (the vector-type names FLAT, CONSTANT, DICTIONARY, SEQUENCE, FSST as the engine sees them). Depends on: E01, E03. Tests: test/sql/aggregate/aggregates/binning.test, test/sql/function/generic/test_sleep.test, test/sql/vector_types. Done when: those pass unchanged.

- **E18.62** Upstream: third_party/snowball/ (dropped: the Snowball stemmers are used only by the out-of-tree fts extension, out of scope by D1). Tests: test/sql/function/generic, test/sql/function/blob, test/sql/function/enum, test/sql/function/uuid, test/sql/function/nested, test/sql/function/array, test/sql/function/variant, test/sql/function/table. Done when: test/sql/function (361 files, less the 22 autocomplete files owned by E05 and the ICU files owned by E31) passes unchanged; the CASE, BETWEEN and IN files of test/sql/function/generic pass with E09.

- **E18.63** Loup: tests/unit/function/scalar/, tests/unit/function/cast/. Kernel tests the SQL suite does not reach directly: every kernel on flat, constant and dictionary inputs with selection vectors, VARCHAR with NUL bytes and invalid UTF-8, the string-to-nested cast state machine on malformed inputs, and the overflow boundary of every checked arithmetic kernel. Depends on: E18.1. Done when: `loup test tests/unit/function` passes in CI.

- **E18.64** Run test/sql/function and test/sql/cast natively under tools/leakcheck (E35): string kernels that allocate result strings, regex and LIKE matchers cached in local state, lambda execution state, and cast local states must free everything per query. Depends on: E35. Done when: zero leaks reported over both directories, and a 10,000-iteration loop of the string and list benchmarks keeps resident memory flat.

## E19 Aggregate functions

2027-07-05 to 2027-12-17 · `wi_RN8XQHWD7JM3`

### E19.s1 · Aggregate framework (2027-07-05 to 2027-07-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.1 | Loup design: aggregate states, callbacks and state memory | task | p1 | wi_ZSMRXRB3F40D |
| E19.2 | Aggregate function objects, state helpers and ORDER BY aggregates | feature | p1 | wi_NH6BRHS7E25Q |
| E19.3 | Aggregate state export: EXPORT_STATE, finalize and combine | feature | p2 | wi_805PNSZHZM3Z |

- **E19.1** Upstream: src/include/duckdb/function/aggregate_function.hpp. Loup: docs/design/aggregates.md. How AggregateFunction's callbacks (state_size, initialize, update, simple_update, combine, finalize, destructor, window, window_init, serialize, bind, statistics) and the C++ template helpers (UnaryAggregate<STATE, INPUT, RESULT, OP>, BinaryAggregate, and the AggregateExecutor that E04 ports) become Loup code; states are fixed-size byte blocks inside E10's hash-table rows, so a state that owns memory (strings, lists, quantile buffers, hash maps) needs an explicit destructor and the arena of AggregateInputData; IGNORE_NULLS vs special null handling, ORDER_DEPENDENT and DISTINCT_DEPENDENT flags; combine order across threads (which decides floating-point results). Depends on: E04, E10, E18.1. Done when: reviewed, and count, sum and string_agg are written on it and pass.

- **E19.2** Upstream: src/function/aggregate_function.cpp, src/include/duckdb/function/aggregate_state.hpp, src/include/duckdb/function/aggregate/distributive_function_utils.hpp, src/include/duckdb/function/aggregate/sort_key_helpers.hpp. Loup: source/function/aggregate_function.loup. AggregateFunction and its state helpers, sort-key based generic states, and the sorted-aggregate wrapper that buffers arguments, sorts per group and replays them into the inner aggregate for agg(x ORDER BY y), also in windows; collated ORDER BY. Depends on: E10, E12, E19.1. Tests: test/sql/aggregate/aggregates/test_order_by_aggregate.test, test/sql/aggregate/aggregates/test_ordered_aggregates.test, test/sql/aggregate/aggregates/test_first_last_any_ordered.test, test/sql/collate/collate_ordered_aggregate.test. Done when: those pass unchanged and benchmark/micro/aggregate/sorted_last.benchmark and ordered_first.benchmark are within 2x of the reference.

- **E19.3** Upstream: src/function/scalar/system/aggregate_export.cpp. Loup: source/function/scalar/system/aggregate_export.loup. AGGREGATE_STATE<name(args)> types, EXPORT_STATE in the binder, the finalize() and combine() scalar functions, and the state-to-BLOB cast; exported state bytes equal the reference for fixed-size states. Depends on: E07, E19.2. Tests: test/sql/aggregate/aggregates/test_state_export.test. Done when: that file passes unchanged.

### E19.s2 · Distributive aggregates (2027-08-01 to 2027-08-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.4 | count, count_star, first, last and any_value | feature | p1 | wi_EGE4WR7MFCVN |
| E19.5 | min, max and min/max(x, n) | feature | p1 | wi_77V1Z5H7DC07 |
| E19.6 | arg_min and arg_max family | feature | p1 | wi_3HKGPCC4MQ3R |
| E19.7 | sum, kahan_sum, count_if, sum_no_overflow and product | feature | p1 | wi_WJ8KXY2DNWT9 |
| E19.8 | bool_and/bool_or, bit_and/bit_or/bit_xor and bitstring_agg | feature | p2 | wi_BSJ138JSSG6M |
| E19.9 | list/array_agg and string_agg | feature | p1 | wi_Z5BQSFZNKA2D |

- **E19.4** Upstream: src/function/aggregate/distributive/count.cpp, src/function/aggregate/distributive/first_last_any.cpp. Loup: source/function/aggregate/distributive/. count(*) and count(x) with the statistics shortcut (a count over a NOT NULL column with no filter), count on every type; first/arbitrary, last and any_value (any_value skips NULLs, first does not) for fixed-size, string and nested types, keeping non-inlined strings alive. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/test_count.test, test/sql/aggregate/aggregates/test_count_star.test, test/sql/aggregate/aggregates/test_count_all_types.test, test/sql/aggregate/aggregates/test_any_value.test, test/sql/aggregate/aggregates/test_any_value_noninlined.test, test/sql/aggregate/aggregates/test_last.test, test/sql/aggregate/aggregates/test_last_noninlined.test, test/sql/aggregate/aggregates/test_first_noninlined.test, test/sql/aggregate/aggregates/first_test_all_types.test_slow, test/sql/aggregate/aggregates/first_memory_usage.test_slow. Done when: those pass unchanged.

- **E19.5** Upstream: src/function/aggregate/distributive/minmax.cpp, src/include/duckdb/function/aggregate/minmax_n_helpers.hpp. Loup: source/function/aggregate/distributive/minmax.loup. min and max over numeric types, strings, and nested types through sort keys; collation-aware min/max; min(x, n)/max(x, n) returning ordered lists with the heap helpers and the "n value must be > 0" family of errors; statistics propagation. Depends on: E04, E19.2. Tests: test/sql/aggregate/aggregates/test_minmax.test, test/sql/aggregate/aggregates/test_minmax_14145.test, test/sql/aggregate/aggregates/max_n_all_types_grouped.test, test/sql/function/list/aggregates/min.test, test/sql/function/list/aggregates/max.test, test/sql/function/list/aggregates/minmax_nested.test, test/sql/function/list/aggregates/minmax_all_types.test_slow. Done when: those pass unchanged.

- **E19.6** Upstream: extension/core_functions/aggregate/distributive/arg_min_max.cpp. Loup: source/extension/core_functions/aggregate/distributive/arg_min_max.loup. arg_min/argmin/min_by, arg_max/argmax/max_by, arg_min_null/arg_max_null (NULL arguments compete), arg_min_nulls_last/arg_max_nulls_last, and the n-variants returning lists; every argument/by type pair incl. DECIMAL, strings and nested types via sort keys; tie-breaking identical to upstream (first seen in each thread, then combine order). Depends on: E19.5. Tests: test/sql/aggregate/aggregates/test_arg_min_max.test, test/sql/aggregate/aggregates/test_arg_min_max_null.test, test/sql/aggregate/aggregates/arg_min_max_n.test, test/sql/aggregate/aggregates/arg_min_max_n_tpch.test, test/sql/aggregate/aggregates/arg_min_max_nulls_last.test, test/sql/aggregate/aggregates/arg_min_max_all_types.test_slow, test/sql/aggregate/aggregates/arg_min_max_n_all_types.test_slow, test/sql/aggregate/aggregates/arg_min_max_nulls_last_all_types.test_slow, test/sql/aggregate/aggregates/test_arg_min_max_nested.test_slow, test/sql/aggregate/aggregates/test_arg_min_max_null_nested.test_slow, test/sql/aggregate/aggregates/test_arg_min_max_strings.test_slow, test/sql/aggregate/aggregates/test_arg_min_max_null_strings.test_slow. Done when: those pass unchanged.

- **E19.7** Upstream: extension/core_functions/aggregate/distributive/sum.cpp, extension/core_functions/include/core_functions/aggregate/sum_helpers.hpp, extension/core_functions/aggregate/distributive/product.cpp. Loup: source/extension/core_functions/aggregate/distributive/. sum over BOOLEAN, integers (into HUGEINT, with the statistics-driven int64 fast path), DECIMAL (width 38), DOUBLE (plain addition in upstream order) and BIGNUM; kahan_sum/fsum/sumkahan with Kahan-Babuska compensation; count_if/countif; sum_no_overflow (internal, binder error otherwise); product. Floating results must be the reference's bits for a fixed thread count. Depends on: E03, E19.1. Tests: test/sql/aggregate/aggregates/test_sum.test, test/sql/aggregate/aggregates/test_kahan_sum.test, test/sql/aggregate/aggregates/test_product.test, test/sql/function/list/aggregates/sum.test, test/sql/function/list/aggregates/sum_bool.test, test/sql/function/list/aggregates/sum_no_overflow.test, test/sql/function/list/aggregates/product.test, test/sql/function/list/aggregates/hugeint.test, test/sql/function/list/aggregates/uhugeint.test. Done when: those pass unchanged.

- **E19.8** Upstream: extension/core_functions/aggregate/distributive/bool.cpp, extension/core_functions/aggregate/distributive/bitagg.cpp, extension/core_functions/aggregate/distributive/bitstring_agg.cpp. Loup: source/extension/core_functions/aggregate/distributive/. bool_and, bool_or, bit_and, bit_or, bit_xor on every integer width and BIT, bitstring_agg with min/max taken from statistics or arguments, and its range errors. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/test_bool.test, test/sql/aggregate/aggregates/test_bit_and.test, test/sql/aggregate/aggregates/test_bit_or.test, test/sql/aggregate/aggregates/test_bit_xor.test, test/sql/aggregate/aggregates/test_bitstring_agg.test, test/sql/aggregate/aggregates/bitstring_agg_empty.test, test/sql/function/list/aggregates/bool_and_or.test, test/sql/function/list/aggregates/bit_and.test, test/sql/function/list/aggregates/bit_or.test, test/sql/function/list/aggregates/bit_xor.test. Done when: those pass unchanged and benchmark/micro/aggregate/bitwise_aggregate.benchmark and bitstring_aggregate.benchmark are within 2x of the reference.

- **E19.9** Upstream: extension/core_functions/aggregate/nested/list.cpp, extension/core_functions/aggregate/distributive/string_agg.cpp. Loup: source/extension/core_functions/aggregate/nested/list.loup, source/extension/core_functions/aggregate/distributive/string_agg.loup. list/array_agg as a linked list of segments in the arena (any child type, NULLs kept), string_agg/group_concat/listagg with a constant separator (default comma), both order-dependent with ORDER BY. Depends on: E19.2. Tests: test/sql/aggregate/aggregates/test_string_agg.test, test/sql/aggregate/aggregates/test_string_agg_big.test, test/sql/aggregate/aggregates/test_string_agg_many_groups.test_slow, test/sql/aggregate/aggregates/string_agg_union.test, test/sql/aggregate/aggregates/test_aggr_string.test, test/sql/aggregate/aggregates/test_list_aggregate.test_slow, test/sql/aggregate/aggregates/test_list_aggregate_function.test_slow, test/sql/function/list/aggregates/string_agg.test. Done when: those pass unchanged and benchmark/micro/string/string_agg*.benchmark are within 2x of the reference.

### E19.s3 · Algebraic and statistical aggregates (2027-08-29 to 2027-09-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.10 | avg and favg | feature | p1 | wi_K9R7R4H9QSPD |
| E19.11 | Variance, standard deviation, sem, covariance and correlation | feature | p1 | wi_X14X7HA5BWT1 |
| E19.12 | skewness, kurtosis and kurtosis_pop | feature | p2 | wi_G02ANGXRZPV1 |
| E19.13 | Regression aggregates | feature | p2 | wi_37R4S2S317CA |

- **E19.10** Upstream: extension/core_functions/aggregate/algebraic/avg.cpp. Loup: source/extension/core_functions/aggregate/algebraic/avg.loup. avg/mean over integers (HUGEINT sum, the division that rounds as upstream), DECIMAL (scale kept, rounding of the last digit), INTERVAL, TIMESTAMP-free types, DOUBLE; favg with Kahan summation. Depends on: E19.7. Tests: test/sql/aggregate/aggregates/test_avg.test, test/sql/aggregate/aggregates/test_bigint_avg.test, test/sql/aggregate/aggregates/test_kahan_avg.test, test/sql/aggregate/aggregates/test_weighted_avg.test, test/sql/function/list/aggregates/avg.test, test/sql/function/list/aggregates/bigints_sum_avg.test. Done when: those pass unchanged.

- **E19.11** Upstream: extension/core_functions/aggregate/algebraic/stddev.cpp, extension/core_functions/aggregate/algebraic/covar.cpp, extension/core_functions/aggregate/algebraic/corr.cpp, extension/core_functions/include/core_functions/aggregate/algebraic/stddev.hpp, extension/core_functions/include/core_functions/aggregate/algebraic/covar.hpp, extension/core_functions/include/core_functions/aggregate/algebraic/corr.hpp. Loup: source/extension/core_functions/aggregate/algebraic/. var_pop, var_samp/variance, stddev_pop, stddev_samp/stddev, sem, covar_pop, covar_samp, corr: the Welford update and the pairwise combine formula exactly as upstream (bit-identical doubles), NULL for too few rows, and the "out of range" errors for non-finite results. Depends on: E18.24, E19.1. Tests: test/sql/aggregate/aggregates/test_stddev.test, test/sql/aggregate/aggregates/test_sem.test, test/sql/aggregate/aggregates/test_covar.test, test/sql/aggregate/aggregates/test_corr.test, test/sql/function/list/aggregates/var_stddev.test, test/sql/function/list/aggregates/sem.test. Done when: those pass unchanged.

- **E19.12** Upstream: extension/core_functions/aggregate/distributive/skew.cpp, extension/core_functions/aggregate/distributive/kurtosis.cpp. Loup: source/extension/core_functions/aggregate/distributive/. Power-sum states and the sample and population formulas, NULL below the minimum row counts, the out-of-range errors. Depends on: E18.24, E19.1. Tests: test/sql/aggregate/aggregates/test_skewness.test, test/sql/aggregate/aggregates/test_kurtosis.test, test/sql/function/list/aggregates/skewness.test, test/sql/function/list/aggregates/kurtosis.test. Done when: those pass unchanged.

- **E19.13** Upstream: extension/core_functions/aggregate/regression/regr_avg.cpp, extension/core_functions/aggregate/regression/regr_count.cpp, extension/core_functions/aggregate/regression/regr_intercept.cpp, extension/core_functions/aggregate/regression/regr_r2.cpp, extension/core_functions/aggregate/regression/regr_slope.cpp, extension/core_functions/aggregate/regression/regr_sxx_syy.cpp, extension/core_functions/aggregate/regression/regr_sxy.cpp, extension/core_functions/include/core_functions/aggregate/regression/regr_count.hpp, extension/core_functions/include/core_functions/aggregate/regression/regr_slope.hpp. Loup: source/extension/core_functions/aggregate/regression/. regr_avgx, regr_avgy, regr_count, regr_intercept, regr_r2, regr_slope, regr_sxx, regr_syy, regr_sxy on (y, x) pairs where both are non-NULL, built on the covariance and variance states of E19.11. Depends on: E19.11. Tests: test/sql/aggregate/aggregates/test_regression.test. Done when: that file passes unchanged.

### E19.s4 · Holistic and approximate aggregates (2027-09-26 to 2027-10-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.14 | quantile_disc, quantile_cont and median | feature | p1 | wi_FKZJWPQ4PQVH |
| E19.15 | Windowed quantile, median, MAD and mode | feature | p1 | wi_1D2YF3G5T0HC |
| E19.16 | mode and entropy | feature | p1 | wi_GNV94B7Z85ZY |
| E19.17 | mad (median absolute deviation) | feature | p2 | wi_27D66XKNDZ8R |
| E19.18 | approx_quantile (replaces third_party/tdigest) | feature | p2 | wi_444P5NTKDYMY |
| E19.19 | reservoir_quantile | feature | p2 | wi_1ZZBT31RK5Q3 |
| E19.20 | approx_count_distinct (HyperLogLog) | feature | p2 | wi_9ZVQKR7AXRZ0 |
| E19.21 | approx_top_k | feature | p2 | wi_3AD6E18D5EJY |

- **E19.14** Upstream: extension/core_functions/aggregate/holistic/quantile.cpp, extension/core_functions/include/core_functions/aggregate/quantile_helpers.hpp, extension/core_functions/include/core_functions/aggregate/quantile_state.hpp. Loup: source/extension/core_functions/aggregate/holistic/quantile.loup. quantile/quantile_disc, quantile_cont, median over numeric, DECIMAL, temporal and (for quantile_disc) any orderable type; scalar and list-of-quantiles forms, negative quantiles meaning descending, the interpolation arithmetic of quantile_cont per type (lerp on doubles, DECIMAL and temporal rules), and the bind errors ("QUANTILE can only take parameters in the range [-1, 1]"). Depends on: E19.1. Tests: test/sql/aggregate/quantile_fun.test, test/sql/aggregate/aggregates/test_quantile_cont.test, test/sql/aggregate/aggregates/test_quantile_cont_list.test, test/sql/aggregate/aggregates/test_quantile_disc.test, test/sql/aggregate/aggregates/test_quantile_disc_list.test, test/sql/aggregate/aggregates/test_median.test, test/sql/aggregate/aggregates/quantile_test_all_types.test_slow, test/sql/function/list/aggregates/median.test. Done when: those pass unchanged and benchmark/micro/aggregate/quantile/quantile.benchmark and quantile_many.benchmark are within 2x of the reference.

- **E19.15** Upstream: extension/core_functions/include/core_functions/aggregate/quantile_sort_tree.hpp. Loup: source/extension/core_functions/aggregate/holistic/quantile_sort_tree.loup. The window callbacks of quantile, median, mad and mode: the merge-sort-tree index over the partition, the skip-list path for small frames (skip list from E12), frame-change incremental updates, and EXCLUDE clauses. Depends on: E12, E19.14, E19.16, E19.17. Tests: test/sql/window/test_quantile_window.test, test/sql/window/test_quantile_window.test_slow, test/sql/window/test_mode_window.test, test/sql/window/test_mad_window.test. Done when: those pass unchanged.

- **E19.16** Upstream: extension/core_functions/aggregate/holistic/mode.cpp. Loup: source/extension/core_functions/aggregate/holistic/mode.loup. mode over every type (hash map of value to count and first-occurrence row, ties won by the first occurrence as upstream), mode with ORDER BY, entropy (log2-based, bit-identical). Depends on: E18.24, E19.1. Tests: test/sql/aggregate/aggregates/test_mode.test, test/sql/aggregate/aggregates/test_entropy.test, test/sql/aggregate/aggregates/mode_test_all_types.test_slow, test/sql/aggregate/aggregates/mode_tpch.test_slow, test/sql/function/list/aggregates/mode.test, test/sql/function/list/aggregates/entropy.test. Done when: those pass unchanged.

- **E19.17** Upstream: extension/core_functions/aggregate/holistic/mad.cpp. Loup: source/extension/core_functions/aggregate/holistic/mad.loup. mad over numeric, DECIMAL, DATE, TIMESTAMP and TIME (interval results for temporal input), using the quantile state and the median-of-deviations interpolation of upstream. Depends on: E19.14. Tests: test/sql/aggregate/aggregates/test_mad.test, test/sql/function/list/aggregates/mad.test. Done when: those pass unchanged.

- **E19.18** Upstream: extension/core_functions/aggregate/holistic/approximate_quantile.cpp, third_party/tdigest/. Loup: source/extension/core_functions/aggregate/holistic/approximate_quantile.loup, source/lib/tdigest/. The header-only t-digest (666 lines) rewritten in Loup with the same compression parameter, centroid merge order and interpolation, so results equal the reference for a fixed input order; scalar and list forms; state serialization. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/test_approx_quantile.test. Done when: that file passes unchanged and benchmark/micro/aggregate/quantile/quantile_approx.benchmark is within 2x of the reference.

- **E19.19** Upstream: extension/core_functions/aggregate/holistic/reservoir_quantile.cpp. Loup: source/extension/core_functions/aggregate/holistic/reservoir_quantile.loup. Reservoir sampling with the sample-size argument (default 8192) and the E02 random engine, so results after setseed match the reference; scalar and list forms and the bind errors. Depends on: E02, E19.14. Tests: test/sql/aggregate/aggregates/test_approx_quantile.test. Done when: the reservoir_quantile cases pass unchanged and benchmark/micro/aggregate/quantile/quantile_sampling.benchmark is within 2x of the reference.

- **E19.20** Upstream: extension/core_functions/aggregate/distributive/approx_count.cpp, third_party/hyperloglog/. Loup: source/extension/core_functions/aggregate/distributive/approx_count.loup. On the HyperLogLog of src/common/types (E14, whose persisted statistics also need the legacy third_party/hyperloglog format; that library is ported once, in source/lib/hyperloglog, by whichever of E14 and this item lands first). Ertl estimator, hash of every type through the E02 hash, merge on combine. Depends on: E02, E14. Tests: test/sql/aggregate/aggregates/test_approximate_distinct_count.test, test/sql/function/list/aggregates/approx_count_distinct.test. Done when: those pass unchanged with estimates identical to the reference.

- **E19.21** Upstream: extension/core_functions/aggregate/holistic/approx_top_k.cpp. Loup: source/extension/core_functions/aggregate/holistic/approx_top_k.loup. Space-saving counters with the k-dependent capacity, string and generic (sort key) values, combine with equal k only, results in upstream order. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/approx_top_k.test, test/sql/aggregate/aggregates/approx_top_k_big.test_slow. Done when: those pass unchanged.

### E19.s5 · Histograms (2027-10-23 to 2027-11-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.22 | histogram | feature | p1 | wi_VWTT33MHGK9B |
| E19.23 | Binned histogram, histogram_exact and is_histogram_other_bin | feature | p2 | wi_0QDEKJ8AADM1 |

- **E19.22** Upstream: extension/core_functions/aggregate/nested/histogram.cpp, extension/core_functions/include/core_functions/aggregate/histogram_helpers.hpp. Loup: source/extension/core_functions/aggregate/nested/histogram.loup. histogram(x) returning a MAP from value to count ordered by value (ordered map for fixed-size types, string and sort-key variants for others); also used by approx_top_k. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/test_histogram.test, test/sql/aggregate/aggregates/test_histogram_3529.test, test/sql/aggregate/aggregates/histogram_test_all_types.test_slow, test/sql/aggregate/aggregates/histogram_tpch.test_slow, test/sql/function/list/aggregates/histogram.test, test/sql/function/list/aggregates/histogram_decimal.test. Done when: those pass unchanged.

- **E19.23** Upstream: extension/core_functions/aggregate/nested/binned_histogram.cpp. Loup: source/extension/core_functions/aggregate/nested/binned_histogram.loup. histogram(x, bins) with the other bin, histogram_exact, is_histogram_other_bin, and the histogram table macro (E06) built on equi_width_bins (E18). Depends on: E18.s8, E19.22. Tests: test/sql/aggregate/aggregates/test_binned_histogram.test, test/sql/aggregate/aggregates/histogram_exact.test, test/sql/aggregate/aggregates/histogram_table_function.test. Done when: those pass unchanged.

### E19.s6 · Tests, sweep and performance (2027-11-20 to 2027-12-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E19.24 | Unit tests for aggregate states | task | p2 | wi_EHGA65T2XG59 |
| E19.25 | Aggregate function suite sweep | task | p1 | wi_3Q76BY404KSZ |
| E19.26 | Aggregate performance against the reference | task | p2 | wi_032WBH7VQRVF |
| E19.27 | Native leak check over aggregates with owned state memory | task | p2 | wi_EPDNHDFT9362 |

- **E19.24** Loup: tests/unit/function/aggregate/. What SQL does not reach directly: for every aggregate, update-then-combine in several splits equals a single update (exactly for integer and DECIMAL states, bit-identical for the fixed combine orders of floating states), state destructors run once, serialize/deserialize round trips for states that are persisted or shipped (approx_quantile, HLL, list), and the minmax-n heap on adversarial inputs. Depends on: E19.1. Done when: `loup test tests/unit/function/aggregate` passes in CI.

- **E19.25** Tests: test/sql/aggregate/aggregates, test/sql/aggregate/quantile_fun.test, test/sql/function/list/aggregates. Done when: test/sql/aggregate/aggregates (91 files), test/sql/aggregate/quantile_fun.test and test/sql/function/list/aggregates (36, with E18.48) pass unchanged; the rest of test/sql/aggregate (grouping, DISTINCT, spilling) is swept by E10.

- **E19.26** Run benchmark/micro/aggregate/*.benchmark, benchmark/micro/aggregate/quantile and the h2oai group-by queries (benchmark/h2oai) with tools/bench (E35). Depends on: E10, E35. Done when: each is within 2x of the reference DuckDB v1.5.6 build on the same machine and thread count, and the slowest five are profiled with the findings filed.

- **E19.27** Run test/sql/aggregate and test/sql/function/list/aggregates natively under tools/leakcheck (E35), with emphasis on string_agg, list, histogram, mode, quantile, mad, approx_top_k and arg_min/max(n) over many groups, aborted queries and spilled hash tables. Depends on: E35. Done when: zero leaks are reported, and test/sql/aggregate/aggregates/test_string_agg_many_groups.test_slow in a loop of 100 keeps resident memory flat.

## E20 Table functions, PRAGMAs and system views

2027-07-19 to 2027-12-17 · `wi_B8J0K87EGNHE`

### E20.s1 · Table function framework (2027-07-19 to 2027-08-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E20.1 | Loup design: table function state, in-out functions and parallel scans | task | p1 | wi_3J5TK01JJV2V |
| E20.2 | TableFunction objects, replacement scans and partition statistics | feature | p1 | wi_XKD6MS6FDRKB |

- **E20.1** Upstream: src/include/duckdb/function/table_function.hpp. Loup: docs/design/table_functions.md. How the TableFunction callbacks (bind, bind_replace, init_global, init_local, function, in_out_function, in_out_function_final, cardinality, statistics, pushdown_complex_filter, get_partition_data, to_string, dependency, serialize) become Loup function values; ownership of global and local state across worker threads (E09 scheduler); MaxThreads and the "one row group per task" protocol; projection and filter pushdown flags; named parameters and varargs; how a system view walks the catalog without holding locks across chunks. Depends on: E09, E18.1. Done when: reviewed, and range and duckdb_tables are written on it.

- **E20.2** Upstream: src/function/table_function.cpp, src/include/duckdb/function/partition_stats.hpp, src/include/duckdb/function/replacement_scan.hpp, src/include/duckdb/function/table/list.hpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp, src/include/duckdb/function/table/arrow/enum/. Loup: source/function/table_function.loup, source/function/table/system_functions.loup. TableFunction and TableFunctionSet equality and overloads, the replacement-scan hook (used by E21 file scans and the Loup-table scan of E27), PartitionStatistics, and the registration of every system table function in upstream order; the small arrow enum headers under function/table/arrow are declared here for E27's arrow scan. Depends on: E18.2, E20.1. Tests: test/sql/function/generic/table_func_varargs.test, test/sql/table_function/test_table_function.test, test/sql/table_function/lateral_table_function.test. Done when: those pass unchanged.

### E20.s2 · Generator and utility table functions (2027-08-18 to 2027-09-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E20.3 | range and generate_series table functions | feature | p1 | wi_9XC68QSMZJB0 |
| E20.4 | repeat, repeat_row, unnest, summary, query and query_table | feature | p1 | wi_SFK9R11NCBW7 |
| E20.5 | glob, read_text and read_blob | feature | p1 | wi_5RBJJ0NAVXVK |
| E20.6 | DESCRIBE, SHOW and SUMMARIZE | feature | p1 | wi_AAK1WAMJ9GZ3 |

- **E20.3** Upstream: src/function/table/range.cpp, src/include/duckdb/function/table/range.hpp. Loup: source/function/table/range.loup. range (exclusive) and generate_series (inclusive) over BIGINT with 1-3 arguments and over TIMESTAMP with an INTERVAL step, the in-out (LATERAL) variants for non-constant arguments, cardinality estimates, zero-step and overflow errors; TIMESTAMPTZ ranges come from E31. Depends on: E20.1. Tests: test/sql/table_function/test_range_function.test, test/sql/table_function/range_function_different_iterators.test, test/sql/table_function/range_function_lateral.test, test/sql/table_function/range_non_foldable.test, test/sql/table_function/range_timestamp.test, test/sql/table_function/range_timestamp_lateral_empty.test. Done when: those pass unchanged.

- **E20.4** Upstream: src/function/table/repeat.cpp, src/function/table/repeat_row.cpp, src/function/table/unnest.cpp, src/function/table/summary.cpp, src/include/duckdb/function/table/summary.hpp, src/function/table/query_function.cpp. Loup: source/function/table/. repeat(value, n), repeat_row(values..., num_rows=n) and its binder errors, the unnest table function as an in-out function ("UNNEST requires a single list as input"), summary over a TABLE argument (the demo table-in-out function used by the tests), query(sql) and query_table(name or list of names, by_name) as bind_replace into a parsed TableRef. Depends on: E05, E07, E20.1. Tests: test/sql/table_function/test_repeat_function.test, test/sql/function/generic/test_table_param.test, test/sql/types/nested/unnest_range_plan.test. Done when: those pass unchanged and benchmark/micro/list/unnest.benchmark is within 2x of the reference.

- **E20.5** Upstream: src/function/table/glob.cpp, src/function/table/read_file.cpp, src/function/table/direct_file_reader.cpp, src/include/duckdb/function/table/direct_file_reader.hpp, src/include/duckdb/function/table/read_file.hpp. Loup: source/function/table/. glob(pattern) through the E01/E21 file systems (sorted results, no match gives no rows), read_text and read_blob on the E21 multi-file reader with the filename, content, size and last_modified columns and projection pushdown, the invalid-UTF-8 error of read_text. Depends on: E01, E21. Tests: test/sql/table_function/read_text_and_blob.test, test/sql/function/timestamp/test_last_modified.test. Done when: those pass unchanged.

- **E20.6** Upstream: none of its own; SHOW/DESCRIBE/SUMMARIZE are parsed by E05 into ShowRef and bound by E07 into queries over the system views of this epic and the aggregates of E19. Loup: no new module. Wire the pieces end to end and fix what the tests show: DESCRIBE column order and the key/default/extra columns, SHOW TABLES / SHOW ALL TABLES, SUMMARIZE statistics columns (min, max, approx_unique, avg, std, q25, q50, q75, count, null_percentage) with their exact types and formatting. Depends on: E05, E07, E19, E20.7. Tests: test/sql/show_select. Done when: test/sql/show_select (10 files) passes unchanged.

### E20.s3 · System views (duckdb_* table functions) (2027-09-17 to 2027-10-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E20.7 | duckdb_databases, duckdb_schemas, duckdb_tables, duckdb_views and duckdb_columns | feature | p1 | wi_TJBAFA5HMAGZ |
| E20.8 | duckdb_sequences, duckdb_indexes, duckdb_constraints and duckdb_dependencies | feature | p1 | wi_VV0QZW415Y29 |
| E20.9 | duckdb_functions, duckdb_types and duckdb_keywords | feature | p1 | wi_CAKZM0R1R4TG |
| E20.10 | Session, settings and resource views | feature | p1 | wi_ZR42V49HHPCM |
| E20.11 | Secrets, logs and coordinate-system views | feature | p2 | wi_H95VBXK5SP76 |
| E20.12 | Variables: SET VARIABLE, getvariable and duckdb_variables | feature | p2 | wi_VN107AR7MT7V |

- **E20.7** Upstream: src/function/table/system/duckdb_databases.cpp, src/function/table/system/duckdb_schemas.cpp, src/function/table/system/duckdb_tables.cpp, src/function/table/system/duckdb_views.cpp, src/function/table/system/duckdb_columns.cpp. Loup: source/function/table/system/. One row per catalog entry across every attached database in upstream order, with oids, internal/temporary flags, sql text (the ToSQL of E06), estimated_size, column_count, has_primary_key, comments and tags, column defaults and numeric precision/scale columns; these back information_schema and pg_catalog (E06). Depends on: E06, E13, E20.1. Tests: test/sql/table_function/duckdb_databases.test, test/sql/table_function/duckdb_schemas.test, test/sql/table_function/duckdb_tables.test, test/sql/table_function/duckdb_views.test, test/sql/table_function/duckdb_columns.test, test/sql/table_function/database_oid.test, test/sql/table_function/information_schema.test, test/sql/table_function/information_schema_types.test, test/sql/table_function/information_schema_issue12867.test, test/sql/table_function/test_information_schema_columns.test, test/sql/table_function/sqlite_master.test, test/sql/table_function/sqlite_master_quotes.test, test/sql/table_function/sqlite_master_connections.test. Done when: those pass unchanged.

- **E20.8** Upstream: src/function/table/system/duckdb_sequences.cpp, src/function/table/system/duckdb_indexes.cpp, src/function/table/system/duckdb_constraints.cpp, src/function/table/system/duckdb_dependencies.cpp. Loup: source/function/table/system/. Sequence state columns, index sql and expressions, constraints with their generated names, constraint_index ordering, referenced tables and columns of foreign keys, and the dependency manager edges (E06). Depends on: E06, E17, E20.1. Tests: test/sql/table_function/duckdb_sequences.test, test/sql/table_function/duckdb_indexes.test, test/sql/table_function/duckdb_constraints.test, test/sql/table_function/duckdb_constraints_fk.test, test/sql/table_function/duckdb_constraints_issue11284.test, test/sql/table_function/duckdb_constraints_issue12863.test, test/sql/table_function/information_schema_fkey_constraint_names.test, test/sql/table_function/duckdb_dependencies.test. Done when: those pass unchanged.

- **E20.9** Upstream: src/function/table/system/duckdb_functions.cpp, src/function/table/system/duckdb_types.cpp, src/function/table/system/duckdb_keywords.cpp. Loup: source/function/table/system/. One row per overload of every scalar, aggregate, window, table, pragma and macro function with parameter names and types, varargs, return type, function_type, description, examples, categories, stability and macro_definition; built-in and user types with type_size, logical_type and type_category; keywords with their category from the parser keyword list (E05). Depends on: E05, E06, E18.4. Tests: test/sql/table_function/duckdb_functions.test_slow, test/sql/table_function/duckdb_functions_window.test, test/sql/table_function/duckdb_types.test, test/sql/table_function/duckdb_keywords.test. Done when: those pass unchanged and the full duckdb_functions() and duckdb_types() outputs equal the reference dump.

- **E20.10** Upstream: src/function/table/system/duckdb_settings.cpp, src/function/table/system/duckdb_optimizers.cpp, src/function/table/system/duckdb_extensions.cpp, src/function/table/system/duckdb_prepared_statements.cpp, src/function/table/system/duckdb_memory.cpp, src/function/table/system/duckdb_temporary_files.cpp, src/function/table/system/duckdb_external_file_cache.cpp, src/function/table/system/duckdb_connection_count.cpp, src/function/table/system/duckdb_approx_database_count.cpp. Loup: source/function/table/system/. duckdb_settings (value, description, input_type, scope, aliases), duckdb_optimizers, duckdb_extensions (the seven statically linked extensions shown as installed and loaded per D7, out-of-tree ones as not installed), duckdb_prepared_statements, duckdb_memory (buffer-manager tags), duckdb_temporary_files, duckdb_external_file_cache, duckdb_connection_count, duckdb_approx_database_count. Depends on: E13, E24. Tests: test/sql/table_function/duckdb_settings.test, test/sql/table_function/duckdb_settings_extension.test, test/sql/table_function/duckdb_optimizers.test, test/sql/table_function/duckdb_extensions.test, test/sql/table_function/duckdb_prepared_statements.test, test/sql/table_function/duckdb_memory.test_slow, test/sql/table_function/duckdb_memory_convert_to_persistent.test, test/sql/function/generic/test_approx_database_count.test. Done when: those pass unchanged.

- **E20.11** Upstream: src/function/table/system/duckdb_secrets.cpp, src/function/table/system/duckdb_secret_types.cpp, src/function/table/system/duckdb_which_secret.cpp, src/function/table/system/duckdb_log.cpp, src/function/table/system/duckdb_log_contexts.cpp, src/function/table/system/duckdb_coordinate_systems.cpp. Loup: source/function/table/system/. duckdb_secrets with redaction, duckdb_secret_types, which_secret(path, type), duckdb_logs and duckdb_log_contexts over the E24 log storage, duckdb_coordinate_systems (the CRS list of the GEOMETRY type). Depends on: E24, E18.57. Tests: test/sql/secrets, test/sql/logging/logging.test, test/sql/logging/logging_context_ids.test, test/sql/logging/test_logging_function.test, test/sql/types/geo. Done when: test/sql/secrets and those logging files pass unchanged.

- **E20.12** Upstream: src/function/scalar/generic/getvariable.cpp, src/function/table/system/duckdb_variables.cpp. Loup: source/function/scalar/generic/getvariable.loup, source/function/table/system/duckdb_variables.loup. getvariable folded to a constant at bind time (so it works in prepared statements and macros), NULL for unknown names, duckdb_variables listing name, value and type; SET VARIABLE and RESET VARIABLE statements come from E07 and E24. Depends on: E07, E24. Tests: test/sql/variables. Done when: test/sql/variables passes unchanged.

### E20.s4 · PRAGMAs (2027-10-18 to 2027-11-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E20.13 | Table and storage inspection: pragma_table_info, pragma_storage_info and friends | feature | p1 | wi_R78DV2HTTWT4 |
| E20.14 | pragma_version, pragma_platform, pragma_collations and pragma_user_agent | feature | p2 | wi_ER8HN7EY78GN |
| E20.15 | PRAGMA statements and pragma functions | feature | p1 | wi_A4ZC7Z9KM9DS |

- **E20.13** Upstream: src/function/table/system/pragma_table_info.cpp, src/function/table/system/pragma_storage_info.cpp, src/function/table/system/pragma_metadata_info.cpp, src/function/table/system/pragma_database_size.cpp, src/function/table/system/pragma_table_sample.cpp. Loup: source/function/table/system/. pragma_table_info and pragma_show (cid, name, type, notnull, dflt_value, pk), pragma_storage_info (row group, column, segment, compression, stats text, block ids and offsets as v1.5.6 lays out storage), pragma_metadata_info, pragma_database_size (block sizes and WAL size), duckdb_table_sample. Depends on: E13, E14. Tests: test/sql/pragma/test_table_info.test, test/sql/pragma/test_table_info_many_columns.test_slow, test/sql/pragma/test_storage_info.test, test/sql/pragma/test_metadata_info.test, test/sql/pragma/test_pragma_database_size.test, test/sql/pragma/pragma_database_size_readonly.test. Done when: those pass unchanged.

- **E20.14** Upstream: src/function/table/version/pragma_version.cpp, src/function/table/system/pragma_collations.cpp, src/function/table/system/pragma_user_agent.cpp. Loup: source/function/table/version/, source/function/table/system/. library_version v1.5.6, source_id 069cc9f9b5be and the codename as the reference prints them, the platform string (linux_amd64 on the host; the Helios value is a decision for E34), the collation list (built-in, plus ICU from E31), and the duckdb/v1.5.6 user agent with custom_user_agent appended. Depends on: E24. Tests: test/sql/pragma/test_pragma_version.test, test/sql/settings/user_agent.test. Done when: those pass unchanged.

- **E20.15** Upstream: src/function/pragma/pragma_functions.cpp, src/function/pragma/pragma_queries.cpp, src/function/scalar/pragma_functions.cpp, src/function/pragma_function.cpp, src/include/duckdb/function/pragma_function.hpp, src/include/duckdb/function/pragma/pragma_functions.hpp. Loup: source/function/pragma/, source/function/pragma_function.loup. PragmaFunction (statement, call and assignment forms); the statement pragmas (enable/disable_profiling, enable/disable_verification, verify_external, verify_serializer, verify_parallelism, enable/disable_object_cache, enable/disable_optimizer, force_checkpoint, progress-bar and checkpoint-on-shutdown switches) and the query pragmas that rewrite to SQL (table_info, storage_info, metadata_info, show_tables, show_tables_expanded, show_databases, database_list, collations, show, version, extension_versions, platform, database_size, functions, import_database, copy_database, all_profiling_output, user_agent), with the input quoting that test_pragma_sanitized_inputs checks. Depends on: E05, E07, E24. Tests: test/sql/pragma/test_various_pragmas.test, test/sql/pragma/test_pragma_parsing.test, test/sql/pragma/test_pragma_functions.test, test/sql/pragma/test_pragma_database_list.test, test/sql/pragma/test_pragma_sanitized_inputs.test, test/sql/pragma/test_show_tables.test, test/sql/pragma/test_show_tables_from.test, test/sql/pragma/test_show_tables_temp_views.test, test/sql/pragma/test_query_log.test, test/sql/pragma/test_db_invalidation_after_load.test. Done when: those pass unchanged.

### E20.s5 · Tests, sweep and checks (2027-11-17 to 2027-12-17)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E20.16 | Unit tests for system views and pragmas | task | p2 | wi_0W71X6NR467F |
| E20.17 | Table function, PRAGMA and SHOW suite sweep | task | p1 | wi_0KA49D2VXC4B |
| E20.18 | System view performance and native leak check | task | p2 | wi_AB8P62MQGZAA |

- **E20.16** Loup: tests/unit/function/table/. The column names and types of every duckdb_*, pragma_* and utility table function against a dump from the reference build (including views SQL cannot easily reach, such as duckdb_external_file_cache and duckdb_log_contexts), range boundary arithmetic near INT64 limits, and the PRAGMA-to-SQL rewrites as strings. Depends on: E20.2. Done when: `loup test tests/unit/function/table` passes in CI.

- **E20.17** Tests: test/sql/table_function, test/sql/pragma, test/sql/show_select, test/sql/variables. Done when: test/sql/table_function (43 files; icu_range_timestamptz.test with E31), test/sql/pragma (49; the profiling/ subdirectory and the profiling, compression and memory-limit files with E24, E14 and E01), test/sql/show_select (10) and test/sql/variables (1) pass unchanged.

- **E20.18** Run duckdb_columns(), duckdb_functions() and pragma_storage_info over a 10,000-table, 100-column catalog and a 10 GB database, and range(10^9) aggregated, against the reference with tools/bench (E35); run test/sql/table_function and test/sql/pragma natively under tools/leakcheck (E35). Depends on: E35. Done when: each timing is within 2x of the reference DuckDB v1.5.6 build, and zero leaks are reported.

## E21 CSV and multi-file I/O: reader, sniffer, writer, COPY, EXPORT

2027-08-16 to 2028-03-31 · `wi_5R0WHQ833E2C`

### E21.s1 · Loup design and CSV options (2027-08-16 to 2027-09-12)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.1 | Loup design: scanner templates, buffer ownership and the parallel CSV scan | task | p1 | wi_404GYQBB0PA3 |
| E21.2 | CSV reader options, CSVOption and state-machine options | feature | p1 | wi_WY5EDM8KZYFE |

- **E21.1** Upstream: src/include/duckdb/execution/operator/csv_scanner/base_scanner.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_casting.hpp, src/include/duckdb/common/multi_file/multi_file_function.hpp. Loup: docs/design/csv-scanner.md. Decide how BaseScanner::Process<T> (one inner loop instantiated per result type: StringValueResult, ColumnCountResult, SkipResult) and CSVCast<OP,T> become Loup generics without losing the tight loop; how shared_ptr<CSVBuffer> and pinned buffer handles map onto Loup ownership; how MultiFileFunction<OP> and the BaseFileReader/MultiFileReaderInterface virtuals become Loup interfaces shared with E22 and E23; how the global CSV state and per-file locks map onto the E09 scheduler. Depends on: E03, E09.s1, E01. Done when: the note is reviewed, a prototype of the Process loop over one 32 MiB buffer runs on the libOS lane, and E22 and E23 owners sign off on the multi-file interfaces.

- **E21.2** Upstream: src/execution/operator/csv_scanner/util/csv_reader_options.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_reader_options.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_option.hpp, src/include/duckdb/execution/operator/csv_scanner/state_machine_options.hpp. Loup: source/execution/operator/csv_scanner/util/csv_reader_options.loup. Every read and write option (delim/sep up to 4 bytes, quote, escape, comment, new_line, header, skip, null_padding, nullstr lists, dateformat/timestampformat, decimal_separator, thousands, strict_mode, max_line_size, buffer_size, encoding, compression, rejects_*, types/dtypes/columns, auto_type_candidates, force_not_null, all_varchar, normalize_names, parallel); the set-by-user flag of CSVOption that the sniffer respects; ToString() for error messages and the option texts of sniff_csv. Option error messages must match the reference. Depends on: E03, E02. Tests: test/sql/copy/csv/test_sniff_csv_options.test, test/sql/copy/csv/test_comment_option.test, test/sql/copy/csv/test_skip_header.test, test/sql/copy/csv/csv_nullstr_list.test, test/sql/copy/csv/test_force_not_null.test. Done when: the named files pass unchanged and every option round-trips through ToNamedParameters and plan serialization (E05) to the same values.

### E21.s2 · Buffers, encodings and the state machine (2027-09-13 to 2027-10-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.3 | CSV buffers, buffer manager and file handle | feature | p1 | wi_T1WYE694N5A5 |
| E21.4 | CSV encodings: utf-8, utf-16 and latin-1 decoders and the encoding registry | feature | p1 | wi_R2MVD2F0VFEE |
| E21.5 | CSV state machine and the state-machine cache | feature | p1 | wi_1534WS3P4MDE |

- **E21.3** Upstream: src/execution/operator/csv_scanner/buffer_manager/csv_buffer.cpp, src/execution/operator/csv_scanner/buffer_manager/csv_buffer_manager.cpp, src/execution/operator/csv_scanner/buffer_manager/csv_file_handle.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_buffer.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_buffer_manager.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_file_handle.hpp. Loup: source/execution/operator/csv_scanner/buffer_manager/. Fixed-size buffers read ahead from the handle; buffers of seekable files are unpinned and re-read on demand, while piped and compressed input keeps them cached; the last-buffer flag, BOM skip and the buffer_size/max_line_size relation (a value may span two buffers but not three). Depends on: E01, E02, E13. Tests: test/sql/copy/csv/test_skip_bom.test, test/sql/copy/csv/test_long_line.test, test/sql/copy/csv/test_linesize.test, test/sql/copy/csv/maximum_line_size.test_slow, test/sql/copy/csv/csv_memory_management.test_slow, test/sql/copy/csv/csv_null_byte.test. Done when: the named files pass unchanged and unit tests in tests/unit/csv/ cover values that cross a buffer boundary at every byte offset.

- **E21.4** Upstream: src/execution/operator/csv_scanner/encode/csv_encoder.cpp, src/include/duckdb/execution/operator/csv_scanner/encode/csv_encoder.hpp, src/function/encoding_function.cpp, src/include/duckdb/function/encoding_function.hpp. Loup: source/execution/operator/csv_scanner/encode/csv_encoder.loup, source/function/encoding_function.loup. Decoding into a staging buffer with bytes carried between reads (a UTF-16 code unit or UTF-8 sequence split across reads), the encode-function registry on DBConfig that extensions extend, and the reference's error for an unknown encoding (listing the loaded ones). Depends on: E21.3, E24. Tests: test/sql/copy/csv/test_encodings.test_slow, test/sql/copy/csv/test_greek_utf8.test, test/sql/copy/csv/test_non_unicode_header.test, test/sql/copy/csv/test_nfc.test, test/sql/copy/csv/test_nfc_suite.test. Done when: the named files pass unchanged.

- **E21.5** Upstream: src/execution/operator/csv_scanner/state_machine/csv_state_machine.cpp, src/execution/operator/csv_scanner/state_machine/csv_state_machine_cache.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_state_machine.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_state_machine_cache.hpp, src/include/duckdb/execution/operator/csv_scanner/csv_state.hpp. Loup: source/execution/operator/csv_scanner/state_machine/. The 256-entry transition tables per state for every (delimiter, quote, escape, comment, newline, strict_mode, multi-byte delimiter) combination, built lazily and cached per database; the 64-bit skip masks that let the scanner jump over runs of ordinary bytes (ShiftAndReplicateBits); the RFC-4180 and relaxed quoting transitions (unquoted escapes, quotes inside values). Depends on: E21.2. Tests: test/sql/copy/csv/unquoted_escape/, test/sql/copy/csv/multidelimiter/, test/sql/copy/csv/test_quoted_newline.test, test/sql/copy/csv/test_windows_newline.test, test/sql/copy/csv/test_mixed_line_endings.test, test/sql/copy/csv/relaxed_quotes.test, test/sql/copy/csv/test_comment_midline.test. Done when: the named files pass unchanged and a unit test compares every cached table with tables dumped from the reference build.

### E21.s3 · Scanners (2027-10-12 to 2027-11-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.6 | Base scanner, boundaries, column-count and skip scanners | feature | p1 | wi_SG3FJ2D42X3E |
| E21.7 | String value scanner, part 1: value and row assembly (StringValueResult) | feature | p1 | wi_6WHCR8P57M8G |
| E21.8 | String value scanner, part 2: flush, casting and buffer crossings (StringValueScanner) | feature | p1 | wi_Q2063DE1833A |

- **E21.6** Upstream: src/execution/operator/csv_scanner/scanner/base_scanner.cpp, src/include/duckdb/execution/operator/csv_scanner/base_scanner.hpp, src/execution/operator/csv_scanner/scanner/scanner_boundary.cpp, src/include/duckdb/execution/operator/csv_scanner/scanner_boundary.hpp, src/execution/operator/csv_scanner/scanner/column_count_scanner.cpp, src/include/duckdb/execution/operator/csv_scanner/column_count_scanner.hpp, src/execution/operator/csv_scanner/scanner/skip_scanner.cpp, src/include/duckdb/execution/operator/csv_scanner/skip_scanner.hpp. Loup: source/execution/operator/csv_scanner/scanner/. The generic Process loop over the state machine (per E21.1), CSVIterator/CSVBoundary with bytes-per-thread splitting, the column-count result the sniffer uses (most frequent column count, comment handling, empty lines), and the skip scanner for skip=N. Depends on: E21.5, E21.3. Tests: test/sql/copy/csv/test_skip.test_slow, test/sql/copy/csv/test_copy_many_empty_lines.test, test/sql/copy/csv/empty_first_line.test, test/sql/copy/csv/test_column_inconsistencies.test. Done when: the named files pass unchanged.

- **E21.7** Upstream: src/execution/operator/csv_scanner/scanner/string_value_scanner.cpp, src/include/duckdb/execution/operator/csv_scanner/string_value_scanner.hpp. Loup: source/execution/operator/csv_scanner/scanner/string_value_result.loup. Lines 1-1050 of the file: AddValueToVector (null strings, quoted nulls, allow_quoted_nulls, force_not_null), quoted and escaped values with escape removal, multi-byte delimiters, comments, empty lines, null_padding, too-many-columns, AddRow and the per-line error collection (LineError) with the exact row and byte positions the error messages print. One upstream file of 2,016 lines, split by function between this item and E21.8. Depends on: E21.6. Tests: test/sql/copy/csv/test_allow_quoted_nulls_option.test, test/sql/copy/csv/empty_string_quote.test, test/sql/copy/csv/test_empty_quote.test, test/sql/copy/csv/csv_null_padding.test, test/sql/copy/csv/null_padding_big.test, test/sql/copy/csv/test_extra_delimiters_rfc.test, test/sql/copy/csv/test_quoted_later_escaped.test. Done when: the named files pass unchanged.

- **E21.8** Upstream: src/include/duckdb/execution/operator/csv_scanner/csv_casting.hpp, src/include/duckdb/execution/operator/csv_scanner/string_value_scanner.hpp. Loup: source/execution/operator/csv_scanner/scanner/string_value_scanner.loup. Lines 1050-2016 of the scanner file whose line count E21.7 carries: Flush casting each column into its typed vector (direct casts of csv_casting.hpp for numbers, dates and timestamps with user formats, decimal_separator, thousands; the ICU-loaded case for TIMESTAMPTZ), ProcessOverBufferValue for values that span buffers, ProcessExtraRow, SetStart (finding the first valid row of a thread boundary, TryRow), FinalizeChunkProcess and the validation line handed to the validator. Depends on: E21.7, E18. Tests: test/sql/copy/csv/test_decimal.test, test/sql/copy/csv/test_dateformat.test, test/sql/copy/csv/test_time.test, test/sql/copy/csv/test_timestamp_offset.test, test/sql/copy/csv/test_csv_mixed_casts.test, test/sql/copy/csv/test_big_line.test_slow, test/sql/copy/csv/test_csv_no_trailing_newline.test. Done when: the named files pass unchanged.

### E21.s4 · Sniffer (2027-11-09 to 2027-12-07)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.9 | Sniffer driver and dialect detection | feature | p1 | wi_K60KPQF6EV11 |
| E21.10 | Sniffer type detection, refinement and replacement | feature | p1 | wi_W3BBMKXJ32X3 |
| E21.11 | Sniffer header detection, column names and set_columns | feature | p1 | wi_K9006T40CPWN |
| E21.12 | sniff_csv() table function | feature | p1 | wi_MR8ZVRF7ZAJ1 |

- **E21.9** Upstream: src/execution/operator/csv_scanner/sniffer/csv_sniffer.cpp, src/execution/operator/csv_scanner/sniffer/dialect_detection.cpp, src/include/duckdb/execution/operator/csv_scanner/sniffer/csv_sniffer.hpp, src/include/duckdb/execution/operator/csv_scanner/sniffer/sniff_result.hpp. Loup: source/execution/operator/csv_scanner/sniffer/. Newline detection, the candidate search space (delimiters , | ; tab, quote/escape pairs, comments), scoring and tie-breaking of candidates over the sample, refinement over later chunks, MinimalSniff and AdaptiveSniff for later files of a glob, and matching sniffed options against user-set ones with the reference error texts. Candidate order decides ties, so it must be kept. Depends on: E21.6, E21.2. Tests: test/sql/copy/csv/auto/, test/sql/copy/csv/test_sniffer_tab_delimiter.test, test/sql/copy/csv/test_quote_default.test, test/sql/copy/csv/test_sniffer_hang.test, test/sql/copy/csv/csv_copy_sniffer.test, test/sql/copy/csv/csv_windows_mixed_separators.test. Done when: the named files pass unchanged.

- **E21.10** Upstream: src/execution/operator/csv_scanner/sniffer/type_detection.cpp, src/execution/operator/csv_scanner/sniffer/type_refinement.cpp, src/execution/operator/csv_scanner/sniffer/type_replacement.cpp. Loup: source/execution/operator/csv_scanner/sniffer/. Candidate types in specificity order (BOOLEAN, BIGINT, DOUBLE, TIME, DATE, TIMESTAMP, VARCHAR and the user auto_type_candidates), date and timestamp format detection from separators and templates, leading-zero and exponent rules, refinement over the rest of the sample, and replacing types the user fixed. Inferred types must equal the reference for every file. Depends on: E21.9, E18. Tests: test/sql/copy/csv/test_date_sniffer.test, test/sql/copy/csv/test_double_sniffer.test, test/sql/copy/csv/test_auto_date.test, test/sql/copy/csv/csv_decimal_separator.test, test/sql/copy/csv/test_thousands_separator.test, test/sql/copy/csv/leading_zeros_autodetect.test, test/sql/copy/csv/integer_exponent.test, test/sql/copy/csv/plus_autodetect.test, test/sql/copy/csv/csv_dtypes.test. Done when: the named files pass unchanged.

- **E21.11** Upstream: src/execution/operator/csv_scanner/sniffer/header_detection.cpp, src/execution/operator/csv_scanner/sniffer/set_columns.cpp, src/include/duckdb/execution/operator/csv_scanner/set_columns.hpp, src/include/duckdb/execution/operator/csv_scanner/header_value.hpp. Loup: source/execution/operator/csv_scanner/sniffer/. Header versus first-row decision, generated names (column0, column00 by width), whitespace trim, normalize_names with keyword categories from E05, deduplication of names (_1, _2), header with user columns, and the header sniffing error. Depends on: E21.10, E05. Tests: test/sql/copy/csv/test_auto_detection_headers.test, test/sql/copy/csv/test_empty_header.test, test/sql/copy/csv/test_headers_12089.test, test/sql/copy/csv/column_names.test, test/sql/copy/csv/csv_names.test, test/sql/copy/csv/test_header_only.test, test/sql/copy/csv/test_big_header.test, test/sql/copy/csv/test_csv_duplicate_columns.test. Done when: the named files pass unchanged.

- **E21.12** Upstream: src/function/table/sniff_csv.cpp. Loup: source/function/table/sniff_csv.loup. The columns of sniff_csv (Delimiter, Quote, Escape, NewLineDelimiter, Comment, SkipRows, HasHeader, Columns, DateFormat, TimestampFormat, UserArguments, Prompt) with the Prompt string formatted exactly as the reference builds it. Depends on: E21.11, E20. Tests: test/sql/copy/csv/test_sniff_csv.test, test/sql/copy/csv/test_sniff_csv_options.test. Done when: the named files pass unchanged and sniff_csv() equals the reference for every file in data/csv (209 entries, compared by a script in tools/).

### E21.s5 · read_csv, parallel scan and errors (2027-12-08 to 2028-01-05)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.13 | read_csv, read_csv_auto and the CSV multi-file interface | feature | p1 | wi_BPA3F7GPNRJ8 |
| E21.14 | Parallel CSV scan: global state, thread boundaries and the validator | feature | p1 | wi_QQFNWD1TJR2K |
| E21.15 | CSV error handler and error messages | feature | p1 | wi_DAY3EYEEC61A |
| E21.16 | Rejects tables: store_rejects, reject_errors and reject_scans | feature | p1 | wi_WEDPZFCDPR3K |

- **E21.13** Upstream: src/function/table/read_csv.cpp, src/include/duckdb/function/table/read_csv.hpp, src/execution/operator/csv_scanner/table_function/csv_multi_file_info.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_multi_file_info.hpp, src/execution/operator/csv_scanner/table_function/csv_file_scanner.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_file_scanner.hpp, src/execution/operator/csv_scanner/scanner/csv_schema.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_schema.hpp. Loup: source/function/table/read_csv.loup, source/execution/operator/csv_scanner/table_function/. Named parameters, the replacement scan for .csv/.tsv/.csv.gz paths, bind with schema discovery across files (first file sniffed fully, later files matched with CSVSchema.SchemasMatch), projection pushdown, cardinality and progress, serialization of the bind data, COPY FROM bind. Depends on: E21.12, E21.17, E21.18, E20. Tests: test/sql/copy/csv/test_read_csv.test, test/sql/copy/csv/read_csv_variable.test, test/sql/copy/csv/read_csv_subquery.test, test/sql/copy/csv/test_replacement_scan_alias.test, test/sql/copy/csv/test_csv_projection_pushdown.test, test/sql/copy/csv/struct.test, test/sql/copy/csv/test_mismatch_schemas.test. Done when: the named files pass unchanged.

- **E21.14** Upstream: src/execution/operator/csv_scanner/table_function/global_csv_state.cpp, src/include/duckdb/execution/operator/csv_scanner/global_csv_state.hpp, src/execution/operator/csv_scanner/util/csv_validator.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_validator.hpp. Loup: source/execution/operator/csv_scanner/table_function/global_csv_state.loup. Handing out scanners per boundary across files, finishing files, and validating at the end that every thread started exactly where the previous one ended (otherwise the reference error asking for parallel=false); single-threaded fallback for quoted newlines. Depends on: E21.13, E09.s1. Tests: test/sql/copy/csv/parallel/, test/sql/copy/csv/test_parallel_nullpadding.test, test/sql/copy/csv/test_validator.test, test/sql/copy/csv/copy_disable_parallelism.test, test/sql/copy/csv/test_limit_spinlock.test_slow. Done when: the named files pass unchanged and the port of test/parallel_csv/test_parallel_csv.cpp (tests/unit/csv/parallel_csv.loup: every file of data/csv read with 1 and N threads gives the same result) passes.

- **E21.15** Upstream: src/execution/operator/csv_scanner/util/csv_error.cpp, src/include/duckdb/execution/operator/csv_scanner/csv_error.hpp. Loup: source/execution/operator/csv_scanner/util/csv_error.loup. Every CSVError kind (cast, too many/few columns, unterminated quotes, invalid unicode, line too long, sniffing, header sniffing, null padding) with the reference texts, including the original line, the parser options dump and the line number, which in parallel scans is computed from lines per boundary once earlier boundaries are done; ignore_errors. Depends on: E21.8, E02. Tests: test/sql/copy/csv/csv_error_message.test, test/sql/copy/csv/test_errors.test_slow, test/sql/copy/csv/test_ignore_errors.test, test/sql/copy/csv/test_ignore_errors_end_of_chunk.test, test/sql/copy/csv/inconsistent_cells_error.test, test/sql/copy/csv/csv_line_too_long.test, test/sql/copy/csv/test_cast_error.test_slow, test/sql/copy/csv/test_csv_error_message_type.test, test/sql/copy/csv/test_missing_row.test. Done when: the named files pass unchanged.

- **E21.16** Upstream: src/execution/operator/persistent/csv_rejects_table.cpp, src/include/duckdb/execution/operator/persistent/csv_rejects_table.hpp. Loup: source/execution/operator/persistent/csv_rejects_table.loup. Temporary rejects tables created on first use, user-named tables, rejects_limit, the columns and enum values of both tables, scan and file ids that increase per query. Depends on: E21.15, E06, E16. Tests: test/sql/copy/csv/rejects/. Done when: the named directory passes unchanged.

### E21.s6 · Multi-file framework, globbing and hive partitions (2028-01-06 to 2028-02-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.17 | MultiFileFunction: the generic multi-file table function and reader states | feature | p1 | wi_B75QGRB8TYH4 |
| E21.18 | Multi-file reader: bind, options, virtual columns and union_by_name | feature | p1 | wi_ND6F4B67YNJV |
| E21.19 | Multi-file column mapper: schema evolution, nested mapping and filter casts | feature | p1 | wi_6XSSFAXT4KT4 |
| E21.20 | File lists and globbing | feature | p1 | wi_4B2WDGAY7TTJ |
| E21.21 | Hive partitioning: path parsing, typing, filter pushdown and partition keys | feature | p1 | wi_VV2T00Y3P5AT |

- **E21.17** Upstream: src/common/multi_file/multi_file_function.cpp, src/include/duckdb/common/multi_file/multi_file_function.hpp, src/include/duckdb/common/multi_file/multi_file_states.hpp, src/include/duckdb/common/multi_file/multi_file_data.hpp, src/common/multi_file/base_file_reader.cpp, src/include/duckdb/common/multi_file/base_file_reader.hpp. Loup: source/common/multi_file/. The table function shared by CSV, JSON and Parquet (bind, COPY FROM bind, init global/local, scan, statistics, progress, cardinality, partition data, virtual columns, dynamic to_string), file opening ahead of the scan under the parallel lock, waiting on a file another thread opens, and the BaseFileReader interface (per E21.1). Depends on: E21.1, E09.s1, E20. Tests: test/sql/copy/csv/test_csv_projection_pushdown_glob.test, test/sql/copy/csv/csv_limit_copy.test. Done when: the named files pass unchanged with CSV; E22 and E23 build on it unchanged.

- **E21.18** Upstream: src/common/multi_file/multi_file_reader.cpp, src/include/duckdb/common/multi_file/multi_file_reader.hpp, src/include/duckdb/common/multi_file/multi_file_options.hpp, src/common/multi_file/union_by_name.cpp, src/include/duckdb/common/multi_file/union_by_name.hpp. Loup: source/common/multi_file/multi_file_reader.loup. Options filename, file_row_number, hive_partitioning, hive_types, hive_types_autocast, union_by_name; virtual columns filename/file_index/file_row_number; union type combination (maximum logical type per column, ordered by first appearance); reader pruning; the extended error that names the file and column on a cast failure. Depends on: E21.17. Tests: test/sql/copy/csv/test_union_by_name.test, test/sql/copy/csv/test_union_by_name_types.test, test/sql/copy/csv/union_by_name_many_files.test_slow, test/sql/copy/csv/recursive_csv_union_by_name.test, test/sql/copy/csv/test_filename_filter.test, test/sql/copy/csv/csv_hive_filename_union.test, test/sql/copy/csv/csv_dtypes_union_by_name.test. Done when: the named files pass unchanged.

- **E21.19** Upstream: src/common/multi_file/multi_file_column_mapper.cpp, src/include/duckdb/common/multi_file/multi_file_column_mapper.hpp. Loup: source/common/multi_file/multi_file_column_mapper.loup. Mapping global columns to each file by name or field id, recursively through STRUCT, LIST and MAP (defaults for missing fields, invalid map key defaults), cast expressions for type differences, constant columns (hive values, missing columns) evaluated against filters to skip whole files, and pushing filters through casts only where the cast preserves order. Depends on: E21.18, E07, E08. Tests: test/sql/copy/csv/test_glob_reorder_null.test, test/sql/copy/csv/test_glob_reorder_lineitem.test, test/sql/copy/csv/test_null_padding_union.test, test/parquet/test_parquet_schema.test. Done when: the named files pass unchanged and unit tests in tests/unit/multi_file/ cover each nested mapping case.

- **E21.20** Upstream: src/common/multi_file/multi_file_list.cpp, src/include/duckdb/common/multi_file/multi_file_list.hpp, src/include/duckdb/common/enums/file_glob_options.hpp. Loup: source/common/multi_file/multi_file_list.loup. Simple, lazy and glob file lists (expanded on demand, sorted as the reference sorts them), filter pushdown on file lists, directory and ** globs through the E01 file system, the home directory, empty-glob errors, and http(s)/s3 paths failing with the reference error for a missing httpfs (out of scope, D1). Depends on: E21.17, E01. Tests: test/sql/copy/csv/glob/, test/sql/copy/csv/auto_glob_directory.test, test/sql/copy/csv/csv_glob_fallback.test, test/sql/copy/csv/recursive_read_csv.test, test/sql/copy/csv/csv_home_directory.test, test/sql/copy/csv/unicode_filename.test, test/sql/copy/csv/test_glob_type.test. Done when: the named files pass unchanged.

- **E21.21** Upstream: src/common/hive_partitioning.cpp, src/include/duckdb/common/hive_partitioning.hpp. Loup: source/common/hive_partitioning.loup. Parsing key=value path segments (escaping, NULL as __HIVE_DEFAULT_PARTITION__), auto-detection of partitioning and of hive types, pruning file lists by filters on partition columns, and the HivePartitionedColumnData that computes partition keys for PARTITION_BY writes. Depends on: E21.20, E04. Tests: test/sql/copy/csv/csv_hive.test, test/sql/copy/partitioned/hive_filter_pushdown.test, test/sql/copy/partitioned/hive_partitioned_auto_detect.test_slow, test/sql/copy/partitioned/hive_partition_case_insensitive_column.test, test/sql/copy/partitioned/hive_partition_join_pushdown.test, test/sql/copy/hive_types.test_slow. Done when: the named files pass unchanged.

### E21.s7 · COPY, CSV writer and EXPORT (2028-02-03 to 2028-03-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.22 | COPY statement binding, copy-function framework and COPY ... (FORMAT blob) | feature | p1 | wi_5KRYB5MT2PXZ |
| E21.23 | CSV writer and the write_csv copy function | feature | p1 | wi_HFKGDANTE1D9 |
| E21.24 | COPY TO file: partitioned, per-thread and rotated output (PhysicalCopyToFile) | feature | p1 | wi_QXGD89PVDZT1 |
| E21.25 | Order-preserving batched COPY (PhysicalBatchCopyToFile) | feature | p1 | wi_7CM1HWWWD6S7 |
| E21.26 | EXPORT DATABASE and IMPORT DATABASE | feature | p1 | wi_Q71WDXBPY522 |
| E21.27 | COPY FROM DATABASE | feature | p2 | wi_F73PP1KVNH3J |
| E21.28 | Compressed CSV input and output (gzip, zstd) | feature | p2 | wi_140GS6X934SW |

- **E21.22** Upstream: src/function/copy_function.cpp, src/include/duckdb/function/copy_function.hpp, src/function/copy_blob.cpp, src/execution/physical_plan/plan_copy_to_file.cpp, src/include/duckdb/common/enums/copy_option_mode.hpp, src/include/duckdb/common/enums/copy_overwrite_mode.hpp. Loup: source/function/copy_function.loup. COPY table/query TO and COPY table FROM, format from the option or the file extension (with the reference error for known-but-not-loaded formats), option lists and validation per function, PARTITION_BY/PER_THREAD_OUTPUT/FILE_SIZE_BYTES/USE_TMP_FILE/OVERWRITE/APPEND/RETURN_FILES/RETURN_STATS binding, choosing the batched or plain copy operator, and the blob copy format. Depends on: E07, E05, E06. Tests: test/sql/copy/csv/test_copy.test, test/sql/copy/csv/test_copy_default.test, test/sql/copy/csv/copy_expression.test, test/sql/copy/csv/csv_external_access.test, test/sql/copy/copy_blob.test, test/sql/copy/format_uuid.test. Done when: the named files pass unchanged.

- **E21.23** Upstream: src/common/csv_writer.cpp, src/include/duckdb/common/csv_writer.hpp, src/function/table/copy_csv.cpp. Loup: source/common/csv_writer.loup, source/function/table/copy_csv.loup. Quoting rules (RequiresQuotes against delimiter, quote, newline, null string; force_quote columns and *), escape doubling, header, prefix/suffix, new_line, dateformat/timestampformat casts before writing, per-thread buffers flushed in order, batch prepare/flush, file rotation hooks, compression by extension. Output byte-identical to the reference. Depends on: E21.22, E21.2, E18. Tests: test/sql/copy/csv/test_force_quote.test, test/sql/copy/csv/test_export_force_quotes.test, test/sql/copy/csv/test_prefix_suffix.test, test/sql/copy/csv/write_header_default.test, test/sql/copy/csv/tsv_copy.test, test/sql/copy/csv/csv_roundtrip_single_null.test, test/sql/copy/csv/test_copy_null.test, test/sql/copy/csv/test_export_not_null.test, test/sql/copy/csv/test_csv_timestamp_tz.test. Done when: the named files pass unchanged and a COPY of every TPC-H SF0.1 table is byte-identical to the reference output.

- **E21.24** Upstream: src/execution/operator/persistent/physical_copy_to_file.cpp, src/include/duckdb/execution/operator/persistent/physical_copy_to_file.hpp, src/common/filename_pattern.cpp, src/include/duckdb/common/filename_pattern.hpp. Loup: source/execution/operator/persistent/physical_copy_to_file.loup, source/common/filename_pattern.loup. PARTITION_BY into hive directories (write_partition_columns, partition size limits), PER_THREAD_OUTPUT, FILE_SIZE_BYTES rotation, FILENAME_PATTERN with {i} and {uuid} (legacy serialization kept), OVERWRITE/OVERWRITE_OR_IGNORE/APPEND checks on directories, write to a tmp file and rename, RETURN_FILES and RETURN_STATS result rows. Depends on: E21.22, E21.21, E09. Tests: test/sql/copy/partitioned/hive_partitioned_write.test, test/sql/copy/partitioned/hive_partition_append.test, test/sql/copy/partitioned/hive_partition_escape.test, test/sql/copy/partitioned/hive_partitioning_overwrite.test, test/sql/copy/partitioned/skip_partition_column_writes.test, test/sql/copy/file_size_bytes.test, test/sql/copy/per_thread_output.test, test/sql/copy/return_files.test, test/sql/copy/return_stats.test, test/sql/copy/tmp_file.test, test/sql/copy/csv/copy_to_overwrite.test, test/sql/copy/csv/overwrite/. Done when: the named files pass unchanged.

- **E21.25** Upstream: src/execution/operator/persistent/physical_batch_copy_to_file.cpp, src/include/duckdb/execution/operator/persistent/physical_batch_copy_to_file.hpp. Loup: source/execution/operator/persistent/physical_batch_copy_to_file.loup. Collecting batches by batch index, repartitioning them to the function's desired batch size, preparing batches in parallel tasks and flushing them in order under the memory limit, with file rotation for row_groups_per_file and FILE_SIZE_BYTES. Depends on: E21.24, E09. Tests: test/sql/copy/csv/batched_write/, test/sql/copy/row_groups_per_file.test, test/sql/copy/file_size_bytes_large.test_slow. Done when: the named files pass unchanged and output row order equals the source order.

- **E21.26** Upstream: src/execution/operator/persistent/physical_export.cpp, src/include/duckdb/execution/operator/persistent/physical_export.hpp, src/execution/physical_plan/plan_export.cpp. Loup: source/execution/operator/persistent/physical_export.loup. Tables ordered by foreign-key dependencies, sanitized file names, schema.sql in the naive catalog order (schemas, types, sequences, tables, views, macros, indexes) and load.sql with the COPY statements written exactly as the reference writes them; IMPORT DATABASE runs both through the import_database pragma of E20. Depends on: E21.22, E06, E20, E07. Tests: test/sql/export/. Done when: test/sql/export (22, with test/sql/export/parquet once E23 is in) passes unchanged and schema.sql/load.sql are byte-identical to the reference for the same database.

- **E21.27** Upstream: src/execution/operator/persistent/physical_copy_database.cpp, src/include/duckdb/execution/operator/persistent/physical_copy_database.hpp, src/execution/physical_plan/plan_copy_database.cpp. Loup: source/planner/binder/statement/bind_copy_database.loup. COPY FROM DATABASE a TO b (SCHEMA) and (DATA): create the catalog entries in dependency order, then INSERT ... SELECT per table, with the errors for copying into the same or a read-only database. Depends on: E21.26, E13, E07. Tests: test/sql/copy_database/. Done when: test/sql/copy_database (11) passes unchanged.

- **E21.28** Loup: source/execution/operator/csv_scanner/buffer_manager/csv_file_handle.loup. compression auto/gzip/zstd/none, detection from .gz/.zst extensions and magic bytes, multi-member gzip and BGZF, no seeking (so buffers are kept) and progress from compressed bytes; COPY TO with compression or a .gz/.zst file name. gzip goes through the compressed file system of E02; the zstd file system is registered by the Parquet extension (extension/parquet/zstd_file_system.cpp, E23), as in the reference, both over the codecs of E29. Depends on ask A3. Depends on: E02, E23, E29, E21.3. Tests: test/sql/copy/csv/csv_write_gz.test_slow, test/sql/copy/csv/csv_write_zstd.test_slow, test/sql/copy/csv/test_copy_gzip.test, test/sql/copy/csv/test_lineitem_gz.test, test/sql/copy/csv/test_bgzf_read.test, test/sql/copy/csv/zstd_fs.test, test/sql/copy/csv/zstd_crash.test, test/sql/copy/csv/test_compression_flag.test, test/sql/copy/csv/test_big_compressed.test_slow, test/sql/copy/csv/test_partition_compression.test, test/sql/copy/partitioned/hive_partition_compression.test. Done when: the named files pass unchanged and gzip/zstd output decompresses with the reference.

### E21.s8 · Tests, sweeps and measurement (2028-03-03 to 2028-03-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E21.29 | Unit tests for the CSV reader and multi-file framework | task | p1 | wi_812NW0N1S3F7 |
| E21.30 | test/sql/copy/csv passes unchanged | task | p1 | wi_TD4R404CK7QD |
| E21.31 | test/sql/copy (outside csv and parquet), export and copy_database pass unchanged | task | p1 | wi_H74545Z9CF73 |
| E21.32 | CSV and COPY performance against the reference | task | p2 | wi_VY3A07RJMFV1 |
| E21.33 | Native leak and memory check of long CSV and COPY runs | task | p2 | wi_ZNKB4DTXK573 |
| E21.34 | If ask A8 is declined: gzip and zstd for CSV from source/lib | task | p3 | wi_4SVHWEABYGT9 |

- **E21.29** Loup: tests/unit/csv/, tests/unit/multi_file/. Unit tests where sqllogictest cannot reach: state-machine tables against reference dumps, values split across buffers at every offset, encoder carry-over bytes, boundary SetStart on adversarial quoting, column mapper cases, filename patterns, hive path parsing; the port of test/parallel_csv/test_parallel_csv.cpp. Depends on: E00. Tests: test/parallel_csv/test_parallel_csv.cpp. Done when: `loup test --strict tests/unit/csv tests/unit/multi_file` passes in CI.

- **E21.30** Run the whole CSV directory (299 files: 195 at the top and auto, afl, code_cov, duck_fuzz, glob, multidelimiter, overwrite, parallel, pollock, rejects, unquoted_escape, batched_write) including test_imdb.test (third_party/imdb, E35) and the TPC-H CSV tests. Depends on: E21.s2, E21.s3, E21.s4, E21.s5, E21.s6, E26. Tests: test/sql/copy/csv/, test/sql/copy/csv/afl/, test/sql/copy/csv/code_cov/, test/sql/copy/csv/duck_fuzz/, test/sql/copy/csv/pollock/, test/sql/copy/csv/test_imdb.test, test/sql/copy/csv/tpch_csv_sf01.test_slow, third_party/imdb/. Done when: every file in test/sql/copy/csv that the reference passes also passes under the Loup runner, with the scoreboard (E35) at 299 of 299.

- **E21.31** The 17 top-level files of test/sql/copy, test/sql/copy/partitioned (16), test/sql/export (22, its parquet subdirectory once E23 is in) and test/sql/copy_database (11). test/sql/copy/parquet is swept by E23 and test/sql/copy/encryption by E13/E33. Depends on: E21.s6, E21.s7, E23. Tests: test/sql/copy/partitioned/, test/sql/copy/*.test, test/sql/copy/*.test_slow, test/sql/export/, test/sql/copy_database/. Done when: the scoreboard (E35) shows every file in these directories passing.

- **E21.32** Run the CSV benchmarks under tools/bench (E35) on the same machine and thread count as reference DuckDB v1.5.6; profile and fix the scanner inner loop, casting and the writer until the target is met. Benchmarks: benchmark/csv/*.benchmark (read, sniffer, sniffer_quotes, projection_pushdown, null_padding, multiple_small_files, glob_reorder, ignore_errors), benchmark/tpch/csv/read_lineitem_csv.benchmark, benchmark/tpch/csv/write_lineitem_csv.benchmark, benchmark/tpch/csv/lineitem_csv_gzip.benchmark, benchmark/tpch/partition/partition_pushdown_csv.benchmark. Depends on: E21.30, E35. Done when: each named benchmark runs within 2x of the reference, and read_lineitem_csv within 1.5x.

- **E21.33** Under tools/leakcheck (E35): read_csv over 1,000 files in a loop, rejects tables, COPY TO with PARTITION_BY and file rotation, and EXPORT/IMPORT DATABASE of TPC-H SF1, each for 30 minutes. Depends on: E35, E21.30. Done when: no leaks are reported and resident memory stays flat after warm-up.

- **E21.34** Loup: source/lib/miniz/, source/lib/zstd/. Wire the source/lib codecs written by the E29 and E14 fallbacks into the compressed file system used by the CSV handle and the CSV writer; nothing CSV-specific changes. Depends on: E29, E14. Done when: E21.28 passes on them.

## E22 JSON extension on the runtime's JSON library

2027-10-04 to 2028-03-31 · `wi_BK4M6QHXYS9V`

### E22.s1 · JSON library adapter, common code, type and registration (2027-10-04 to 2027-11-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E22.1 | Loup design: the yyjson API over the runtime JSON document | task | p1 | wi_2Y6GHS9KZ08G |
| E22.2 | JSON adapter in source/lib/yyjson over the runtime library (replaces third_party/yyjson) | feature | p1 | wi_QNK311VSQNGF |
| E22.3 | JSON common code: paths, value printing and parse errors | feature | p1 | wi_W7MZ0FEDSP32 |
| E22.4 | JSON type, casts, macros, executors and extension registration | feature | p1 | wi_7H7HGCNXYG3N |

- **E22.1** Upstream: extension/json/include/json_common.hpp. Loup: docs/design/json.md. Map what DuckDB uses of yyjson onto the runtime library of ask A2: read-only documents whose values are read in place (arrays of value handles per chunk, not Loup objects per value), mutable documents for output, the per-chunk arena allocator (JSONAllocator) whose strings end up in string_t vectors, tags and subtypes (NOESC strings, SINT/UINT/REAL, RAW bignums), and read/write flags. yyjson is also used outside the extension (src/main/query_profiler.cpp, src/common/tree_renderer/json_tree_renderer.cpp, src/function/cast/variant/to_json.cpp, src/common/types/geometry_crs.cpp, src/common/arrow/arrow_type_extension.cpp, src/common/string_util.cpp, Parquet variant and geometry), so the adapter is a core library. Depends on ask A2. Depends on: E03, E00. Done when: the note is reviewed with the A2 owner, and the owners of E02, E18, E23 and E24 agree to use the adapter of E22.2.

- **E22.2** Upstream: third_party/yyjson. Loup: source/lib/yyjson/. Replaces the 9.5k-line yyjson by a thin adapter over the runtime JSON library (ask A2): read flags ALLOW_INF_AND_NAN, ALLOW_TRAILING_COMMAS, BIGNUM_AS_RAW, STOP_WHEN_DONE and INSITU, write flags ALLOW_INF_AND_NAN and PRETTY (two-space indent as yyjson prints it), read error codes and byte positions (UNEXPECTED_END, UNEXPECTED_CHARACTER, UNEXPECTED_CONTENT), object iteration in document order with duplicate keys kept, and the yyjson number printing (shortest round trip, integers exact). Depends on ask A2. Depends on: E22.1, E32. Tests: test/sql/json/test_json_bool.test, test/sql/json/test_json_empty_object.test. Done when: unit tests in tests/unit/json/ give the same documents, errors and printed text as yyjson for the corpus in data/json and the JSONTestSuite cases, and the named files pass.

- **E22.3** Upstream: extension/json/json_common.cpp, extension/json/include/json_common.hpp, extension/json/json_enums.cpp, extension/json/include/json_enums.hpp. Loup: source/extension/json/json_common.loup. The JSONPath dialect ($.key, $."quoted key", [n], [#-n], wildcards .* and [*], recursive **) and JSON Pointer (/a/0), path validation at bind time with the reference error texts and caret positions, wildcard expansion order, value-to-string with truncation, parse error formatting with byte positions, and JSONAllocator. Depends on: E22.2. Tests: test/sql/json/scalar/test_json_path.test, test/sql/json/scalar/test_json_dot_syntax.test. Done when: the named files pass unchanged.

- **E22.4** Upstream: extension/json/json_extension.cpp, extension/json/include/json_extension.hpp, extension/json/json_functions.cpp, extension/json/include/json_functions.hpp, extension/json/include/json_executors.hpp. Loup: source/extension/json/json_extension.loup, source/extension/json/json_functions.loup. The JSON logical type (VARCHAR alias), VARCHAR to JSON validation casts and JSON[] list casts, the macros json_group_array/json_group_object/json_group_structure/json, the read_json replacement scan, copy functions json/ndjson/jsonl, and the unary/binary/many-path executors that every scalar function uses (constant paths parsed once at bind, list-of-paths variants). LOAD json is a no-op for the built-in (D7). Depends on: E22.3, E18, E24. Tests: test/sql/json/test_json_cast.test, test/sql/json/test_json_macros.test, test/sql/json/scalar/json_nested_casts.test, test/sql/json/test_json_persistence.test, test/sql/json/test_json_sqlite.test. Done when: the named files pass unchanged.

### E22.s2 · Scalar and table-in-out functions (2027-11-09 to 2027-12-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E22.5 | Extraction: json_extract, json_extract_string, ->, ->>, json_value, json_exists | feature | p1 | wi_Q3PDMPHNPB0H |
| E22.6 | Inspection: json_type, json_keys, json_array_length, json_valid, json_contains | feature | p1 | wi_WFSMTSFNKKQ6 |
| E22.7 | Creation: json_object, json_array, to_json, array_to_json, row_to_json and casts to JSON | feature | p1 | wi_KFKHFTMSR9J0 |
| E22.8 | json_merge_patch and json_pretty | feature | p2 | wi_B4X0VEM0NS68 |
| E22.9 | json_structure and the structure-to-type inference | feature | p1 | wi_F0HFP0H8T4C2 |
| E22.10 | json_transform, from_json and the JSON to any cast | feature | p1 | wi_66CJSCKQWZSN |
| E22.11 | json_each and json_tree | feature | p2 | wi_SKHBKS10ZF7G |

- **E22.5** Upstream: extension/json/json_functions/json_extract.cpp, extension/json/json_functions/json_value.cpp, extension/json/json_functions/json_exists.cpp. Loup: source/extension/json/json_functions/. Aliases json_extract_path and json_extract_path_text, integer arguments as array indexes, list of paths returning lists, wildcard paths, json_value returning NULL for objects and arrays. Depends on: E22.4. Tests: test/sql/json/scalar/test_json_extract.test, test/sql/json/scalar/test_json_arrow_expr.test, test/sql/json/scalar/test_json_value.test, test/sql/json/scalar/test_json_exists.test. Done when: the named files pass unchanged.

- **E22.6** Upstream: extension/json/json_functions/json_type.cpp, extension/json/json_functions/json_keys.cpp, extension/json/json_functions/json_array_length.cpp, extension/json/json_functions/json_valid.cpp, extension/json/json_functions/json_contains.cpp. Loup: source/extension/json/json_functions/. Type names (BIGINT, UBIGINT, DOUBLE, VARCHAR, OBJECT, ARRAY, BOOLEAN, NULL), json_contains with its recursive object/array containment rules, path variants of each. Depends on: E22.4. Tests: test/sql/json/scalar/test_json_type.test, test/sql/json/scalar/test_json_keys.test, test/sql/json/scalar/test_json_array_length.test, test/sql/json/scalar/test_json_valid.test, test/sql/json/scalar/test_json_contains.test. Done when: the named files pass unchanged.

- **E22.7** Upstream: extension/json/json_functions/json_create.cpp. Loup: source/extension/json/json_functions/json_create.loup. Values of every logical type into JSON (decimals and hugeints as numbers, doubles shortest, NaN/Infinity, blobs and bits as strings, UNION as its member, MAP with non-VARCHAR keys, nested LIST/ARRAY/STRUCT, JSON inputs embedded raw), the ANY to JSON cast, and the output text identical to the reference byte for byte. Depends on: E22.4, E32. Tests: test/sql/json/scalar/test_json_create.test, test/sql/json/test_json_export.test. Done when: the named files pass unchanged.

- **E22.8** Upstream: extension/json/json_functions/json_merge_patch.cpp, extension/json/json_functions/json_pretty.cpp. Loup: source/extension/json/json_functions/. RFC 7396 merge patch over any number of arguments (NULL handling as the reference), pretty printing with the yyjson indent. Depends on: E22.4. Tests: test/sql/json/scalar/test_json_merge_patch.test, test/sql/json/scalar/test_json_pretty.test. Done when: the named files pass unchanged.

- **E22.9** Upstream: extension/json/json_functions/json_structure.cpp, extension/json/include/json_structure.hpp. Loup: source/extension/json/json_functions/json_structure.loup. Structure nodes with per-type descriptions and counts, merging nodes, candidate types for strings (dates and timestamps from format lists, numbers when convert_strings_to_integers), and StructureToType: maximum_depth, map inference (map_inference_threshold, field_appearance_threshold, struct/map similarity), duplicate-key handling, inconsistent structures to JSON. Inferred types must equal the reference. Depends on: E22.4, E18. Tests: test/sql/json/scalar/test_json_structure.test, test/sql/json/issues/map_inference_threshold_internal_exception.test. Done when: the named files pass unchanged.

- **E22.10** Upstream: extension/json/json_functions/json_transform.cpp, extension/json/include/json_transform.hpp. Loup: source/extension/json/json_functions/json_transform.loup. Transforming JSON values into any type (numbers with strict and lenient casts, decimals, strings with date/timestamp formats, objects to STRUCT and MAP, arrays to LIST and ARRAY, UNION by member, raw JSON), error_duplicate_key/error_missing_key/error_unknown_key with the reference messages, and the cast used by JSON::type casts and by read_json. Depends on: E22.9. Tests: test/sql/json/scalar/test_json_transform.test, test/sql/json/scalar/test_json_icu.test. Done when: the named files pass unchanged.

- **E22.11** Upstream: extension/json/json_functions/json_table_in_out.cpp. Loup: source/extension/json/json_functions/json_table_in_out.loup. Table in-out functions with the SQLite column set (key, value, type, atom, id, parent, fullkey, path) and the virtual columns json and root, optional path argument, recursion order and ids as SQLite numbers them. Depends on: E22.4, E20. Tests: test/sql/json/table/test_json_table_in_out.test_slow. Done when: the named file passes unchanged.

### E22.s3 · read_json and COPY (2027-12-15 to 2028-01-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E22.12 | JSON reader: buffers, format detection and NDJSON/array parsing | feature | p1 | wi_D7WYAHQ2WJY8 |
| E22.13 | read_json options, scan state and the JSON multi-file interface | feature | p1 | wi_0YH223VHRPGG |
| E22.14 | read_json, read_ndjson, read_json_auto, read_json_objects and schema auto-detection | feature | p1 | wi_F8Y5PFSGRACA |
| E22.15 | COPY TO and FROM JSON | feature | p1 | wi_XDYF1GGD8W7M |

- **E22.12** Upstream: extension/json/json_reader.cpp, extension/json/include/json_reader.hpp. Loup: source/extension/json/json_reader.loup. Buffered reading with a remainder carried to the next buffer, seek and no-seek paths (pipes and compressed files), detection of format (newline_delimited, array, unstructured) and records from the first buffer, splitting objects across buffers, maximum_object_size, per-line parse errors with line numbers, ignore_errors, progress. Depends on ask A2 (streaming parse). Depends on: E22.2, E21.s6, E01. Tests: test/sql/json/table/read_json_objects.test, test/sql/json/table/json_empty_array.test, test/sql/json/issues/large_quoted_string_constant.test, test/sql/json/issues/read_json_memory_usage.test. Done when: the named files pass unchanged.

- **E22.13** Upstream: extension/json/json_multi_file_info.cpp, extension/json/include/json_multi_file_info.hpp, extension/json/include/json_reader_options.hpp, extension/json/json_scan.cpp, extension/json/include/json_scan.hpp. Loup: source/extension/json/json_multi_file_info.loup, source/extension/json/json_scan.loup. Every read_json option (format, records, columns, sample_size, maximum_depth, dateformat, timestampformat, convert_strings_to_integers, map_inference_threshold, field_appearance_threshold, maximum_object_size, ignore_errors, compression), COPY FROM json options, the global and local scan states, projection pushdown into nested structs, max threads per file, cardinality. Depends on: E22.12, E21.s6. Tests: test/sql/json/table/json_multi_file_reader.test, test/sql/json/table/multi_file_hang.test, test/sql/json/table/auto_glob_directory.test, test/sql/json/table/test_json_nested_struct_projection_pushdown.test, test/sql/json/test_json_struct_projection_pushdown.test_slow. Done when: the named files pass unchanged.

- **E22.14** Upstream: extension/json/json_functions/read_json.cpp, extension/json/json_functions/read_json_objects.cpp. Loup: source/extension/json/json_functions/read_json.loup. Sampling sample_size records across files (stopping per file as the reference does), merging structures and removing duplicate struct keys, union_by_name, the auto variants, the read_json_objects family that returns raw JSON. Inferred schemas equal to the reference. Depends on: E22.13, E22.9, E22.10. Tests: test/sql/json/table/read_json.test, test/sql/json/table/read_json_auto.test_slow, test/sql/json/table/read_json_dates.test, test/sql/json/table/read_json_union.test, test/sql/json/table/read_json_many_files.test_slow, test/sql/json/table/read_json_unnest_heterogeneous_struct.test. Done when: the named files pass unchanged.

- **E22.15** Upstream: extension/json/json_functions/copy_json.cpp. Loup: source/extension/json/json_functions/copy_json.loup. COPY TO rewrites the query into a to_json projection (with strftime for dateformat and timestampformat) written by the CSV writer of E21 with quoting off; ARRAY true sets the prefix, suffix and separator; unsupported options fail with the reference message. Output byte-identical to the reference. COPY FROM json goes through read_json. Depends on: E22.7, E22.14, E21.s7. Tests: test/sql/json/test_json_copy.test_slow, test/sql/json/test_json_copy_tpch.test_slow, test/sql/json/tpch_round_trip.test_slow. Done when: the named files pass unchanged and a COPY TO json of every TPC-H SF0.1 table is byte-identical to the reference output.

### E22.s4 · Plan and SQL serialization (2028-01-20 to 2028-02-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E22.16 | JSON serializer and deserializer | feature | p2 | wi_728DGQVQTDY3 |
| E22.17 | json_serialize_sql, json_deserialize_sql, json_execute_serialized_sql, json_serialize_plan | feature | p2 | wi_6ACE0ZZ4N3JF |

- **E22.16** Upstream: extension/json/json_serializer.cpp, extension/json/include/json_serializer.hpp, extension/json/json_deserializer.cpp, extension/json/include/json_deserializer.hpp, extension/json/serialize_json.cpp. Loup: source/extension/json/json_serializer.loup, source/extension/json/json_deserializer.loup. The Serializer/Deserializer implementation that writes the generated serialization of E05/E02 as JSON (skip_if_null, skip_if_empty, nested lists and pairs), with the field order of the reference. Depends on: E22.2, E02, E05. Tests: test/sql/json/test_json_serialize_sql.test. Done when: serializing the parsed statements of test/sql/json/test_json_serialize_sql.test gives the reference JSON text.

- **E22.17** Upstream: extension/json/json_functions/json_serialize_sql.cpp, extension/json/json_functions/json_serialize_plan.cpp. Loup: source/extension/json/json_functions/. SQL to JSON AST and back (format options skip_null, skip_empty, skip_default, format), the pragma and table function that execute serialized SQL, and logical plan serialization with the optimizer option, with the reference error objects for parse and bind failures. Depends on: E22.16, E07, E08. Tests: test/sql/json/test_json_serialize_sql.test, test/sql/json/test_json_serialize_plan.test. Done when: the named files pass unchanged.

### E22.s5 · Tests, sweeps and measurement (2028-02-25 to 2028-03-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E22.18 | Number and string fidelity against the reference | task | p1 | wi_SQTGESSK0Y0K |
| E22.19 | Unit tests for the JSON adapter and extension | task | p1 | wi_GT88F1W07QR5 |
| E22.20 | test/sql/json passes unchanged | task | p1 | wi_QWAR6T8CBSW8 |
| E22.21 | JSON performance against the reference | task | p2 | wi_MH7NKQRNCG3K |
| E22.22 | Native leak check of long JSON runs | task | p2 | wi_C0FDHWXGZJ43 |
| E22.23 | If ask A7 is declined: JSON reader in source/lib/json | feature | p3 | wi_AY6D3HHCGH95 |
| E22.24 | If ask A7 is declined: mutable document and writer in source/lib/json | feature | p3 | wi_VDZYDXEBTYVD |
| E22.25 | If ask A7 is declined: incremental NDJSON and split-array parsing in source/lib/json | feature | p3 | wi_YKYW5TSQABRC |

- **E22.18** Loup: tests/unit/json/fidelity.loup. Integers beyond 64 bits and decimals keep their source text where the reference does (BIGNUM_AS_RAW), doubles parse and print exactly as yyjson (shortest round trip, exponent format), string escaping and \u handling identical, invalid UTF-8 rejected with the same error. A corpus generated by the reference build (tools/) is compared byte for byte. Depends on ask A2 (exact numbers). Depends on: E22.2, E32. Done when: the corpus comparison has no differences.

- **E22.19** Loup: tests/unit/json/. Where sqllogictest cannot reach: adapter read and write flags, error positions, the path parser, buffer splitting of NDJSON and arrays at every offset, arena allocator reuse across chunks. Depends on: E22.2, E22.12, E00. Done when: `loup test --strict tests/unit/json` passes in CI.

- **E22.20** All 85 files: test/sql/json/scalar (18), table (13), issues (39) and the 15 at the top, including the TPC-H round trips (E26). Files elsewhere that require json (test/sql/pragma/profiling, test/sql/types/variant, test/sql/copy/csv) are swept by their owners. Depends on: E22.s1, E22.s2, E22.s3, E22.s4, E26. Tests: test/sql/json/, test/sql/json/issues/, test/sql/json/test_json_tpch_sf001.test_slow, test/sql/json/test_json_tpch_sf01.test_slow. Done when: the scoreboard (E35) shows 85 of 85.

- **E22.21** Run benchmark/micro/json/inconsistent_schema.benchmark and a read_json/COPY TO json of TPC-H SF1 lineitem (NDJSON, added under tools/bench) against reference DuckDB v1.5.6 on the same machine and threads; profile the adapter and the transform path. Depends on: E22.20, E35. Done when: each runs within 2x of the reference.

- **E22.22** Under tools/leakcheck (E35): read_json over many NDJSON files with ignore_errors, json_transform and to_json over TPC-H SF1 in a loop for 30 minutes; arena allocators must release per chunk. Depends on: E35, E22.20. Done when: no leaks are reported and resident memory stays flat after warm-up.

- **E22.23** Loup: source/lib/json/reader.loup. A one-pass parser into a compact read-only tree with values read in place, the yyjson flags of E22.2, exact numbers (raw bignums), duplicate keys kept in order, and errors with byte offsets. Depends on: E32. Done when: E22.2 passes over it instead of the runtime library.

- **E22.24** Loup: source/lib/json/writer.loup. Mutable documents built value by value, compact and pretty writing with escaping as yyjson, shortest-round-trip doubles and NaN/Infinity. Depends on: E22.23, E32. Done when: E22.7 and E22.18 pass over it.

- **E22.25** Loup: source/lib/json/stream.loup. Stop-when-done parsing of one value from a buffer and resumable parsing of top-level arrays split across buffers, as read_json needs. Depends on: E22.23. Done when: E22.12 passes over it.

## E23 Parquet extension: Thrift codec, reader, writer

2027-10-04 to 2028-05-26 · `wi_VC4MPDSYN4DM`

### E23.s1 · Design, Thrift codec and Parquet format types (2027-10-04 to 2027-11-05)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.1 | Loup design: Parquet reader and writer architecture | task | p1 | wi_CQS7M5T1RT0P |
| E23.2 | Thrift compact protocol codec in Loup (replaces third_party/thrift) | feature | p1 | wi_2APPYFA0V83E |
| E23.3 | Parquet format types generated from parquet.thrift (generated) | feature | p1 | wi_BFWG2J2H2AEE |
| E23.4 | Thrift file transport, read-ahead buffers and prefetching | feature | p1 | wi_DF6DPNZPF8Z3 |

- **E23.1** Upstream: extension/parquet/include/column_reader.hpp, extension/parquet/include/column_writer.hpp, extension/parquet/include/parquet_reader.hpp, extension/parquet/include/parquet_writer.hpp. Loup: source/extension/parquet/. Decide how the C++ template families (TemplatedColumnReader<VALUE, CONVERSION>, CallbackColumnReader<PARQUET, DUCKDB, FUNC>, StandardColumnWriter<SRC, TGT, OP>, NumericStatisticsState<SRC, T, OP>) become Loup generics that still lower to tight per-type loops, and how the virtual ColumnReader and ColumnWriter trees become Loup interfaces. Fix the ownership of page and dictionary buffers (strings longer than 12 bytes point into them), bounds-checked ByteBuffer reads without a check per value in hot loops, how readers fill E03 vectors over runtime tables (ask A1), and the threading model of the scan (row groups as parallel scan units, one file handle per reader). Depends on: E03, E09, E21. Done when: the design note is reviewed and a prototype INTEGER/VARCHAR reader built on it reads data/parquet-testing/lineitem-top10000.gzip.parquet with results equal to the reference.

- **E23.2** Upstream: third_party/thrift/. Loup: source/lib/thrift/compact_protocol.loup. Replaces the Thrift C++ library: only the compact protocol over an in-memory or file transport, no binary protocol and no RPC. Zigzag varints, short and long field headers (field-id deltas), booleans folded into the field type nibble, list/set/map headers, skip() of unknown fields and nested structs, string and container size limits and the recursion limit of 64, with TProtocolException messages that reach DuckDB errors unchanged. Depends on: E02. Tests: test/parquet/invalid_parquet.test, test/parquet/parquet_fuzzer_issues.test, test/sql/copy/parquet/afl.test. Done when: tests/unit/parquet/thrift encodes and decodes every compact-protocol type against byte vectors produced by the reference build, and the named tests pass unchanged.

- **E23.3** Upstream: third_party/parquet/. Loup: source/extension/parquet/format/parquet_types.loup. Generated, not hand-ported: a Loup generator (tools/codegen/thrift_to_loup.loup, D12) reads third_party/parquet/parquet.thrift (1,326 lines) and emits Loup structs, unions and enums with isset flags, read and write over E23.2, and printTo strings identical to the Thrift-generated code (parquet_metadata() and error messages print them). This replaces parquet_types.cpp and parquet_types.h (13.4k generated lines). Fields are written in field-id order as the Thrift generator does; unknown fields are skipped on read. Depends on: E00, E23.2. Done when: FileMetaData, PageHeader, BloomFilterHeader and FileCryptoMetaData of every file in data/parquet-testing decode, and re-encoding a footer written by the reference yields identical bytes.

- **E23.4** Upstream: extension/parquet/include/thrift_tools.hpp, extension/parquet/include/resizable_buffer.hpp. Loup: source/extension/parquet/thrift_tools.loup, source/extension/parquet/resizable_buffer.loup. ThriftFileTransport over the caching file handle: ReadHead registration and merging of nearby ranges, prefetch of whole column chunks of a row group, the settings disable_parquet_prefetching and prefetch_all_parquet_files; ByteBuffer and ResizeableBuffer with checked reads that raise the reference's "Out of buffer" errors on truncated data. Depends on: E01, E02. Tests: test/parquet/prefetching.test. Done when: prefetching.test passes and, with file-handle logging on, reading lineitem from Parquet issues the same number of read requests as the reference.

### E23.s2 · Decoding: levels, encodings and the column reader core (2027-11-06 to 2027-12-09)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.5 | RLE/bit-packing hybrid and bit unpacking | feature | p1 | wi_XNG4325VVCYJ |
| E23.6 | Dictionary decoder and filtering on the dictionary | feature | p1 | wi_2J84CM0N714P |
| E23.7 | Delta and byte-stream-split decoders | feature | p1 | wi_127NAEZET6EZ |
| E23.8 | ColumnReader core: pages, levels, decompression and skipping | feature | p1 | wi_S97TYZ6GZYXK |

- **E23.5** Upstream: extension/parquet/include/decode_utils.hpp, extension/parquet/include/parquet_rle_bp_decoder.hpp, extension/parquet/include/parquet_rle_bp_encoder.hpp, extension/parquet/decoder/rle_decoder.cpp. Loup: source/extension/parquet/decode_utils.loup, source/extension/parquet/rle_bp.loup, source/extension/parquet/decoder/rle_decoder.loup. Bit unpacking for widths 0 to 64 (aligned groups through the E14 bitpacking primitives, the tail one value at a time), ULEB128 and zigzag varints, the hybrid run decoder used for definition and repetition levels, dictionary indices and RLE boolean pages, and the encoder producing the same run boundaries as upstream (byte compatibility). Widths above the maximum raise the reference's error text. Depends on: E14. Tests: test/parquet/corrupted_bitwidth.test, test/sql/copy/parquet/rle_bool.test. Done when: unit tests in tests/unit/parquet/rle round-trip against reference byte vectors and the named tests pass unchanged.

- **E23.6** Upstream: extension/parquet/decoder/dictionary_decoder.cpp. Loup: source/extension/parquet/decoder/dictionary_decoder.loup. PLAIN_DICTIONARY and RLE_DICTIONARY pages: the dictionary page becomes a reusable DuckDB dictionary vector so pages emit dictionary vectors without copying; table filters are evaluated once on the dictionary and rows whose index fails are skipped; out-of-range indices raise the reference error. Depends on: E03, E23.5. Tests: test/sql/copy/parquet/alltypes-dictionaries.test, test/sql/copy/parquet/parquet_fixed_length_blob_dict.test, test/parquet/constant_dictionary_vector_parquet.test, test/parquet/constant_dictionary_vector_parquet.test_slow. Done when: the named tests pass unchanged.

- **E23.7** Upstream: extension/parquet/decoder/delta_binary_packed_decoder.cpp, extension/parquet/decoder/delta_length_byte_array_decoder.cpp, extension/parquet/decoder/delta_byte_array_decoder.cpp, extension/parquet/include/parquet_dbp_decoder.hpp, extension/parquet/decoder/byte_stream_split_decoder.cpp, extension/parquet/include/parquet_bss_decoder.hpp. Loup: source/extension/parquet/decoder/. DELTA_BINARY_PACKED (blocks, miniblocks, per-miniblock bit widths, int32 wrap-around), DELTA_LENGTH_BYTE_ARRAY, DELTA_BYTE_ARRAY (prefix plus suffix, also for FIXED_LEN_BYTE_ARRAY and UUID), BYTE_STREAM_SPLIT for FLOAT, DOUBLE and fixed-width types; skipping inside each encoding. Depends on: E23.5. Tests: test/parquet/delta_encoding, test/sql/copy/parquet/delta_byte_array.test, test/sql/copy/parquet/byte_stream_split.test, test/parquet/dbp_small_decimal.test, test/sql/copy/parquet/parquet_encoding_skip.test. Done when: the named tests pass unchanged.

- **E23.8** Upstream: extension/parquet/column_reader.cpp. Loup: source/extension/parquet/column_reader.loup. The page loop: page headers, dictionary pages, DATA_PAGE and DATA_PAGE_V2 (levels stored uncompressed, is_compressed flag), definition and repetition levels, pending skips, page skipping from page statistics, encrypted page reads (E23.36) and the CreateReader dispatch per logical type. Page decompression through the runtime codecs: GZIP, SNAPPY, ZSTD, LZ4_RAW and BROTLI only; any other codec (including legacy LZ4) raises "Unsupported compression codec ... Supported options are uncompressed, brotli, gzip, lz4_raw, snappy or zstd" with the Thrift enum name. Depends on: E29, ask A3, E23.3, E23.4, E23.5. Tests: test/parquet/test_parquet_reader_compression.test, test/parquet/concatenated_gzip_members.test, test/parquet/parquet_null_compressed_materialization.test_slow, test/sql/copy/parquet/test_parquet_gzip.test, test/sql/copy/parquet/parquet_zstd.test. Done when: the named tests pass unchanged.

### E23.s3 · Column readers per type (2027-12-10 to 2028-01-12)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.9 | Numeric, boolean and null column readers | feature | p1 | wi_BWQXDBXCEY6K |
| E23.10 | Temporal and FLOAT16 conversions | feature | p1 | wi_ND9ZCF7PMAPQ |
| E23.11 | Decimal, interval and UUID readers | feature | p1 | wi_GWBC4BMGREX6 |
| E23.12 | String and blob reader | feature | p1 | wi_DGAZDHBEH8S5 |
| E23.13 | List and struct readers | feature | p1 | wi_NM0BHZ3HQ88P |
| E23.14 | Column schema, expression and virtual-column readers | feature | p1 | wi_33D3VANMDD5J |

- **E23.9** Upstream: extension/parquet/include/reader/templated_column_reader.hpp, extension/parquet/include/reader/callback_column_reader.hpp, extension/parquet/include/reader/boolean_column_reader.hpp, extension/parquet/include/reader/null_column_reader.hpp. Loup: source/extension/parquet/reader/. PLAIN decoding of INT32, INT64, FLOAT and DOUBLE into every DuckDB integer width (signed and unsigned from converted and logical types), the callback reader that converts each value, bit-packed PLAIN booleans and RLE booleans, and all-NULL columns; plain skip for each. Depends on: E23.8. Tests: test/sql/copy/parquet/parquet_nan.test, test/sql/copy/parquet/test_parquet_null.test, test/sql/copy/parquet/test_parquet_scan.test, test/sql/copy/parquet/parquet2.test. Done when: the named tests pass unchanged.

- **E23.10** Upstream: extension/parquet/parquet_timestamp.cpp, extension/parquet/parquet_float16.cpp. Loup: source/extension/parquet/parquet_timestamp.loup, source/extension/parquet/parquet_float16.loup. INT96 Impala timestamps (Julian day plus nanoseconds), TIMESTAMP in millis, micros and nanos with isAdjustedToUTC selecting TIMESTAMP WITH TIME ZONE, TIME, TIME_NS and TIMETZ in each unit, DATE, and FLOAT16 to FLOAT including subnormals, infinities and NaN; out-of-range values fail as in the reference. Depends on: E03, E23.9. Tests: test/parquet/timens_parquet.test, test/parquet/timetz_parquet.test, test/sql/copy/parquet/timetz_parquet.test, test/sql/copy/parquet/timestamp_s.test, test/sql/copy/parquet/timezone.test, test/sql/copy/parquet/parquet_arrow_timestamp.test, test/sql/copy/parquet/parquet_pandas_date.test, test/sql/copy/parquet/float16.test, test/sql/copy/parquet/hive_timestamps.test. Done when: the named tests pass unchanged.

- **E23.11** Upstream: extension/parquet/reader/decimal_column_reader.cpp, extension/parquet/include/parquet_decimal_utils.hpp, extension/parquet/include/reader/interval_column_reader.hpp, extension/parquet/include/reader/uuid_column_reader.hpp. Loup: source/extension/parquet/reader/. DECIMAL from INT32, INT64, FIXED_LEN_BYTE_ARRAY and BYTE_ARRAY (big-endian two's complement of any length) into int16 to hugeint, and into DOUBLE when the precision exceeds 38; the 12-byte INTERVAL (months, days, milliseconds); 16-byte UUID. Depends on: E03, E23.9. Tests: test/sql/copy/parquet/test_parquet_decimal.test, test/sql/copy/parquet/bigdecimal.test, test/sql/copy/parquet/decimal_filter.test, test/sql/copy/parquet/fixed.test. Done when: the named tests pass unchanged.

- **E23.12** Upstream: extension/parquet/reader/string_column_reader.cpp. Loup: source/extension/parquet/reader/string_column_reader.loup. BYTE_ARRAY and FIXED_LEN_BYTE_ARRAY into VARCHAR or BLOB: UTF-8 verification with the reference error text, binary_as_string, strings that reference the page buffer instead of copying (the buffer stays alive with the vector), embedded NUL bytes. Depends on: E03, E23.8. Tests: test/sql/copy/parquet/parquet_blob.test, test/sql/copy/parquet/parquet_blob_string.test, test/sql/copy/parquet/parquet2strings.test, test/sql/copy/parquet/parquet_nullbyte.test, test/parquet/parquet_long_string_stats.test. Done when: the named tests pass unchanged.

- **E23.13** Upstream: extension/parquet/reader/list_column_reader.cpp, extension/parquet/reader/struct_column_reader.cpp. Loup: source/extension/parquet/reader/list_column_reader.loup, source/extension/parquet/reader/struct_column_reader.loup. Lists assembled from repetition levels (three-level, legacy two-level and repeated-field layouts, MAP as a list of key/value structs), NULL versus empty lists, struct children kept aligned, struct skipping and projection pushdown into struct fields. Depends on: E23.8. Tests: test/sql/copy/parquet/parquet_list.test, test/sql/copy/parquet/test_parquet_nested.test, test/sql/copy/parquet/struct_column_reader_skip.test, test/sql/copy/parquet/struct_skip_pushdown_null.test, test/sql/copy/parquet/parquet_1618_struct_strings.test. Done when: the named tests pass unchanged.

- **E23.14** Upstream: extension/parquet/parquet_column_schema.cpp, extension/parquet/reader/expression_column_reader.cpp, extension/parquet/reader/row_number_column_reader.cpp. Loup: source/extension/parquet/parquet_column_schema.loup, source/extension/parquet/reader/. The ParquetColumnSchema tree (max define and repeat levels, type info, field ids), the expression reader that applies casts while reading (schema evolution and the schema parameter), and the file_row_number virtual column. Depends on: E23.8. Tests: test/sql/copy/parquet/parquet_row_number.test, test/sql/copy/parquet/parquet_virtual_columns.test, test/sql/copy/parquet/parquet_virtual_file_row_number.test, test/sql/copy/parquet/parquet_schema_evolution.test. Done when: the named tests pass unchanged.

### E23.s4 · File reader, read_parquet, statistics and metadata (2028-01-13 to 2028-02-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.15 | ParquetReader: footer, schema derivation and type mapping (single file of 1,618 lines) | feature | p1 | wi_83NEDJHYGKB6 |
| E23.16 | ParquetReader scan: row groups, filter pushdown, prefetch and metadata cache | feature | p1 | wi_DDC1R13QSZGE |
| E23.17 | Statistics: Parquet min/max to DuckDB statistics | feature | p1 | wi_92T6Y89ERY23 |
| E23.18 | Bloom filters: split-block filters, XXH64, probing and writing | feature | p1 | wi_WV5RZ6ADF5RR |
| E23.19 | read_parquet: multi-file integration, options and serialization | feature | p1 | wi_AM3KX2F7DDQH |
| E23.20 | Parquet metadata table functions | feature | p1 | wi_XCPKTDW2DT7S |

- **E23.15** Upstream: extension/parquet/parquet_reader.cpp. Loup: source/extension/parquet/parquet_reader.loup. One upstream file; its scan half is E23.16. Here: footer parsing (PAR1 and PARE magic, footer length checks, with the reference error for each corrupt layout in test/sql/copy/parquet/broken), and the Parquet schema tree to DuckDB types: converted and logical types, legacy list and map layouts, INT96, decimals, unsigned, UUID, JSON, ENUM, GEOMETRY and VARIANT detection, duplicate and case-insensitive names, field ids. Depends on: E23.3, E23.14. Tests: test/sql/copy/parquet/broken_parquet.test, test/sql/copy/parquet/test_parquet_duplicate_columns.test, test/sql/copy/parquet/parquet_13053_duplicate_column_names.test, test/sql/copy/parquet/enum_converted_type.test, test/sql/copy/parquet/incorrect_converted_type.test, test/parquet/test_parquet_schema.test, test/sql/copy/parquet/parquet_schema_num_children_fix.test, test/parquet/test_legacy_empty_pandas_parquet.test. Done when: the named tests pass unchanged and DESCRIBE of every file in data/parquet-testing equals the reference.

- **E23.16** Upstream: extension/parquet/parquet_file_metadata_cache.cpp, extension/parquet/include/parquet_reader.hpp. Loup: source/extension/parquet/parquet_reader.loup, source/extension/parquet/parquet_file_metadata_cache.loup. The scan half of parquet_reader.cpp (its lines are counted in E23.15): row-group selection and pruning by statistics and bloom filters, adaptive filter order, late materialisation, the per-chunk Scan loop, partition statistics, string and float filter checks; the metadata cache (parquet_metadata_cache, invalidated when the file changes). Depends on: E23.15, E23.17, E09. Tests: test/sql/copy/parquet/test_parquet_filter_pushdown.test, test/sql/copy/parquet/parquet_expression_filter.test, test/sql/copy/parquet/parquet_late_materialization.test, test/sql/copy/parquet/parquet_metadata_cache.test, test/sql/copy/parquet/parquet_glob_cache.test, test/sql/copy/parquet/parquet_filter_bug1391.test, test/sql/copy/parquet/test_parallel_many_row_groups.test, test/sql/copy/parquet/parquet_count_star.test, test/sql/copy/parquet/parquet_parallel_limit.test_slow. Done when: the named tests pass unchanged.

- **E23.17** Upstream: extension/parquet/parquet_statistics.cpp. Loup: source/extension/parquet/parquet_statistics.loup. Statistics (min_value/max_value and the legacy min/max with their sort order, null_count) per type into DuckDB statistics; stats that the reference distrusts are dropped (legacy signed-order strings, NaN in float stats, invalid UTF-8); shredded VARIANT statistics. The bloom-filter half of this file is E23.18. Depends on: E14, E23.15. Tests: test/sql/copy/parquet/test_parquet_stats.test, test/sql/copy/parquet/parquet_stats.test, test/sql/copy/parquet/corrupt_stats.test, test/sql/copy/parquet/parquet_corrupt_stats.test, test/sql/copy/parquet/parquet_no_stats.test, test/sql/copy/parquet/invalid_utf8_stats.test, test/sql/copy/parquet/timestamp_ms_stats.test, test/sql/copy/parquet/copy_ninf_stats.test, test/sql/copy/parquet/shredded_variant_stats.test, test/parquet/parquet_stats_function.test, test/parquet/min_max_long_varchar_22515.test, test/sql/copy/parquet/multi_file. Done when: the named tests pass unchanged.

- **E23.18** Upstream: extension/parquet/include/parquet_statistics.hpp. Loup: source/extension/parquet/parquet_bloom_filter.loup, source/lib/xxhash/xxh64.loup. ParquetBloomFilter (split-block, 8 salts, 32-byte blocks): reading BloomFilterHeader and bitset, probing equality and IN filters with XXH64 of the PLAIN encoding of the constant, sizing from bloom_filter_false_positive_ratio, writing (write_bloom_filter; never for encrypted files), and parquet_bloom_probe. Upstream takes XXH64 from the bundled zstd; here it comes from the runtime's zstd if A3 exposes it, otherwise a small Loup port in source/lib/xxhash. Depends on: E23.17, E23.28. Tests: test/sql/copy/parquet/bloom_filters.test. Done when: bloom_filters.test passes unchanged and bloom filters written by Loup are bit-identical to the reference's for the same data.

- **E23.19** Upstream: extension/parquet/parquet_multi_file_info.cpp, extension/parquet/serialize_parquet.cpp. Loup: source/extension/parquet/parquet_multi_file_info.loup, source/extension/parquet/serialize_parquet.loup. read_parquet and parquet_scan over the E21 multi-file reader: the options binary_as_string, file_row_number, schema, encryption_config, can_have_nan, explicit_cardinality, union_by_name, hive_partitioning and filename; schema unification across files, virtual and row-id columns, partition statistics, cardinality and progress. serialize_parquet.cpp is generated upstream by scripts/generate_serialization.py; here by the E00 generator. Depends on: E21, E00, E23.16. Tests: test/sql/copy/parquet/read_parquet_parameter.test, test/sql/copy/parquet/parquet_union_by_name.test, test/sql/copy/parquet/parquet_hive.test, test/sql/copy/parquet/parquet_hive2.test, test/sql/copy/parquet/parquet_hive_empty.test, test/sql/copy/parquet/parquet_hive_null.test, test/sql/copy/parquet/parquet_filename.test, test/sql/copy/parquet/parquet_filename_filter.test, test/parquet/test_filename_column.test, test/sql/copy/parquet/parquet_glob.test_slow, test/sql/copy/parquet/union_by_name_hive_partitioning.test, test/sql/copy/parquet/recursive_parquet_union_by_name.test, test/sql/copy/parquet/multi_file_conversion_error.test, test/sql/copy/parquet/attach_parquet.test. Done when: the named tests pass unchanged.

- **E23.20** Upstream: extension/parquet/parquet_metadata.cpp. Loup: source/extension/parquet/parquet_metadata.loup. parquet_metadata, parquet_schema, parquet_kv_metadata, parquet_file_metadata, parquet_bloom_probe and parquet_full_metadata: the same columns, column order and string renderings (Thrift printTo of enums, logical types and statistics, geospatial bbox and types). Depends on: E23.15, E23.18, E20. Tests: test/sql/copy/parquet/parquet_metadata.test, test/sql/copy/parquet/file_metadata.test, test/sql/copy/parquet/metadata_full.test, test/sql/copy/parquet/kv_metadata.test, test/sql/copy/parquet/parquet_metadata_blob.test, test/sql/copy/parquet/describe_parquet.test, test/sql/copy/parquet/parquet_metadata_glob.test_slow. Done when: the named tests pass unchanged.

### E23.s5 · Writer (2028-02-15 to 2028-03-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.21 | ColumnWriter core: levels, writer dispatch and page compression | feature | p1 | wi_7PJPCXDV1EBN |
| E23.22 | Encoders: delta binary packed, delta length byte array, byte stream split | feature | p1 | wi_FKBKMM20QPNS |
| E23.23 | Primitive column writer: pages, dictionary pages, data page v1 and v2 | feature | p1 | wi_JR03ANCCTGH6 |
| E23.24 | Typed column writer: per-type write operators and encoding choice | feature | p1 | wi_5QMZ0GQ08PAB |
| E23.25 | Boolean, decimal and enum writers | feature | p1 | wi_NRW9GCA4KNR6 |
| E23.26 | List, array and struct writers | feature | p1 | wi_SSCBKGR3DBP6 |
| E23.27 | Write statistics per type | feature | p1 | wi_5SD6HSB86X5P |
| E23.28 | ParquetWriter: schema, row groups, footer and written statistics | feature | p1 | wi_X0C76P68FS8R |
| E23.29 | COPY TO parquet, extension registration and settings | feature | p1 | wi_P2R6AZ3R6RER |
| E23.30 | ZSTD file system for .zst files | feature | p2 | wi_626RN77ZQ82C |

- **E23.21** Upstream: extension/parquet/column_writer.cpp. Loup: source/extension/parquet/column_writer.loup. Creation of the writer tree per DuckDB type, definition and repetition levels for nested data, NULL handling, NaN-equal float wrappers for dictionary hashing, and page compression with the runtime codecs (SNAPPY default, GZIP, ZSTD with compression_level, LZ4_RAW, BROTLI) producing the same bytes as the reference's bundled libraries at the same settings. Depends on: E29, ask A3, E23.3, E23.5. Tests: test/sql/copy/parquet/parquet_write_codecs.test, test/sql/copy/parquet/writer/parquet_write_compression_level.test, test/sql/copy/parquet/writer/parquet_zstd_sequence.test_slow. Done when: the named tests pass unchanged and every codec's output is byte-identical to the reference.

- **E23.22** Upstream: extension/parquet/include/parquet_dbp_encoder.hpp, extension/parquet/include/parquet_dlba_encoder.hpp, extension/parquet/include/parquet_bss_encoder.hpp. Loup: source/extension/parquet/encoder/. DELTA_BINARY_PACKED (the reference's block and miniblock sizes, min-delta and per-miniblock bit-width selection), DELTA_LENGTH_BYTE_ARRAY and BYTE_STREAM_SPLIT, byte-identical to the reference. Depends on: E23.5. Tests: test/parquet/bss_roundtrip.test_slow, test/parquet/dbp_small_decimal.test. Done when: unit tests in tests/unit/parquet/encoders match reference bytes and the named tests pass.

- **E23.23** Upstream: extension/parquet/writer/primitive_column_writer.cpp. Loup: source/extension/parquet/writer/primitive_column_writer.loup. Page splitting at the reference's page size limit, page headers with CRC absent as upstream, dictionary page flush, DATA_PAGE versus DATA_PAGE_V2 (parquet_version V1/V2), column chunk metadata (offsets, sizes, encodings list and encoding stats). Depends on: E23.21. Tests: test/parquet/parquet_version.test, test/sql/copy/parquet/writer/row_group_size_bytes.test, test/sql/copy/parquet/writer/parquet_large_blobs.test_slow. Done when: the named tests pass unchanged.

- **E23.24** Upstream: extension/parquet/include/writer/templated_column_writer.hpp, extension/parquet/include/writer/parquet_write_operators.hpp. Loup: source/extension/parquet/writer/templated_column_writer.loup, source/extension/parquet/writer/parquet_write_operators.loup. StandardColumnWriter: dictionary building bounded by dictionary_size_limit, string_dictionary_page_size_limit and dictionary_compression_ratio_threshold, then the fallback encoding per type and Parquet version (PLAIN, DELTA_BINARY_PACKED, DELTA_LENGTH_BYTE_ARRAY, BYTE_STREAM_SPLIT); operators for integers, hugeint and uhugeint, floats, timestamps (s, ms, ns), TIMETZ, INTERVAL, UUID, strings, blobs and geometry WKB. Depends on: E23.22, E23.23. Tests: test/sql/copy/parquet/dictionary_compression_ratio_threshold.test, test/sql/copy/parquet/writer/parquet_write_hugeint.test, test/sql/copy/parquet/writer/parquet_write_uhugeint.test, test/sql/copy/parquet/writer/parquet_write_interval.test, test/sql/copy/parquet/writer/parquet_write_uuid.test, test/sql/copy/parquet/writer/parquet_write_timestamp.test, test/sql/copy/parquet/writer/parquet_write_date.test, test/sql/copy/parquet/writer/parquet_write_signed.test, test/sql/copy/parquet/writer/parquet_write_unsigned.test, test/sql/copy/parquet/writer/parquet_write_strings.test, test/sql/copy/parquet/writer/parquet_write_strings_v1.test, test/sql/copy/parquet/writer/parquet_write_string_distinct.test, test/sql/copy/parquet/writer/parquet_timetz_roundtrip.test. Done when: the named tests pass unchanged.

- **E23.25** Upstream: extension/parquet/writer/boolean_column_writer.cpp, extension/parquet/writer/decimal_column_writer.cpp, extension/parquet/writer/enum_column_writer.cpp. Loup: source/extension/parquet/writer/. Bit-packed booleans, DECIMAL as INT32/INT64 or FIXED_LEN_BYTE_ARRAY by width, ENUM as a dictionary of the enum strings. Depends on: E23.23. Tests: test/sql/copy/parquet/writer/parquet_write_booleans.test, test/sql/copy/parquet/writer/parquet_write_decimals.test, test/sql/copy/parquet/writer/parquet_write_enums.test, test/sql/copy/parquet/parquet_enum_test.test, test/sql/copy/parquet/writer/list_of_bools.test_slow. Done when: the named tests pass unchanged.

- **E23.26** Upstream: extension/parquet/writer/list_column_writer.cpp, extension/parquet/writer/array_column_writer.cpp, extension/parquet/writer/struct_column_writer.cpp. Loup: source/extension/parquet/writer/. Three-level list layout, MAP as key_value, fixed-size ARRAY written as a list, NULL and empty lists, struct children. Depends on: E23.21. Tests: test/sql/copy/parquet/writer/write_list.test, test/sql/copy/parquet/writer/write_map.test, test/sql/copy/parquet/writer/write_struct.test, test/sql/copy/parquet/writer/write_complex_nested.test, test/sql/copy/parquet/writer/test_parquet_write_complex.test, test/sql/copy/parquet/writer/write_big_list.test_slow, test/sql/copy/parquet/parquet_write_repeated_lists.test. Done when: the named tests pass unchanged.

- **E23.27** Upstream: extension/parquet/include/writer/parquet_write_stats.hpp. Loup: source/extension/parquet/writer/parquet_write_stats.loup. min and max in Parquet byte order per type, truncation of long string min/max (with the is_min_value_exact and is_max_value_exact flags), NaN handling (can_have_nan), null_count, UUID statistics and geospatial statistics (bbox, geometry types). Depends on: E23.24. Tests: test/sql/copy/parquet/writer/write_stats_big_string.test, test/sql/copy/parquet/writer/write_stats_min_max.test_slow, test/sql/copy/parquet/writer/write_stats_null_count.test. Done when: the named tests pass unchanged and column statistics in footers equal the reference's.

- **E23.28** Upstream: extension/parquet/parquet_writer.cpp. Loup: source/extension/parquet/parquet_writer.loup. DuckDB to Parquet type mapping, schema elements with field ids, preprocessing transforms, row-group flush with offset validation, the footer (created_by "DuckDB version v1.5.6 (build 069cc9f9b5)" so files are byte-identical, kv_metadata, GeoParquet metadata), bloom-filter buffering, and the statistics unifiers behind RETURN_STATS. Encrypted files cap row groups at 32767. Depends on: E23.21, E23.27. Tests: test/sql/copy/parquet/writer/test_parquet_write.test, test/sql/copy/parquet/writer/parquet_test_all_types.test, test/sql/copy/parquet/writer/skip_empty_write.test, test/sql/copy/parquet/writer/writer_round_trip.test_slow, test/sql/copy/return_stats.test. Done when: the named tests pass unchanged and, for the same data and options, files are byte-identical to the reference (E23.39).

- **E23.29** Upstream: extension/parquet/parquet_extension.cpp, extension/parquet/parquet_field_id.cpp. Loup: source/extension/parquet/parquet_extension.loup, source/extension/parquet/parquet_field_id.loup. The parquet copy function: bind of every option (row_group_size, row_group_size_bytes, row_groups_per_file, compression/codec, compression_level, field_ids, kv_metadata, encryption_config, dictionary and bloom options, parquet_version, geoparquet_version, shredding), the select step that casts unsupported or lossy types, sink/combine/finalize, batch prepare and flush, file rotation, serialize and deserialize; FIELD_IDS parsing; the replacement scan for .parquet paths; PRAGMA add_parquet_key; the extension settings binary_as_string, disable_parquet_prefetching, prefetch_all_parquet_files, parquet_metadata_cache and enable_geoparquet_conversion. LOAD parquet is a no-op for the built-in (D7). Depends on: E21, E24, E23.28. Tests: test/sql/copy/parquet/writer/parquet_write_field_id.test, test/sql/copy/parquet/copy_option_suggestion.test, test/sql/copy/parquet/copy_option_non_foldable.test, test/sql/copy/parquet/copy_option_prepared.test, test/sql/copy/parquet/infer_copy_format.test, test/sql/copy/parquet/case_insensitive_replacement.test, test/sql/copy/parquet/replacement_scan_custom_extension.test, test/sql/copy/parquet/partition_by_bind_issues.test, test/sql/copy/parquet/parquet_copy_type_mismatch.test, test/sql/copy/parquet/parquet_copy_failure_cleans_up.test, test/sql/copy/parquet/copy_preserve_order.test_slow, test/sql/copy/row_groups_per_file.test, test/sql/copy/file_size_bytes.test. Done when: the named tests pass unchanged.

- **E23.30** Upstream: extension/parquet/zstd_file_system.cpp. Loup: source/extension/parquet/zstd_file_system.loup. Upstream registers the zstd compressed file system from the Parquet extension: streaming read and write of .zst files (CSV, JSON) through the runtime zstd streaming API, with the library's minimum, maximum and default levels. Depends on: E02, E29, ask A3. Tests: test/sql/copy/csv/zstd_fs.test, test/sql/copy/csv/zstd_crash.test, test/sql/copy/csv/csv_write_zstd.test_slow. Done when: the named tests pass unchanged.

### E23.s6 · GeoParquet, VARIANT and encryption (2028-03-20 to 2028-04-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.31 | GeoParquet metadata and GEOMETRY columns | feature | p2 | wi_PGZKPKQDE1SM |
| E23.32 | VARIANT reader: binary decoding | feature | p2 | wi_1NCBWA8QC3EX |
| E23.33 | VARIANT reader: shredded values | feature | p2 | wi_ZPY29V89A22Y |
| E23.34 | VARIANT writer: shredding analysis and the SHREDDING option | feature | p2 | wi_N50R4DDA4T8H |
| E23.35 | VARIANT writer: conversion to the Parquet variant binary | feature | p2 | wi_7BEGQZJQM2FQ |
| E23.36 | Parquet modular encryption (AES-GCM) | feature | p2 | wi_D91RAA2NQNGT |
| E23.37 | Drop the unused header parquet_support.hpp | task | p4 | wi_ZW2KD23M8FW6 |

- **E23.31** Upstream: extension/parquet/parquet_geometry.cpp. Loup: source/extension/parquet/parquet_geometry.loup. The "geo" key-value metadata, read and written as JSON (upstream uses yyjson; here the runtime JSON library), for geoparquet_version NONE, V1, V2 and BOTH: bbox, geometry_types, CRS conversion; WKB into GEOMETRY, the native Parquet GEOMETRY and GEOGRAPHY logical types, enable_geoparquet_conversion. Depends on: E03, ask A2, E23.28. Tests: test/geoparquet. Done when: test/geoparquet passes unchanged and the "geo" metadata written equals the reference's byte for byte.

- **E23.32** Upstream: extension/parquet/reader/variant_column_reader.cpp, extension/parquet/reader/variant/variant_binary_decoder.cpp. Loup: source/extension/parquet/reader/variant/. The Parquet VARIANT binary format: metadata dictionary, primitive headers, short strings, objects with variable field-id and offset widths, arrays, decimals and timestamps of every unit, the legacy encoding, and bounds checks that reject malicious input with the reference errors. Upstream keeps a yyjson document handle in the decoder; no JSON is needed here. Depends on: E03, E23.13. Tests: test/parquet/variant/variant_basic.test, test/parquet/variant/variant_legacy_encoding.test, test/parquet/variant/variant_malicious.test, test/parquet/variant/variant_invalid_type.test, test/parquet/variant/variant_small_decimal.test, test/parquet/variant/variant_nanos_tz.test, test/parquet/variant/variant_snowflake_test.test. Done when: the named tests pass unchanged.

- **E23.33** Upstream: extension/parquet/reader/variant/variant_shredded_conversion.cpp. Loup: source/extension/parquet/reader/variant/variant_shredded_conversion.loup. Merging typed_value and value columns for fully and partially shredded primitives, objects and arrays, and the bytes_to_variant scalar function. Depends on: E23.32. Tests: test/parquet/variant/variant_shredded.test, test/parquet/variant/variant_partially_shredded.test, test/parquet/variant/variant_shredded_nested.test, test/parquet/variant/variant_all_types_shredded.test, test/parquet/variant/variant_list_shredding.test, test/parquet/variant/variant_list_of_struct_shredding.test, test/parquet/variant/variant_list_of_struct_partial_shredding.test, test/parquet/variant/variant_bytes_to_variant.test, test/parquet/variant/variant_filtering.test, test/parquet/variant/variant_stats_propagation.test. Done when: the named tests pass unchanged.

- **E23.34** Upstream: extension/parquet/include/writer/variant_column_writer.hpp, extension/parquet/writer/variant/analyze_variant.cpp, extension/parquet/parquet_shredding.cpp. Loup: source/extension/parquet/writer/variant/, source/extension/parquet/parquet_shredding.loup. Analysis of the values of a VARIANT column to choose a shredded type (or the type given by the SHREDDING copy option), the writer tree for metadata, value and typed_value groups, required-field marking. Depends on: E23.26. Tests: test/parquet/variant/variant_basic_shredded_writing.test, test/parquet/variant/variant_write_partially_shredded.test, test/parquet/variant/variant_shredding_reanalysis_bug.test, test/parquet/variant/variant_shredding_required_fields.test, test/parquet/variant/variant_shred_unsigned_types.test. Done when: the named tests pass unchanged.

- **E23.35** Upstream: extension/parquet/writer/variant/convert_variant.cpp. Loup: source/extension/parquet/writer/variant/convert_variant.loup. DuckDB VARIANT to Parquet variant metadata and value bytes (header byte widths, primitive encodings, objects sorted by key, arrays), writing shredded typed_value columns and missing fields, and the variant_to_parquet_variant function. Depends on: E23.34. Tests: test/parquet/variant/variant_basic_writing.test, test/parquet/variant/variant_to_parquet_variant.test, test/parquet/variant/variant_roundtrip.test_slow, test/parquet/variant/variant_blob_roundtrip.test, test/parquet/variant/variant_json_copy.test, test/parquet/variant/variant_comparison.test. Done when: the named tests pass unchanged and written variant bytes equal the reference's.

- **E23.36** Upstream: extension/parquet/parquet_crypto.cpp. Loup: source/extension/parquet/parquet_crypto.loup. AES_GCM_V1 encrypted footer and column modules: module types and page ordinals in the AAD, nonce and length framing, encryption_config with footer_key, PRAGMA add_parquet_key with 16-, 24- or 32-byte and base64 keys, PARE files, Arrow-compatible files. Without httpfs the reference reads with its built-in AES but refuses to write ("DuckDB currently has a read-only crypto module loaded...") unless force_mbedtls_unsafe is set: keep that behaviour so the error tests match. Only AES_GCM_V1 is supported in v1.5.6: files using AES_GCM_CTR_V1 are rejected ("File '%s' is encrypted with AES_GCM_CTR_V1, but only AES_GCM_V1 is supported"), so no AES-CTR is needed here. Depends on ask A4 (AES-GCM from the runtime). Depends on: ask A4, E33, E02, E23.8, E23.28. Tests: test/parquet/encrypted_parquet.test, test/sql/copy/parquet/encryption, test/sql/copy/parquet/parquet_encryption.test, test/sql/copy/parquet/parquet_encryption_tpch.test_slow, test/sql/copy/parquet/parquet_debug_use_openssl.test. Done when: the named tests pass unchanged (those that require httpfs are skipped as upstream does) and files written with force_mbedtls_unsafe decrypt in the reference and the reverse.

- **E23.37** Upstream: extension/parquet/include/parquet_support.hpp. Loup: none. A leftover (Velox dwio StripeStreams) that no file includes and that does not compile; nothing to port. Listed so coverage is complete. Done when: confirmed unused in v1.5.6 (no include anywhere upstream).

### E23.s7 · Tests, conformance and performance (2028-04-23 to 2028-05-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E23.38 | Unit tests for the Parquet codecs and encodings | task | p1 | wi_63MR7D5ASEK6 |
| E23.39 | Byte-compatibility harness for Parquet files | task | p1 | wi_YG6WFMHRXQ1M |
| E23.40 | test/parquet passes unchanged (54 files) | task | p1 | wi_R4KCYSYEB551 |
| E23.41 | test/sql/copy/parquet reader and option files pass unchanged (145 files) | task | p1 | wi_39TP0PWWHJM7 |
| E23.42 | test/sql/copy/parquet/writer and batched_write pass unchanged (52 files) | task | p1 | wi_V4T1EQE39A7B |
| E23.43 | test/geoparquet passes unchanged (8 files) | task | p2 | wi_J6ETPTCP0BN9 |
| E23.44 | Cross-suite: files that require parquet elsewhere (152 files) | task | p2 | wi_MEYXTHJT6ZH0 |
| E23.45 | Performance: TPC-H SF1 on Parquet and Parquet read/write benchmarks | task | p2 | wi_3J7DYBD0WM26 |
| E23.46 | Native leak check of long-running Parquet paths | task | p2 | wi_9P1N631HRF5Z |
| E23.47 | If ask A8 is declined: Snappy, LZ4 block and Brotli in source/lib | task | p3 | wi_G22FT00Z0VNG |
| E23.48 | If ask A7 is declined: GeoParquet metadata through source/lib/json | task | p3 | wi_YRRK892KHCT0 |
| E23.49 | If ask A9 is declined: AES-GCM for Parquet encryption from E33 | task | p3 | wi_MGD733Y3D000 |

- **E23.38** Loup: tests/unit/parquet/. Unit tests where sqllogictest cannot see the bytes: Thrift compact protocol, RLE/bit-packing, delta and byte-stream-split encoders and decoders, bloom filter and XXH64, decimal byte arrays, VARIANT binary, encryption module framing; golden vectors produced by the reference build (E00). Depends on: E00. Done when: the unit tests run in CI and cover every encoding, codec and Thrift type the extension uses.

- **E23.39** Loup: tests/compat/parquet/. Write the same data with Loup and the reference over a matrix of options (each codec, parquet_version V1/V2, row group sizes, dictionary thresholds, bloom filters, all types including nested, GEOMETRY and VARIANT) and compare bytes; read every file in data/parquet-testing with both and compare results and parquet_metadata(). Depends on: E00. Tests: test/parquet/test_parquet_reader.test_slow. Done when: every cell of the matrix is byte-identical and every data/parquet-testing file reads identically.

- **E23.40** Tests: test/parquet. Sweep of the Parquet extension's own suite, including test/parquet/variant (28) and test/parquet/delta_encoding. Depends on: E23.s3, E23.s4, E23.s5, E23.s6. Done when: all 54 files pass unchanged under the Loup runner (httpfs-only files skip as upstream).

- **E23.41** Tests: test/sql/copy/parquet, test/sql/copy/parquet/multi_file, test/sql/copy/parquet/encryption. The 141 top-level files plus multi_file (3) and encryption (1); aws/httpfs files skip as upstream. Depends on: E23.s4, E21. Done when: every file passes unchanged under the Loup runner.

- **E23.42** Tests: test/sql/copy/parquet/writer, test/sql/copy/parquet/batched_write. Writer (43) and batched write (9), including the TPC-H/TPC-DS round trips and memory-limited writes. Depends on: E23.s5, E26. Done when: every file passes unchanged under the Loup runner.

- **E23.43** Tests: test/geoparquet. Depends on: E23.31. Done when: all 8 files pass unchanged.

- **E23.44** Tests: test/sql/export/parquet, test/sql/export/parquet_export.test, test/sql/copy/partitioned, test/sql/types, test/sql/storage. The 152 files outside test/parquet, test/sql/copy/parquet and test/geoparquet that say require parquet (storage 41, copy 36, types 11, export 10, issues 6, json, function, tpch, logging ...); they belong to other epics' sweeps, here they are tracked for Parquet regressions. Depends on: E23.40, E23.41, E23.42. Done when: every one of them that passes on the reference passes under the Loup runner.

- **E23.45** Tests: benchmark/tpch/sf1-parquet, benchmark/parquet, benchmark/tpch/parquet, benchmark/micro/copy. Run with the E35 benchmark runner on the same machine and thread count as the reference. Depends on: E35. Done when: TPC-H SF1 on Parquet (22 queries) total time within 2x of reference DuckDB v1.5.6, and dictionary_read, write_lineitem_parquet and from_parquet_*_row_groups each within 2x.

- **E23.46** Loup: tests/leak/parquet/. tools/leakcheck (E35) over repeated read_parquet of every data/parquet-testing file, COPY TO parquet loops with each codec, encrypted read/write, the metadata cache on and off, and cancelled scans. Depends on: E35. Done when: no growth in native memory after warm-up over 1,000 iterations.

- **E23.47** Upstream: third_party/snappy/, third_party/lz4/, third_party/brotli/. Loup: source/lib/snappy/, source/lib/lz4/, source/lib/brotli/. Parquet needs only the Snappy raw format, the LZ4 block format (LZ4_RAW) and Brotli with its static dictionary (a data table converted from third_party/brotli); encoders byte-identical to the bundled libraries at DuckDB's settings. gzip and zstd fall back through E29. Depends on: E29. Done when: E23.8 and E23.21 tests pass on these codecs.

- **E23.48** Loup: source/extension/parquet/parquet_geometry.loup. GeoParquet reads and writes its "geo" metadata with the JSON library that E22 writes under source/lib/json when A7 is declined; output byte-identical (key order, number formatting). Depends on: E22. Done when: E23.31 passes on it.

- **E23.49** Loup: source/extension/parquet/parquet_crypto.loup. Use the AES-GCM (128/192/256, streaming and one-shot) that E33 writes under source/lib when A4 is declined; Parquet needs GCM only (AES_GCM_CTR_V1 files are rejected by v1.5.6, so no AES-CTR). Depends on: E33. Done when: E23.36 passes on it and files encrypt and decrypt interchangeably with the reference.

## E24 Client API and session: database, connection, settings, extensions

2027-04-05 to 2028-02-25 · `wi_MS7TZXSGSTPK`

### E24.s1 · Loup design and the database instance (2027-04-05 to 2027-05-10)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.1 | Design: ownership and lifetimes of instance, connections and contexts | task | p1 | wi_E8XC6556VC30 |
| E24.2 | Design: ClientContext threading, locking and interrupts | task | p1 | wi_EV1PCD14YV0P |
| E24.3 | DatabaseInstance and DuckDB startup and shutdown | feature | p1 | wi_69PW5V432820 |
| E24.4 | Instance cache, DatabaseManager and attached databases (session side) | feature | p1 | wi_K104ECVV4NM1 |
| E24.5 | Connection, ConnectionManager and TableDescription | feature | p1 | wi_A4Y4A1SY3RW7 |
| E24.6 | ClientContext query lifecycle | feature | p1 | wi_3QGC1N68317Q |
| E24.7 | Client data, client config and file opener | feature | p1 | wi_XGNBWKAWQ9YF |
| E24.8 | Error manager, database validity and verification hooks | feature | p2 | wi_3DBXYQ1F0P8R |

- **E24.1** Upstream: src/include/duckdb/main/database.hpp, src/include/duckdb/main/connection.hpp, src/include/duckdb/main/client_context.hpp. Loup: source/main/database.loup, source/main/connection.loup, source/main/client_context.loup. A design note: upstream ties DuckDB, DatabaseInstance, Connection, ClientContext, results and prepared statements together with shared_ptr and weak_ptr (a result keeps its context alive; a closed connection invalidates its pending results; DatabaseInstance destruction waits for connections). Write down how each of these maps onto Loup ownership (owned, shared, weak handle), the destruction order (Destroy, CleanupInternal, connection manager removal) and which errors a use-after-close must raise, so later items do not each invent one. Depends on: E01, E03. Done when: the design note is reviewed and the tests/unit/main lifetime tests of E24.37 are specified from it.

- **E24.2** Upstream: src/include/duckdb/main/client_context_state.hpp, src/include/duckdb/main/client_properties.hpp. Loup: source/main/client_context.loup. A design note: one query is active per context under the context lock; Interrupt() comes from another thread and is polled by the executor; pending queries run tasks on the caller thread (ExecuteTask) or wait on the scheduler (E09). Map context_lock, the atomic interrupted flag and ClientContextState callbacks (QueryBegin, QueryEnd, TransactionBegin, OnTaskStart, CanRequestRebind) onto the E01 mutexes and condition variables and on the Loup threading model; decide how virtual ClientContextState subclasses registered by extensions become Loup interfaces. Depends on: E01, E09. Done when: the note is reviewed and E24.37 has a test that interrupts a long query from a second thread.

- **E24.3** Upstream: src/main/database.cpp, src/include/duckdb/main/external_dependencies.hpp. Loup: source/main/database.loup. Initialize in upstream order: DBConfig defaults and user options, file systems (E01), buffer manager and pool, scheduler threads, system catalog, main attached database, built-in extensions (E24.s7), then extension settings that were deferred (LoadExtensionSettings). In-memory versus file databases, read-only access mode, NumberOfThreads, and the error for opening a file with a conflicting configuration must match. Depends on: E01, E06, E13, E09. Tests: test/sql/settings/access_mode.test, test/sql/attach. Done when: a database opens, runs a query and closes with no leaked threads, and the listed tests pass unchanged.

- **E24.4** Upstream: src/main/db_instance_cache.cpp, src/main/database_manager.cpp, src/main/attached_database.cpp, src/main/database_path_and_type.cpp, src/main/database_file_path_manager.cpp, src/include/duckdb/main/database_file_opener.hpp. Loup: source/main/db_instance_cache.loup, source/main/database_manager.loup, source/main/attached_database.loup. DBInstanceCache returns the same instance for the same path and config and raises the reference's error for a different config; DatabaseManager owns the default database, USE, the search path fallback and the guard against attaching one file twice. Storage-side attach and detach are E13 work; this item is the catalog of attached databases seen by the client. Depends on: E13, E06. Tests: test/sql/attach. Done when: test/sql/attach passes unchanged together with E13.

- **E24.5** Upstream: src/main/connection.cpp, src/main/connection_manager.cpp, src/main/client_context_wrapper.cpp, src/include/duckdb/main/table_description.hpp, src/include/duckdb/main/query_parameters.hpp. Loup: source/main/connection.loup, source/main/connection_manager.loup. Query, SendQuery, Prepare, PendingQuery, ExtractStatements, BeginTransaction/Commit/Rollback, SetAutoCommit, TableInfo and GetTableNames; connection ids are assigned in order and are visible through duckdb_connection_count() and current_connection_id(). Depends on: E24.s1. Tests: test/sql/transactions. Done when: the Loup sqllogictest runner (E00) drives the engine through Connection only.

- **E24.6** Upstream: src/main/client_context.cpp. Loup: source/main/client_context.loup. ParseStatements, PreprocessStatements, ExtractPlan, PrepareInternal, PendingQuery and PendingStatementOrPreparedStatement, auto-commit transactions, ErrorInvalidatesTransaction, RunFunctionInTransaction, TableInfo/Append for the appender, TryBindRelation for relations, and the query log (log_query_path). The single file is 1,517 lines and is not split further. Depends on: E05, E07, E08, E09, E15. Tests: test/sql/transactions, test/sql/error. Done when: every statement kind reaches execution through it and test/sql/transactions passes unchanged.

- **E24.7** Upstream: src/main/client_data.cpp, src/main/client_config.cpp, src/main/client_context_file_opener.cpp. Loup: source/main/client_data.loup, source/main/client_config.loup. Per-connection state: temporary catalog, prepared statement map, random engine, file opener, HTTP state, query profiler, ClientConfig (session settings, user variables of SET VARIABLE). The file opener gives file systems access to settings and secrets for the current context. Depends on: E24.s1, E01. Tests: test/sql/variables, test/sql/settings/connection_local_settings.test. Done when: the listed tests pass unchanged.

- **E24.8** Upstream: src/main/error_manager.cpp, src/main/valid_checker.cpp, src/main/client_verify.cpp. Loup: source/main/error_manager.loup, source/main/valid_checker.loup, source/main/client_verify.loup. ErrorManager message templates (overridable), ValidChecker invalidating a database after a fatal error ("FATAL Error: Failed: database has been invalidated"), the current_transaction_invalidation_policy and disable_database_invalidation settings, and VerifyQuery, which re-runs a statement through the E35 verifiers (copy, deserialize, unoptimized, prepared) when query_verification is on. Depends on: E35, E02. Tests: test/sql/error. Done when: test/sql/error passes unchanged and the verifier runs from PRAGMA enable_verification.

### E24.s2 · Results and prepared statements (2027-05-11 to 2027-06-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.9 | QueryResult and MaterializedQueryResult | feature | p1 | wi_WW9MRGRK5VCY |
| E24.10 | Streaming and pending results, buffered data, result set manager | feature | p1 | wi_3E39VTE12MK4 |
| E24.11 | Prepared statements | feature | p1 | wi_VYQRSGQ6MAZ3 |

- **E24.9** Upstream: src/main/query_result.cpp, src/main/materialized_query_result.cpp, src/main/chunk_scan_state.cpp, src/main/chunk_scan_state/query_result.cpp, src/main/chunk_scan_state/batched_data_collection.cpp. Loup: source/main/query_result.loup, source/main/materialized_query_result.loup. Results over a ColumnDataCollection (E04); error results carry ErrorData; ToString and Print formats, GetValue, Fetch and the chunk scan state used by Arrow export (E27). Results are exposed as Loup runtime tables where ask A1 allows (D6). Depends on: E04, E03. Done when: the result tests of E24.37 pass and the runner reads every value through this API.

- **E24.10** Upstream: src/main/stream_query_result.cpp, src/main/pending_query_result.cpp, src/main/buffered_data/buffered_data.cpp, src/main/buffered_data/simple_buffered_data.cpp, src/main/buffered_data/batched_buffered_data.cpp, src/main/result_set_manager.cpp. Loup: source/main/stream_query_result.loup, source/main/pending_query_result.loup, source/main/buffered_data/. Pending queries execute task by task (ExecuteTask, PENDING_RESULT_READY/BLOCKED/NOT_READY); streaming results buffer up to streaming_buffer_size, batched buffered data keeps insertion order across batch indexes, and a new query on the context closes the open stream. Depends on: E09, E24.s1. Done when: the streaming and pending tests of E24.37 (test/api/test_pending_query.cpp, test/api/test_results.cpp equivalents) pass.

- **E24.11** Upstream: src/main/prepared_statement.cpp, src/main/prepared_statement_data.cpp. Loup: source/main/prepared_statement.loup, source/main/prepared_statement_data.loup. Positional ($1, ?) and named parameters, parameter type inference, rebind when the catalog version or a setting changes (RequireRebind), the reference errors for missing or extra parameters, and PREPARE/EXECUTE/DEALLOCATE through ClientData. Depends on: E07, E24.6. Tests: test/sql/prepared. Done when: test/sql/prepared (36) passes unchanged.

### E24.s3 · Configuration and settings (2027-06-16 to 2027-07-22)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.12 | Generated settings table and declarations (generated) | task | p1 | wi_FK6QAV2TK2VT |
| E24.13 | DBConfig, option registry and user settings | feature | p1 | wi_8J87K3HASR89 |
| E24.14 | Settings group: memory, threads, temp files and storage | feature | p1 | wi_CHA2JS3EKHE5 |
| E24.15 | Settings group: security, access and paths | feature | p1 | wi_E9NJ399RMHF3 |
| E24.16 | Settings group: profiling, progress bar and logging | feature | p1 | wi_JS3AC069GQ0B |
| E24.17 | Settings group: query behaviour and session | feature | p1 | wi_V0Y23JSQ2PK5 |
| E24.18 | test/sql/settings passes unchanged | task | p1 | wi_8J0SQ5CBH2G3 |

- **E24.12** Upstream: src/main/settings/autogenerated_settings.cpp, src/main/settings/settings.cpp, src/include/duckdb/main/setting_info.hpp, src/common/settings.json. Loup: source/main/settings/settings.loup, source/main/settings/autogenerated_settings.loup. Generated by the E00 generator from src/common/settings.json (146 settings: name, type, scope, description, aliases, custom_implementation flags) the way scripts/generate_settings.py emits settings.hpp and autogenerated_settings.cpp; the generator must keep the option order, which duckdb_settings() exposes. Depends on: E00. Done when: the generated Loup matches the 146 entries of settings.json and duckdb_settings() lists the same names, types, scopes and descriptions as the reference.

- **E24.13** Upstream: src/main/config.cpp, src/main/user_settings.cpp. Loup: source/main/config.loup, source/main/user_settings.loup. Option lookup by name and alias, SetOption/ResetOption for GLOBAL and SESSION/LOCAL scope, extension options, memory limit parsing (percentages, units, SLURM and cgroup limits through E01), default temp directory, CanAccessFile with allowed paths and directories, SerializationOptions from storage versions, and the user agent string. Depends on: E24.12, E01. Tests: test/sql/settings/setting_alias.test, test/sql/settings/setting_exhaustive.test, test/sql/settings/reset. Done when: the listed tests pass unchanged.

- **E24.14** Upstream: src/main/settings/custom_settings.cpp. Loup: source/main/settings/custom_settings.loup. The custom implementations for max_memory, threads, external_threads, allocator_* thresholds, block_allocator_memory, temp_directory, max_temp_directory_size, temp_file_encryption, default_block_size, checkpoint_threshold, storage_compatibility_version, disabled_compression_methods, force_compression, streaming_buffer_size, write_buffer_row_group_memory_limit, force_variant_shredding and the variant encoding flag. custom_settings.cpp is one 1,736-line file split by setting across E24.14-E24.17; the size tool counts it whole for one of them. Depends on: E24.13, E13, E01. Tests: test/sql/settings/setting_threads.test, test/sql/settings/block_allocator_memory.test. Done when: the listed tests pass unchanged and SET/RESET of each setting in the group gives the reference's value and errors.

- **E24.15** Upstream: src/main/settings/custom_settings.cpp. Loup: source/main/settings/custom_settings.loup. access_mode, enable_external_access, allowed_configs, allowed_directories, allowed_paths, disabled_filesystems, lock_configuration, home_directory, extension_directory and extension_directories, allow_unsigned_extensions, allow_community_extensions, allow_persistent_secrets, allow_unredacted_secrets, default_secret_storage, secret_directory, force_mbedtls_unsafe, disable_database_invalidation and current_transaction_invalidation_policy; settings that may only be changed before startup or while external access is on raise the reference's errors. Depends on: E24.13, E01. Tests: test/sql/settings/allowed_configs.test, test/sql/settings/allowed_configs_extensions.test, test/sql/settings/allowed_directories.test, test/sql/settings/allowed_paths.test, test/sql/settings/lock_configuration_schema.test, test/sql/settings/test_lock_configuration.test, test/sql/settings/test_disabled_file_systems.test, test/sql/settings/test_disabled_local_filesystem_metadata.test, test/sql/settings/test_disabled_local_filesystem_secrets.test, test/sql/settings/test_external_access_metadata.test, test/sql/settings/test_external_access_secrets.test. Done when: the listed tests pass unchanged.

- **E24.16** Upstream: src/main/settings/custom_settings.cpp. Loup: source/main/settings/custom_settings.loup. enable_profiling, profiling_mode, profiling_coverage, profile_output, custom_profiling_settings (JSON metric selection), enable_progress_bar, enable_progress_bar_print, progress_bar_time, enable_logging, logging_mode, logging_level, logging_storage, enabled_log_types, disabled_log_types, enable_http_logging, http_logging_output, log_query_path and warnings_as_errors; logging settings reconfigure the LogManager (E24.21) live. Depends on: E24.13, E24.s5. Tests: test/sql/settings/setting_profiling_mode.test, test/sql/pragma/profiling. Done when: the listed tests pass unchanged.

- **E24.17** Upstream: src/main/settings/custom_settings.cpp. Loup: source/main/settings/custom_settings.loup. schema and search_path (validated against the catalog), default_collation, default_order, default_null_order, disabled_optimizers, ordered_aggregate_threshold, perfect_ht_threshold, index_scan_percentage, custom_user_agent, duckdb_api, http_proxy, vacuum_rebuild_indexes and enable_external_file_cache; the generated (non-custom) settings of E24.12 are checked here for their value ranges and enum spellings. Depends on: E24.13, E06, E08. Tests: test/sql/settings/setting_order.test, test/sql/settings/setting_null_order.test, test/sql/settings/default_null_order_extended.test, test/sql/settings/setting_collation.test, test/sql/settings/set_schema_temp_main.test, test/sql/settings/drop_set_schema.test, test/sql/settings/setting_disabled_optimizer.test, test/sql/settings/user_agent.test, test/sql/settings/enable_caching_operators.test_slow, test/sql/settings/integer_division_setting.test, test/sql/settings/errors_as_json.test, test/sql/settings/setting_preserve_identifier_case.test. Done when: the listed tests pass unchanged.

- **E24.18** Loup: tests/harness. Sweep of all 32 files (several are measured by other epics: optimizer, ICU, collations, identifier case); every setting of duckdb_settings() has the reference default and description. Depends on: E24.s3, E31. Tests: test/sql/settings. Done when: test/sql/settings (32) passes unchanged.

### E24.s4 · Profiler (2027-07-23 to 2027-08-27)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.19 | Query profiler and EXPLAIN ANALYZE rendering | feature | p2 | wi_Q3F8V0KSZA72 |
| E24.20 | Profiling metrics, info and enable_profiling functions | feature | p2 | wi_XMAQQNE0SFZH |

- **E24.19** Upstream: src/main/query_profiler.cpp, src/include/duckdb/main/profiling_node.hpp. Loup: source/main/query_profiler.loup. Operator timing and cardinality per pipeline thread (merged at the end), phase timings of the optimizer, the profiling tree, output as query_tree, json, html and graphviz through the tree renderers (E02), writing to profile_output, and EXPLAIN ANALYZE output identical apart from timings. Depends on: E09, E02. Tests: test/sql/explain, test/sql/pragma/profiling. Done when: the listed tests pass unchanged and JSON output parses with the same keys as the reference.

- **E24.20** Upstream: src/main/profiling_info.cpp, src/main/profiling_utils.cpp, src/function/table/system/enable_profiling.cpp. Loup: source/main/profiling_info.loup, source/main/profiling_utils.loup. MetricType enum and groups generated by E00 from metric_type.json; default, all and custom metric sets, metric aggregation from operators to the root, and the enable_profiling/disable_profiling table functions with their options. Depends on: E00, E24.19, E02. Tests: test/sql/detailed_profiler, test/sql/pragma/test_enable_profile.test. Done when: test/sql/detailed_profiler (3) passes unchanged.

### E24.s5 · Logging (2027-08-28 to 2027-10-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.21 | Logger, log manager and log types | feature | p2 | wi_7DB4TXMFQZTH |
| E24.22 | Log storages and logging table functions | feature | p2 | wi_EVXH2YSTC547 |
| E24.23 | test/sql/logging passes unchanged | task | p2 | wi_MJF7CZ6V45KR |
| E24.24 | Logging overhead within the reference | task | p3 | wi_5HCY9C6D5DNK |

- **E24.21** Upstream: src/logging/logger.cpp, src/logging/logging.cpp, src/logging/log_manager.cpp, src/logging/log_types.cpp, src/include/duckdb/logging/log_type.hpp, src/include/duckdb/logging/file_system_logger.hpp. Loup: source/logging/logger.loup, source/logging/log_manager.loup, source/logging/log_types.loup. Global, database, connection and thread-local loggers with contexts; log levels; the structured log types (QueryLog, FileSystem, HTTP, PhysicalOperator, Metrics, Checkpoint) with their STRUCT schemas; the disabled path must cost almost nothing (one flag check). Depends on: E24.s1, E03. Tests: test/sql/logging/logging_types.test, test/sql/logging/logging_context_ids.test. Done when: the listed tests pass unchanged.

- **E24.22** Upstream: src/logging/log_storage.cpp, src/function/table/system/logging_utils.cpp. Loup: source/logging/log_storage.loup. In-memory, stdout, file and CSV storages with buffering and buffer size, truncation, scan state for duckdb_logs and duckdb_log_contexts (E20), and the CSV storage which writes and reads through the E21 CSV writer and reader options. Depends on: E24.21, E21, E20. Tests: test/sql/logging/logging_csv.test, test/sql/logging/logging_buffer_size.test, test/sql/logging/logging_file_persistence.test, test/sql/logging/enable_logging_file_no_path.test. Done when: the listed tests pass unchanged.

- **E24.23** Loup: tests/harness. Sweep of all 15 files, including file system logging during ATTACH and the deadlock regression; http_log_timing skips like the reference without httpfs. Depends on: E24.s5, E24.s6. Tests: test/sql/logging, test/logging/warnings_as_errors.test. Done when: test/sql/logging (15) and test/logging/warnings_as_errors.test pass unchanged.

- **E24.24** Loup: tools/bench. Run the logger micro-benchmarks against the reference build. Depends on: E35, E24.s5. Tests: benchmark/micro/logger. Done when: every benchmark in benchmark/micro/logger is within 2x of reference DuckDB v1.5.6, and logging_disabled_* within 1.1x of logging_disabled_reference.

### E24.s6 · Secrets and HTTP (2027-10-03 to 2027-11-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.25 | Secrets, secret types and secret storages | feature | p2 | wi_P4V45KM04Z2K |
| E24.26 | SecretManager and CREATE/DROP SECRET | feature | p2 | wi_8JA6EBD5YC2H |
| E24.27 | HTTP util interface; httplib dropped | feature | p3 | wi_DHFBEQ9GV4QD |

- **E24.25** Upstream: src/main/secret/secret.cpp, src/main/secret/secret_storage.cpp, src/main/secret/default_secrets.cpp. Loup: source/main/secret/secret.loup, source/main/secret/secret_storage.loup, source/main/secret/default_secrets.loup. KeyValueSecret with redaction, scope matching (longest prefix wins, tie by storage order), temporary and local_file storages; persistent secrets are .duckdb_secret files written with the BinarySerializer (E02) and must be byte-compatible with the reference in both directions, with the same file permissions. Depends on: E02, E01. Tests: test/sql/secrets/create_secret_persistence_no_client_context.test. Done when: a secret persisted by the reference loads here and the reverse.

- **E24.26** Upstream: src/main/secret/secret_manager.cpp, src/execution/operator/helper/physical_create_secret.cpp. Loup: source/main/secret/secret_manager.loup. Secret type and provider registration, CREATE [PERSISTENT] SECRET with expression options, DROP SECRET, which_secret() lookup, persistent-secret settings that lock after first use, and autoload errors for types of out-of-scope extensions (s3, http, hf), which must read like the reference's when the extension is unavailable. Depends on: E24.25, E24.s7, E07. Tests: test/sql/secrets. Done when: test/sql/secrets (6) passes unchanged, with the reference skips for httpfs.

- **E24.27** Upstream: src/main/http/http_util.cpp, third_party/httplib. Loup: source/main/http/http_util.loup. Port HTTPUtil, HTTPHeaders, HTTPParams, request info types, proxy parsing, retry policy and the HTTP log type hook as an interface. third_party/httplib is dropped: there is no HTTP client in scope (D1, D2), so the default HTTPUtil raises the error the reference gives for http(s) paths without httpfs; a Loup runtime HTTP client can be plugged in later behind the interface. Depends on: E24.s5. Tests: test/sql/settings/user_agent.test, test/sql/logging/http_log_timing.test. Done when: the listed tests pass or skip exactly as in the reference build without httpfs.

### E24.s7 · Statically linked extensions (2027-11-09 to 2027-12-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.28 | Extension entries and static loader (generated data tables) | task | p1 | wi_0RPK0Y46D40W |
| E24.29 | Extension manager, loader and callbacks | feature | p1 | wi_5FJJ7MGJJ60X |
| E24.30 | Autoloading and extension hints | feature | p1 | wi_NZD0WCDDD7FG |
| E24.31 | LOAD, INSTALL and UPDATE EXTENSIONS without a loader (D7) | feature | p1 | wi_H1JPS2GQEJNP |
| E24.40 | Reference extension in Loup: how to extend loup-duckdb | feature | p2 |  |
| E24.41 | Embedding examples in Loup | feature | p2 |  |
| E24.32 | test/sql/extensions and test/extension pass unchanged | task | p2 | wi_TQ2XRXSXQP1H |

- **E24.28** Upstream: src/include/duckdb/main/extension_entries.hpp, src/include/duckdb/main/extension/generated_extension_loader.hpp, extension/loader/dummy_static_extension_loader.cpp. Loup: source/main/extension/extension_entries.loup, source/main/extension/static_loader.loup. extension_entries.hpp is a 1,323-line generated table (function, setting, secret type, copy function and file prefix to extension name); convert it with a small E00-style generator rather than by hand, and keep entries for out-of-scope extensions so autoload errors name them. The static loader lists the seven built-in extensions (D1, D7). Depends on: E00. Done when: the generated table has the same entries as the header and the static loader registers exactly core_functions, json, parquet, icu, tpch, tpcds and autocomplete.

- **E24.29** Upstream: src/main/extension_manager.cpp, src/main/extension.cpp, src/main/extension/extension_loader.cpp, src/main/extension/extension_alias.cpp, src/main/extension_callback_manager.cpp, src/main/extension_install_info.cpp, src/include/duckdb/main/extension_util.hpp. Loup: source/main/extension_manager.loup, source/main/extension/extension_loader.loup. ExtensionLoader registers functions, types, casts, settings and secret types into the system catalog; the loaded-extension list with install info feeds duckdb_extensions(); aliases (postgres for postgres_scanner, etc.); callbacks for loaded extensions and new connections. Depends on: E06, E24.28. Tests: test/extension/duckdb_extensions.test, test/extension/load_test_alias.test. Done when: the listed tests pass unchanged.

- **E24.30** Upstream: src/main/extension/extension_helper.cpp. Loup: source/main/extension/extension_helper.loup. autoload_known_extensions and autoinstall_known_extensions: a missing function, type, setting, copy format or file prefix triggers the static load of a built-in, and for an out-of-scope extension yields the reference error with its install hint ("Please try installing and loading the X extension"). Default extension list and UpdateExtensions results. Depends on: E24.28, E24.29. Tests: test/extension/autoloading_copy_function.test, test/extension/autoloading_copy_function_target.test, test/extension/autoloading_encodings.test, test/extension/autoloading_types.test. Done when: the listed tests pass unchanged.

- **E24.31** Upstream: src/main/extension/extension_load.cpp, src/main/extension/extension_install.cpp, src/execution/operator/helper/physical_update_extensions.cpp, third_party/snowball. Loup: source/main/extension/extension_load.loup, source/main/extension/extension_install.loup. LOAD and INSTALL of a built-in succeed as no-ops, as in a static reference build; LOAD of a path or unknown name and INSTALL from a repository fail with the reference messages (extension directory paths, version tags and metadata parsing are kept, the dlopen and download are not). Signature checking needs RSA (E33) only once a loader exists. third_party/snowball is dropped: only the out-of-scope fts extension uses it. Depends on: E24.29, E01. Tests: test/extension/load_extension.test, test/extension/load_error.test, test/extension/install_extension.test, test/extension/update_extensions.test, test/extension/wrong_function_type.test. Done when: the listed tests pass or skip exactly as in a static reference build.

- **E24.40** Upstream: test/extension/loadable_extension_demo.cpp, test/extension/loadable_extension_optimizer_demo.cpp, extension/demo_capi, extension/README.md. Loup: examples/extension-demo/ (its own Loup package that imports loup-duckdb), docs/extending.md. New: the worked example for anyone extending loup-duckdb, as upstream's demo extensions and extension template are for DuckDB in C++, written only in Loup (D12) and linked statically (D7). It ports what the upstream demos show, through E24.29's ExtensionLoader: a scalar function (add_point, the point type and its alias), a table function, a type with modifiers and its cast (BoundedType), an extension setting, a parser extension and parser override (QUACK), an optimizer extension, and the add_numbers function of demo_capi; plus the entry point, how a host program links it in, and how to test it with sqllogictest files and `require`. The guide walks through it step by step. Depends on: E24.29, E24.36, E05 (parser extensions), E08 (optimizer extensions). Tests: test/extension/test_alias_point.test, test/extension/test_custom_type_modifier.test_slow, test/extension/test_custom_type_modifier_cast.test, test/extension/loadable_parser_override.test, test/extension/test_loadable_optimizer.test, test/extension/consistent_semicolon_extension_parse.test, test/extension/reset_global_extension_option.test, test/extension/test_tags.test. Done when: the example builds with the pinned toolchain, the listed tests pass with the demo linked in (their LOAD of a .duckdb_extension path replaced by the static link, in copies under examples/extension-demo/test), and the guide has been followed from scratch by someone who did not write it.

- **E24.41** Upstream: examples/embedded-c, examples/embedded-c++, examples/standalone-window. Loup: examples/embedded/, examples/standalone-window/. New: the Loup counterparts of upstream's examples: open a database, connect, create, insert and query (embedded-c and embedded-c++ are one Loup example), and a standalone program that uses window functions; each a few dozen lines on the E24.36 API, built with `loup build` alone. Depends on: E24.36. Done when: both build natively and print the same output as the upstream examples built against the reference.

- **E24.32** Loup: tests/harness. Sweep; files that need sqlite_scanner or httpfs skip as in the reference runner; files that LOAD the demo extensions by path cannot load a .duckdb_extension (D7) and are run instead on the Loup demo (E24.40). Depends on: E24.s7. Tests: test/sql/extensions, test/extension. Done when: test/sql/extensions (7) and every .test in test/extension pass or skip as in the reference.

### E24.s8 · Appender, Relation API and the Loup API (2027-12-15 to 2028-01-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.33 | Appender | feature | p1 | wi_GC8G9VS3TJVD |
| E24.34 | Relation API: base, sources and query relations | feature | p2 | wi_D0MT7EZG28CV |
| E24.35 | Relation API: operators, DML and writers | feature | p2 | wi_VAHWVMB886AC |
| E24.36 | Loup embedding API and scalar UDFs | feature | p1 | wi_KZXMJBJPQFAR |

- **E24.33** Upstream: src/main/appender.cpp. Loup: source/main/appender.loup. BaseAppender, Appender (direct table append through ClientContext::Append), InternalAppender and QueryAppender (appends into a temporary table then runs a query); typed Append for every physical type with implicit casts, AppendDefault with default expressions, AddColumn/ClearColumns for column subsets, flush at chunk capacity and at flush_count, and the exact error texts. Depends on: E24.6, E16. Tests: test/appender, test/sql/append. Done when: the test/appender cases are ported into tests/unit/main (E24.37) and pass.

- **E24.34** Upstream: src/main/relation.cpp, src/main/relation/query_relation.cpp, src/main/relation/table_relation.cpp, src/main/relation/view_relation.cpp, src/main/relation/value_relation.cpp, src/main/relation/materialized_relation.cpp, src/main/relation/table_function_relation.cpp, src/main/relation/subquery_relation.cpp, src/main/relation/delim_get_relation.cpp, src/main/relation/read_csv_relation.cpp, src/main/relation/read_json_relation.cpp. Loup: source/main/relation.loup, source/main/relation/. Relations build a QueryNode or TableRef lazily, bind through ClientContext::TryBindRelation, and print with ToString; read_csv relations sniff at construction like the reference. Depends on: E07, E24.6, E21. Done when: the relation tests from test/api/test_relation_api.cpp ported in E24.37 pass for these kinds.

- **E24.35** Upstream: src/main/relation/projection_relation.cpp, src/main/relation/filter_relation.cpp, src/main/relation/aggregate_relation.cpp, src/main/relation/join_relation.cpp, src/main/relation/cross_product_relation.cpp, src/main/relation/setop_relation.cpp, src/main/relation/order_relation.cpp, src/main/relation/limit_relation.cpp, src/main/relation/distinct_relation.cpp, src/main/relation/explain_relation.cpp, src/main/relation/create_table_relation.cpp, src/main/relation/create_view_relation.cpp, src/main/relation/insert_relation.cpp, src/main/relation/update_relation.cpp, src/main/relation/delete_relation.cpp, src/main/relation/write_csv_relation.cpp, src/main/relation/write_parquet_relation.cpp. Loup: source/main/relation/. Each relation kind with its alias rules and the query it generates. Depends on: E24.34, E21, E23. Done when: test/api/test_relation_api.cpp and test/api/test_tpch_with_relations.cpp, ported in E24.37, pass.

- **E24.36** Upstream: src/function/udf_function.cpp. Loup: source/main/api.loup. New: an idiomatic Loup API (open database with a config, connect, query, prepared statements with typed binding, streaming and materialized results as runtime tables (ask A1), appender, relations, scalar and aggregate UDFs written in Loup) over E24.s1-E24.s2. Used by the runner, the shell (E25) and E27. Depends on: E24.s1, E24.s2. Tests: test/sql/udf_function, test/api/udf_function. Done when: documented with examples that run in CI and the test/api/udf_function cases ported to tests/unit/main pass.

### E24.s9 · Unit tests, performance and leaks (2028-01-20 to 2028-02-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E24.37 | tests/unit/main: C++ API tests ported to Loup | task | p1 | wi_ZFASQJDXK24Q |
| E24.38 | Appender and prepared insert performance | task | p2 | wi_KS85004RB404 |
| E24.39 | Native leak check of long-running sessions | task | p2 | wi_SE0W9MWQ09CA |

- **E24.37** Loup: tests/unit/main. Port the test/api C++ tests (34 top-level files: connection, results, pending query, prepared API, config, instance cache, threads, interrupts, read-only, relation API, object cache, progress bar, table info, lifecycle hooks), test/appender (6), test/logging/test_logging.cpp and test/secrets (2) onto the Loup API of E24.36, plus the lifetime and interrupt tests specified in E24.1 and E24.2. C API and ADBC tests stay with E27. Depends on: E24.36, E35. Tests: test/api/test_api.cpp, test/api/test_results.cpp, test/api/test_pending_query.cpp, test/api/test_prepared_api.cpp, test/api/test_config.cpp, test/api/test_instance_cache.cpp, test/api/test_threads.cpp, test/api/test_relation_api.cpp, test/appender, test/logging/test_logging.cpp, test/secrets. Done when: every ported case passes under the Loup test runner, and each case not ported is listed with the reason (C++-only API).

- **E24.38** Loup: tools/bench. Port the append micro-benchmarks (INSERT, prepared INSERT, Appender, with and without primary key, in memory and on disk) and the result-collection benchmarks. Depends on: E35, E24.33, E24.11. Tests: benchmark/micro/append.cpp, benchmark/micro/append_mix.cpp, benchmark/micro/result_collection. Done when: each is within 2x of reference DuckDB v1.5.6 on the same machine and thread count.

- **E24.39** Loup: tools/leakcheck. Under tools/leakcheck (E35): open and close 10,000 connections, prepare and drop statements, abandon streaming results mid-way, interrupt queries, append 10M rows through the appender, and reopen a database 1,000 times from the instance cache. Depends on: E35, E24.s8. Done when: zero leaked bytes and no growth of resident memory across iterations.

## E25 Command-line shell

2027-11-01 to 2028-04-28 · `wi_PZARE3AK8TQD`

### E25.s1 · Loup design, input loop and startup (2027-11-01 to 2027-12-06)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E25.1 | Design: ShellState, terminal and process access on the platform layer | task | p1 | wi_7R4QW80F1HSN |
| E25.2 | Input loop, statement completeness and execution | feature | p1 | wi_5A9BDKGKPKB5 |
| E25.3 | Command-line options, startup, duckdb.rc and the shell extension | feature | p1 | wi_GCN4374KA0QX |

- **E25.1** Upstream: tools/shell/include/shell_state.hpp, tools/shell/shell_windows.cpp. Loup: source/shell/shell_state.loup. A design note: ShellState is one large mutable object reached from callbacks (linenoise completion, the progress bar, the SIGINT handler through ShellState::Get). Decide its Loup ownership, and map every OS use onto source/platform (E01): stdin/stdout/stderr and isatty, binary versus text mode, SIGINT (first Ctrl-C interrupts the running query through ClientContext::Interrupt, a second one exits), popen for `.output |cmd`, `.once -e`, the pager and `.shell`/`.system`, $EDITOR for `.edit`, HOME for ~/.duckdbrc and ~/.duckdb_history, getenv for the getenv() SQL function. The Windows code page conversion in tools/shell/shell_windows.cpp is dropped (no Windows target). Depends on: E01, E24. Done when: the note is reviewed and every platform call it needs is listed in the E01 interface and the E34 Helios capability matrix.

- **E25.2** Upstream: tools/shell/shell.cpp. Loup: source/shell/shell.loup. The core of tools/shell/shell.cpp: local_getline and OneInputLine, SQLIsComplete (semicolons inside quotes, dollar-quoted strings and comments do not end a statement), ProcessInput and RunOneSqlLine, ExecuteSQL and ExecuteStatement (how PRAGMA, SHOW, CALL, EXPLAIN and EXECUTE results are displayed), bail-on-error per input mode, echo, `.changes`, the timer, interrupt handling and PrintDatabaseError (error text and the caret line must match). Depends on: E25.1, E24. Tests: tools/shell/tests/test_shell_basics.py, tools/shell/tests/test_read_from_stdin.py, tools/shell/tests/test_errors.py, tools/shell/tests/test_warning.py, tools/shell/tests/test_explain.py. Done when: the listed pytest files pass with --shell-binary pointed at the Loup build.

- **E25.3** Upstream: tools/shell/shell_command_line_option.cpp, tools/shell/shell_extension.cpp, tools/shell/include/shell_extension.hpp, tools/shell/rc/duckdb.rc. Loup: source/shell/shell_command_line_option.loup, source/shell/main.loup, source/shell/shell_extension.loup. Also RunShell and main from tools/shell/shell.cpp (charged to E25.2): option parsing in two passes (options that must precede opening the database, then the rest), -c, -s, -cmd, -init/-no-init, -bail, -batch/-interactive, -readonly, -unsigned, -unredacted, -storage-version, the output mode flags, -version and -help (usage text identical), OpenDB, ProcessDuckDBRC (~/.duckdbrc), Initialize and DetectDarkLightMode; the ShellExtension that registers getenv(). Depends on: E25.2. Tests: tools/shell/tests/test_command_line_arguments.py, tools/shell/tests/test_open.py, tools/shell/tests/test_backwards_compatibility.py, tools/shell/tests/test_temp_directory.py, tools/shell/tests/test_get_env.py. Done when: the listed pytest files pass and `duckdb -help` output is byte-identical.

### E25.s2 · Dot commands (2027-12-07 to 2028-01-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E25.4 | Dot command table, dispatch, help and session settings | feature | p1 | wi_7EENA9FZS6MT |
| E25.5 | Catalog commands: .tables, .schema, .indexes, .databases and .dump | feature | p1 | wi_T23E095TTJPT |
| E25.6 | I/O commands: .open, .read, .import, .output, .once, .excel, .mode, .cd, .shell | feature | p1 | wi_VDD09SG21KNX |

- **E25.4** Upstream: tools/shell/shell_metadata_command.cpp. Loup: source/shell/shell_metadata_command.loup. The MetadataCommand table (about 70 commands with their argument counts and help text), DoMetaCommand prefix matching, PrintHelp (byte-identical, to stdout), GetMetadataCompletions, and the simple commands: .bail .binary .changes .columns .rows .decimal_sep .thousand_sep .large_number_rendering .echo .exit/.quit .headers .last .log .maxrows .maxwidth .nullvalue .print .progress_bar .prompt .separator .show .startup_text .timer .version .width .safe_mode .read_line_version; .highlight_* and .display_colors call E25.15; .ui_command fails as in a build without the ui extension. Depends on: E25.2. Tests: tools/shell/tests/test_last_result.py, tools/shell/tests/test_safe_mode.py, tools/shell/tests/test_meta_transaction.py, tools/shell/tests/test_profiling.py, tools/shell/tests/test_logging.py. Done when: the listed pytest files and the dot command cases of test_shell_basics.py pass.

- **E25.5** Upstream: tools/shell/shell_helpers.cpp. Loup: source/shell/shell_catalog_commands.loup, source/shell/shell_helpers.loup. From tools/shell/shell.cpp (charged to E25.2): DisplaySchemas, DisplayTables (the duckdb_tables()/duckdb_columns() queries and the multi-column layout), DisplayEntries, ShowDatabases, RunTableDumpQuery and RunSchemaDumpQuery for .dump (BEGIN TRANSACTION/COMMIT framing, INSERT formatting, quoting of identifiers), and the sqlite-style StringGlob/StringLike patterns of tools/shell/shell_helpers.cpp used by the pattern arguments. Depends on: E25.4, E20. Tests: tools/shell/tests/test_dump.py, tools/shell/tests/test_shell_basics.py. Done when: test_dump.py passes and .dump output reloads into the reference shell unchanged.

- **E25.6** Loup: source/shell/shell_io_commands.loup. From tools/shell/shell.cpp (charged to E25.2): OpenDatabase (flags such as --readonly and --new), ReadFromFile, ImportData (csv and ascii modes, header skipping, the target table created when missing), SetOutputFile with pipes and temp files (NewTempFile/ClearTempFile), SetOutputMode with its table-name argument, ChangeDirectory and RunShellCommand. Depends on: E25.4, E21. Tests: tools/shell/tests/test_import.py, tools/shell/tests/test_import_export_database.py, tools/shell/tests/test_open.py. Done when: the listed pytest files pass.

### E25.s3 · Output rendering (2028-01-12 to 2028-02-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E25.7 | Row renderers: list, csv, tabs, html, tcl, ascii, quote, json, jsonlines, insert, line, pretty | feature | p1 | wi_JWW4ZTEGD4TK |
| E25.8 | Duckbox, column and describe renderers and table metadata rendering | feature | p1 | wi_1MKEGX3XWQVE |
| E25.9 | Pager | feature | p2 | wi_VS0RG7R74S16 |

- **E25.7** Upstream: tools/shell/shell_renderer.cpp. Loup: source/shell/shell_renderer.loup. ShellRenderer, RowRenderer and the Mode*Renderer classes of tools/shell/shell_renderer.cpp up to the duckbox section: escaping rules per mode (html entities, tcl and csv quoting, json Infinity and NaN, insert statements with the table name), header handling, null value and separators. The C++ class hierarchy becomes a Loup interface with one implementation per mode. Depends on: E25.2, E32. Tests: tools/shell/tests/test_rendering_mode_regression.py, tools/shell/tests/test_shell_rendering.py. Done when: both pytest files pass.

- **E25.8** Upstream: tools/shell/shell_render_table_metadata.cpp, tools/shell/include/shell_renderer.hpp. Loup: source/shell/shell_duckbox.loup, source/shell/shell_render_table_metadata.loup. From tools/shell/shell_renderer.cpp (charged to E25.7): ColumnRenderer, ModeDuckBoxRenderer (streaming, maxrows/maxwidth truncation, readable large numbers, thousand and decimal separators), ModeDescribeRenderer, and ShellTableRenderInfo for the DESCRIBE and .schema table views. Display widths come from grapheme clusters and East Asian width (E30); the box drawing itself is src/common/box_renderer.cpp (E02). Depends on: E25.7, E02, E30. Tests: tools/shell/tests/test_duckbox_streaming.py, tools/shell/tests/test_large_value_rendering.py, tools/shell/tests/test_table_metadata_rendering.py, tools/shell/tests/test_schema_metadata_rendering.py, tools/shell/tests/test_readable_numbers.py. Done when: the listed pytest files pass.

- **E25.9** Loup: source/shell/shell_pager.loup. From tools/shell/shell.cpp (charged to E25.2) and the .pager command of tools/shell/shell_metadata_command.cpp (charged to E25.4): SetupPager, GetSystemPager (DUCKDB_PAGER, PAGER, the default `less -SR`), ShouldUsePager by line count and terminal height, StartPagerDisplay/FinishPagerDisplay and the .pager command; output goes through a pipe to the pager process (platform process spawn, E01). Depends on: E25.8, E01. Tests: tools/shell/tests/test_pager.py. Done when: test_pager.py passes.

### E25.s4 · Interactive editing (replaces linenoise) (2028-02-17 to 2028-03-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E25.10 | Terminal: raw mode, size, escape sequences and colour detection | feature | p1 | wi_800JMD6BNYEA |
| E25.11 | Line editor: buffer, cursor and key bindings | feature | p1 | wi_ZE2XMNJZ0Y1P |
| E25.12 | Line editor: reverse search, tab completion and external editor | feature | p2 | wi_K1H09WKJMFKP |
| E25.13 | Edit buffer rendering and error highlighting | feature | p1 | wi_W7J0F7Z7ATVV |
| E25.14 | History | feature | p1 | wi_X9HN0GERK7EX |
| E25.15 | Syntax highlighting and colours | feature | p2 | wi_KA0VWVV1E0S2 |
| E25.16 | Prompts and the shell progress bar | feature | p2 | wi_V3B76YJZDQJS |
| E25.17 | Autocomplete in the shell | feature | p2 | wi_BZVGV03NWK3Z |

- **E25.10** Upstream: tools/shell/linenoise/terminal.cpp, tools/shell/linenoise/include/terminal.hpp, tools/shell/linenoise/include/linenoise.hpp, tools/shell/linenoise/include/shortcuts.hpp. Loup: source/shell/linenoise/terminal.loup. Enable/disable raw mode with restore on exit, unsupported terminals (dumb, cons25, emacs), terminal size by ioctl with the cursor-position fallback, ReadEscapeSequence for arrows, Home/End, Delete and modifier keys, mouse tracking, the OSC 11 background colour query used for dark/light detection, and the no-tty fallback (EditNoTTY); also the Linenoise state class and key codes declared in linenoise.hpp and shortcuts.hpp. Terminal control goes through a platform tty interface (E01). Depends on: E25.1, E01. Done when: the tests/unit/shell terminal tests of E25.18 pass on a pseudo-terminal.

- **E25.11** Upstream: tools/shell/linenoise/linenoise.cpp. Loup: source/shell/linenoise/linenoise.loup. The Edit loop: insert, UTF-8 aware cursor moves (E30), word moves and deletes, row up/down in multi-line mode, swap, capitalize, kill to start/end, buffered key presses for paste, terminal resize, and the shortcut table printed by GetShellShortcuts. Depends on: E25.10, E30. Done when: the key-sequence tests of E25.18 pass.

- **E25.12** Upstream: tools/shell/linenoise/linenoise-c.cpp, tools/shell/linenoise/include/linenoise.h. Loup: source/shell/linenoise/search.loup, source/shell/linenoise/api.loup. From tools/shell/linenoise/linenoise.cpp (charged to E25.11): StartSearch/PerformSearch/AcceptSearch (Ctrl-R incremental history search), TabComplete and CompleteLine (cycling through completions with their rendering), EditFileWithEditor and EditBufferWithEditor (`.edit` and Ctrl-X Ctrl-E through $EDITOR and a temporary file), and the linenoise() entry points the shell calls (linenoise-c.cpp). Depends on: E25.11, E25.14. Done when: the search and completion tests of E25.18 pass.

- **E25.13** Upstream: tools/shell/linenoise/rendering.cpp, tools/shell/linenoise/highlighting.cpp, tools/shell/linenoise/include/highlighting.hpp. Loup: source/shell/linenoise/rendering.loup, source/shell/linenoise/highlighting.loup. RefreshSingleLine/RefreshMultiLine/RefreshSearch with minimal redraw, Tokenize (SQL tokens from the parser tokenizer, E05, plus dot-command tokens), AddErrorHighlighting (unclosed quotes and brackets), completion hints rendered after the cursor. Depends on: E25.11, E05. Done when: rendering snapshot tests of E25.18 match the reference byte for byte.

- **E25.14** Upstream: tools/shell/linenoise/history.cpp, tools/shell/linenoise/include/history.hpp. Loup: source/shell/linenoise/history.loup. In-memory history with max length, de-duplication of the last entry, multi-line entries, and the ~/.duckdb_history file format (load and save must stay readable by the reference shell, including invalid UTF-8 handling). Depends on: E25.11. Done when: a history file written by either shell loads in the other with the same entries.

- **E25.15** Upstream: tools/shell/shell_highlight.cpp, tools/shell/include/shell_highlight.hpp. Loup: source/shell/shell_highlight.loup. Highlight elements and colour names (including extended 256-colour codes and the colour groups of .display_colors), keyword/constant/comment/error colours, result and error highlighting, dark and light modes, TerminalCode/ResetTerminalCode escape strings. Depends on: E25.2, E25.10. Tests: tools/shell/tests/test_highlighting.py. Done when: test_highlighting.py passes.

- **E25.16** Upstream: tools/shell/shell_prompt.cpp, tools/shell/include/shell_prompt.hpp, tools/shell/shell_progress_bar.cpp, tools/shell/include/shell_progress_bar.hpp. Loup: source/shell/shell_prompt.loup, source/shell/shell_progress_bar.loup. Prompt parsing with literal, colour, setting and SQL components (a component that runs a query on the connection for every prompt), continuation prompts; ShellProgressBar components and the progress bar display that replaces the default one (E02). Depends on: E25.15, E24. Tests: tools/shell/tests/test_prompt.py. Done when: test_prompt.py passes.

- **E25.17** Loup: source/shell/shell_completion.loup. From tools/shell/shell.cpp (charged to E25.2): linenoise_completion: SQL completions from sql_auto_complete (the autocomplete extension, E05) and dot-command and file-name completions from GetMetadataCompletions. Depends on: E25.12, E05. Tests: tools/shell/tests/test_autocomplete.py. Done when: test_autocomplete.py passes.

### E25.s5 · Tests, performance and leaks (2028-03-24 to 2028-04-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E25.18 | tests/unit/shell: line editor tests on a pseudo-terminal | task | p2 | wi_46ZBN54SFPDQ |
| E25.19 | tools/shell/tests passes unchanged against the Loup binary | task | p1 | wi_WD9Z8402J7RW |
| E25.22 | tests/shell: the shell tests in Loup, for Helios | task | p2 |  |
| E25.20 | Shell performance against the reference | task | p3 | wi_H08MQ86HREXT |
| E25.21 | Native leak check of a long shell session | task | p2 | wi_BBF8NT4QYF3X |

- **E25.18** Loup: tests/unit/shell. The upstream pytest suite runs the shell with --batch and never reaches linenoise. Add scripted key-sequence tests on a pseudo-terminal: editing, multi-line, history search, completion cycling, resize, bracket error highlighting, with screen snapshots recorded from the reference shell. Depends on: E25.s4. Done when: the tests pass on the host and their snapshots equal the reference output.

- **E25.19** Loup: tests/harness/shell. Run `pytest tools/shell/tests --shell-binary build/duckdb` (tools/shell/tests/conftest.py) from the upstream tree; the 30 test files, of which test_http_logging.py is skipped upstream. Depends on: E25.s1, E25.s2, E25.s3, E25.15, E25.16, E25.17. Tests: tools/shell/tests/. Done when: every test that passes with the reference binary passes with the Loup one, recorded in tests/compat.

- **E25.22** Upstream: tools/shell/tests/. Loup: tests/shell/. The upstream shell tests are pytest files and Helios has no Python (D12), so each of the 30 files is ported to a Loup test that runs the shell binary with the same input and checks the same output; expected outputs that the pytest computes from the reference are taken from the recording (E00.49). Depends on: E25.19, E00.49. Done when: every test that passes in E25.19 has a Loup counterpart that passes on the host against the same binary.

- **E25.20** Loup: tests/compat/perf. Measure start-up time, duckbox rendering of 1M rows with .maxrows -1 to a file, `.mode csv` export and `.import` of TPC-H SF1 lineitem, against the reference shell on the same machine. Depends on: E25.19, E26. Done when: each is within 1.5x of the reference and recorded.

- **E25.21** Loup: tools/leakcheck. Under tools/leakcheck (E35): feed 100,000 statements through stdin with mode switches, .output redirection, .import and errors in between, and an interactive session driven on a pseudo-terminal. Depends on: E25.19, E35. Done when: zero leaked bytes and no resident-memory growth across iterations.

## E26 TPC-H and TPC-DS extensions

2027-07-05 to 2028-02-25 · `wi_9XQXAQEP95KM`

### E26.s1 · TPC-H dbgen (2027-07-05 to 2027-09-20)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E26.1 | Design: C generator code in Loup (wrapping arithmetic, global state, parallel generation) | task | p1 | wi_GK1Y7ZEZRJD9 |
| E26.2 | dbgen distributions, queries and answers embedded (generated data tables) | task | p1 | wi_C9XQ2KJXVGRG |
| E26.3 | dbgen random number generation and seeds | feature | p1 | wi_YM97F0P3377V |
| E26.4 | dbgen text, distributions and utilities | feature | p1 | wi_JR0DP25BYPAN |
| E26.5 | dbgen row builders and the generation driver | feature | p1 | wi_JTR1VS6CJGQZ |
| E26.6 | tpch extension: dbgen(), tpch_queries(), tpch_answers(), PRAGMA tpch | feature | p1 | wi_79KP1339652Y |

- **E26.1** Upstream: extension/tpch/dbgen/include/dbgen/config.h, extension/tpch/dbgen/include/dbgen/shared.h, extension/tpch/dbgen/include/dbgen/release.h, extension/tpcds/dsdgen/include/dsdgen-c/porting.h, extension/tpcds/dsdgen/include/dsdgen-c/config.h. Loup: source/extension/tpch/dbgen/. A design note shared by dbgen and dsdgen (E26.s2): both are C code that relies on two's-complement wrap-around (the 64-bit LCGs in rng64.cpp and genrand.cpp, and dsdgen products such as cc_sq_ft * cc_employees that overflow above SF 777), while Loup integer arithmetic is checked; name the wrapping operations to use and where. Also: DSS_HUGE and the macros of config.h as Loup types and constants, module-level C globals become a generator context (dbgen already has DBGenContext; dsdgen does not), and how ParallelTPCHAppendTask (children/step partial generation on the TaskScheduler, E09) maps onto Loup threads. Depends on: E09, E24. Done when: the note is reviewed and E26.20 has a unit test for each wrapping site.

- **E26.2** Upstream: extension/tpch/dbgen/include/dbgen/dists_dss.h, extension/tpch/dbgen/include/tpch_constants.hpp, extension/tpch/dbgen/queries/, extension/tpch/dbgen/answers/. Loup: source/extension/tpch/dbgen/dists_data.loup, source/extension/tpch/tpch_constants.loup. Data tables, generated: a tools/gen script embeds dists.dss (the text that dists_dss.h carries as a C string) and the 22 queries and their answers at SF 0.01, 0.1, 1 and 100 (what upstream scripts/generate_csv_header.py writes into tpch_constants.hpp) as Loup constants, read from the upstream files directly. The script and a hash of its inputs are committed. Depends on: E26.1. Done when: the generated module reproduces every byte of the upstream strings.

- **E26.3** Upstream: extension/tpch/dbgen/rnd.cpp, extension/tpch/dbgen/rng64.cpp, extension/tpch/dbgen/speed_seed.cpp, extension/tpch/dbgen/permute.cpp, extension/tpch/dbgen/include/dbgen/dss.h. Loup: source/extension/tpch/dbgen/rnd.loup, source/extension/tpch/dbgen/rng64.loup, source/extension/tpch/dbgen/speed_seed.loup. NextRand/UnifInt/RandomString with the per-column seed table of dss.h, the 64-bit generator dss_rand64 with its skip-ahead (AdvanceRand64), sd_* seed skipping used for partial generation, and permute. Every value must equal the C generator bit for bit. Depends on: E26.1. Done when: tests/unit/tpch seed-sequence tests (E26.20) equal values dumped from the reference.

- **E26.4** Upstream: extension/tpch/dbgen/bm_utils.cpp, extension/tpch/dbgen/text.cpp, extension/tpch/dbgen/dbgen_gunk.cpp, extension/tpch/dbgen/include/dbgen/dsstypes.h. Loup: source/extension/tpch/dbgen/bm_utils.loup, source/extension/tpch/dbgen/text.loup. Distribution loading from dists.dss (E26.2), pick_str, agg_str, the text grammar generator dbg_text (sentence templates, the 300 MB text pool built once per process), date strings (mk_ascdate) and the row structs of dsstypes.h. Depends on: E26.2, E26.3. Done when: comment columns generated at SF 0.01 equal the reference.

- **E26.5** Upstream: extension/tpch/dbgen/build.cpp, extension/tpch/dbgen/dbgen.cpp. Loup: source/extension/tpch/dbgen/build.loup, source/extension/tpch/dbgen/dbgen.loup. mk_cust, mk_order (with lineitems), mk_part (with partsupp), mk_supp, mk_nation, mk_region; DBGenWrapper::CreateTPCHSchema (types, NOT NULL, the suffix, catalog and schema options) and LoadTPCHData through the Appender (E24) with the children/step partial generation and the parallel append tasks. Depends on: E26.4, E24. Tests: test/sql/tpch/dbgen_error.test, test/sql/tpch/dbgen_readonly.test, test/sql/tpch/tpch_sf0.test. Done when: CALL dbgen(sf=0.01) and CALL dbgen(sf=1) produce tables equal row for row to the reference (hash per table), with 1 and with 8 threads.

- **E26.6** Upstream: extension/tpch/tpch_extension.cpp, extension/tpch/include/tpch_extension.hpp. Loup: source/extension/tpch/tpch_extension.loup. Table function dbgen with the named parameters sf, overwrite, catalog, schema, suffix, children and step; tpch_queries(), tpch_answers(), PRAGMA tpch(n); static registration (D7, E24). 159 upstream test files `require tpch`, so this lands early. Depends on: E26.5, E20. Tests: test/sql/tpch/test_tpch_options.test_slow. Done when: `require tpch` is satisfied and test_tpch_options passes unchanged.

### E26.s2 · TPC-DS dsdgen (2027-09-21 to 2027-12-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E26.7 | dsdgen index, column and stream tables (generated data tables) | task | p1 | wi_CEX0BH420CYH |
| E26.8 | dsdgen random numbers, permutations, sparse keys and nulls | feature | p1 | wi_6HSWJ75F4JGQ |
| E26.9 | dsdgen distributions and text | feature | p1 | wi_RCKX994CD8C8 |
| E26.10 | dsdgen parameters, table definitions and scaling | feature | p1 | wi_SEW0BKMDBT9W |
| E26.11 | dsdgen row counts, joins and parallel splits | feature | p1 | wi_Y9PPPZXFYZJS |
| E26.12 | dsdgen value types: dates, decimals, pricing and addresses | feature | p1 | wi_F2SQ4AMFM813 |
| E26.13 | dsdgen support code: lists, string buffers, errors, versions | feature | p2 | wi_6EPR59MP46XX |
| E26.14 | dsdgen dimension tables | feature | p1 | wi_GQZSJTMCWXP7 |
| E26.15 | dsdgen slowly changing dimensions: SCD core, call_center, item, store | feature | p1 | wi_BVS4PGHD5QX5 |
| E26.16 | dsdgen slowly changing dimensions: catalog_page, promotion, warehouse, web_page, web_site | feature | p1 | wi_P20R5AFS758Q |
| E26.17 | dsdgen fact tables | feature | p1 | wi_YX8XXPBPQYDQ |
| E26.18 | dsdgen queries and answers embedded (generated data tables) | task | p1 | wi_4V4073417RXB |
| E26.19 | tpcds extension: dsdgen(), schema, appender glue, tpcds_queries(), tpcds_answers() | feature | p1 | wi_SMHGSFP8NYKQ |

- **E26.7** Upstream: extension/tpcds/dsdgen/include/tpcds_idx.hpp, extension/tpcds/dsdgen/tpcds.idx, extension/tpcds/dsdgen/include/dsdgen-c/tpcds.idx.h, extension/tpcds/dsdgen/include/dsdgen-c/columns.h, extension/tpcds/dsdgen/include/dsdgen-c/streams.h. Loup: source/extension/tpcds/dsdgen/tpcds_idx.loup, source/extension/tpcds/dsdgen/columns.loup, source/extension/tpcds/dsdgen/streams.loup. Data tables, generated, not hand-ported (35,700 of the 56,000 dsdgen lines): tpcds.idx is the compiled distribution file (640,585 bytes, upstream embeds it with `xxd -i` as tpcds_idx.hpp); a tools/gen script embeds the same bytes as a Loup byte constant. tpcds.idx.h (distribution ids), columns.h (column ids) and streams.h (the RNG stream table with seeds and column ownership) are converted by a script that parses their #defines and initialisers into Loup constant tables. Depends on: E26.1. Done when: the generated modules equal the upstream data (byte comparison of the blob, value comparison of the tables) and the script is committed with input hashes.

- **E26.8** Upstream: extension/tpcds/dsdgen/dsdgen-c/genrand.cpp, extension/tpcds/dsdgen/dsdgen-c/permute.cpp, extension/tpcds/dsdgen/dsdgen-c/sparse.cpp, extension/tpcds/dsdgen/dsdgen-c/nulls.cpp, extension/tpcds/dsdgen/dsdgen-c/misc.cpp, extension/tpcds/dsdgen/include/dsdgen-c/constants.h, extension/tpcds/dsdgen/include/dsdgen-c/mathops.h. Loup: source/extension/tpcds/dsdgen/genrand.loup, source/extension/tpcds/dsdgen/permute.loup. genrand_integer/decimal/date/key/email/ipaddr/url, the per-column streams with skip-ahead (skip_random, row_skip, row_stop), makePermutation, sparse key sets, nullSet and the null bitmaps. Wrap-around arithmetic per E26.1. Depends on: E26.7. Done when: tests/unit/tpcds stream tests (E26.20) equal values dumped from the reference.

- **E26.9** Upstream: extension/tpcds/dsdgen/dsdgen-c/dist.cpp, extension/tpcds/dsdgen/dsdgen-c/text.cpp, extension/tpcds/dsdgen/include/dsdgen-c/dcomp.h. Loup: source/extension/tpcds/dsdgen/dist.loup, source/extension/tpcds/dsdgen/text.loup. Reading the embedded tpcds.idx (big-endian index entries, weight sets, string and integer value sets), dist_op/pick_distribution/dist_member/dist_weight/distsize, and the sentence generator mk_word and gen_text. Depends on: E26.7, E26.8. Done when: every distribution lookup in a reference trace returns the same value.

- **E26.10** Upstream: extension/tpcds/dsdgen/dsdgen-c/r_params.cpp, extension/tpcds/dsdgen/include/dsdgen-c/params.h, extension/tpcds/dsdgen/dsdgen-c/tdefs.cpp, extension/tpcds/dsdgen/dsdgen-c/tdef_functions.cpp, extension/tpcds/dsdgen/include/dsdgen-c/w_tdefs.h, extension/tpcds/dsdgen/include/dsdgen-c/s_tdefs.h. Loup: source/extension/tpcds/dsdgen/r_params.loup, source/extension/tpcds/dsdgen/tdefs.loup. The option table (SCALE, DELIMITER, ... as set by InitializeDSDgen), get_int/get_str/set_int, and the table definitions with their builder, loader and validator function pointers (a Loup interface per table). Depends on: E26.1. Done when: the tdef and parameter dump equals the reference.

- **E26.11** Upstream: extension/tpcds/dsdgen/dsdgen-c/scaling.cpp, extension/tpcds/dsdgen/dsdgen-c/join.cpp, extension/tpcds/dsdgen/dsdgen-c/parallel.cpp, extension/tpcds/dsdgen/dsdgen-c/skip_days.cpp. Loup: source/extension/tpcds/dsdgen/scaling.loup, source/extension/tpcds/dsdgen/join.loup. get_rowcount and the scaling interpolation between defined scale factors, update-set sizes, mk_join (foreign keys into dates, SCD revisions and sparse keys), split_work and skip_days. Depends on: E26.8, E26.10. Done when: row counts per table at SF 0.01, 1, 10 and 100 equal the reference.

- **E26.12** Upstream: extension/tpcds/dsdgen/dsdgen-c/date.cpp, extension/tpcds/dsdgen/dsdgen-c/decimal.cpp, extension/tpcds/dsdgen/dsdgen-c/pricing.cpp, extension/tpcds/dsdgen/dsdgen-c/address.cpp. Loup: source/extension/tpcds/dsdgen/date.loup, source/extension/tpcds/dsdgen/decimal.loup, source/extension/tpcds/dsdgen/pricing.loup, source/extension/tpcds/dsdgen/address.loup. Julian-day dates, the decimal_t arithmetic (scale and precision rules of decimal.cpp), set_pricing for sales and returns lines, mk_address with its sprintf formats (suite numbers, zip codes as %05d). Depends on: E26.9. Done when: unit tests against reference traces pass.

- **E26.13** Upstream: extension/tpcds/dsdgen/dsdgen-c/list.cpp, extension/tpcds/dsdgen/dsdgen-c/StringBuffer.cpp, extension/tpcds/dsdgen/dsdgen-c/error_msg.cpp, extension/tpcds/dsdgen/dsdgen-c/release.cpp, extension/tpcds/dsdgen/dsdgen-c/dbgen_version.cpp, extension/tpcds/dsdgen/dsdgen-c/load.cpp, extension/tpcds/dsdgen/dsdgen-c/init.cpp, extension/tpcds/dsdgen/include/dsdgen-c/. Loup: source/extension/tpcds/dsdgen/support.loup. The small support modules and the remaining header-only declarations (tables.h, template.h, grammar.h, grammar_support.h, append_info.h); C lists and StringBuffer become Loup lists and strings. Depends on: E26.1. Done when: compiled into the generator with its own unit tests.

- **E26.14** Upstream: extension/tpcds/dsdgen/dsdgen-c/w_customer.cpp, extension/tpcds/dsdgen/dsdgen-c/w_customer_address.cpp, extension/tpcds/dsdgen/dsdgen-c/w_customer_demographics.cpp, extension/tpcds/dsdgen/dsdgen-c/w_household_demographics.cpp, extension/tpcds/dsdgen/dsdgen-c/w_income_band.cpp, extension/tpcds/dsdgen/dsdgen-c/w_datetbl.cpp, extension/tpcds/dsdgen/dsdgen-c/w_timetbl.cpp, extension/tpcds/dsdgen/dsdgen-c/w_reason.cpp, extension/tpcds/dsdgen/dsdgen-c/w_ship_mode.cpp, extension/tpcds/dsdgen/dsdgen-c/build_support.cpp. Loup: source/extension/tpcds/dsdgen/w_*.loup. build_support helpers (bitmap_to_dist, embed_string, mk_companyname, mk_bkey) and the non-SCD dimension builders, one module each, appending through the append_info interface (E26.19). Depends on: E26.11, E26.12. Done when: each table at SF 1 equals the reference row for row.

- **E26.15** Upstream: extension/tpcds/dsdgen/dsdgen-c/scd.cpp, extension/tpcds/dsdgen/dsdgen-c/w_call_center.cpp, extension/tpcds/dsdgen/dsdgen-c/w_item.cpp, extension/tpcds/dsdgen/dsdgen-c/w_store.cpp. Loup: source/extension/tpcds/dsdgen/scd.loup, source/extension/tpcds/dsdgen/w_*.loup. SCD revision handling (setSCDKeys, scd_join, changeSCD with the field-by-field change masks that decide which columns keep the previous revision) and the three dimensions that exercise it most. Depends on: E26.11, E26.12, E26.14. Done when: each table at SF 1 equals the reference row for row.

- **E26.16** Upstream: extension/tpcds/dsdgen/dsdgen-c/w_catalog_page.cpp, extension/tpcds/dsdgen/dsdgen-c/w_promotion.cpp, extension/tpcds/dsdgen/dsdgen-c/w_warehouse.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_page.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_site.cpp. Loup: source/extension/tpcds/dsdgen/w_*.loup. The remaining SCD and catalog dimensions on the E26.15 SCD core. Depends on: E26.15. Done when: each table at SF 1 equals the reference row for row.

- **E26.17** Upstream: extension/tpcds/dsdgen/dsdgen-c/w_store_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_store_returns.cpp, extension/tpcds/dsdgen/dsdgen-c/w_catalog_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_catalog_returns.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_returns.cpp, extension/tpcds/dsdgen/dsdgen-c/w_inventory.cpp. Loup: source/extension/tpcds/dsdgen/w_*.loup. Sales builders with their per-ticket line items and the returns generated from sales (the returns call back into the sales master/detail state), inventory by week. Depends on: E26.14, E26.16. Done when: each table at SF 1 equals the reference row for row.

- **E26.18** Upstream: extension/tpcds/dsdgen/include/tpcds_constants.hpp, extension/tpcds/dsdgen/queries/, extension/tpcds/dsdgen/answers/. Loup: source/extension/tpcds/tpcds_constants.loup. Data tables, generated: the 99 queries and their answers at SF 0.01 and 1 (what scripts/generate_csv_header.py writes into tpcds_constants.hpp), embedded by the same tools/gen script as E26.2. Depends on: E26.2. Done when: the generated module reproduces every byte of the upstream strings.

- **E26.19** Upstream: extension/tpcds/tpcds_extension.cpp, extension/tpcds/include/tpcds_extension.hpp, extension/tpcds/dsdgen/dsdgen.cpp, extension/tpcds/dsdgen/dsdgen_helpers.cpp, extension/tpcds/dsdgen/append_info-c.cpp, extension/tpcds/dsdgen/include/dsdgen_schema.hpp, extension/tpcds/dsdgen/include/dsdgen.hpp, extension/tpcds/dsdgen/include/append_info-c.hpp, extension/tpcds/dsdgen/include/dsdgen_helpers.hpp, extension/tpcds/dsdgen/schema/. Loup: source/extension/tpcds/tpcds_extension.loup, source/extension/tpcds/dsdgen/dsdgen.loup. CreateTPCDSSchema from the 24 table infos (with keys=true adding primary keys), DSDGen driving the builders table by table into appenders (append_row_start, append_varchar, append_decimal with nullCheck), the error for non-DuckDB catalogs, dsdgen() parameters sf, overwrite, keys, catalog, schema, suffix; tpcds_queries(), tpcds_answers(), PRAGMA tpcds(n). Depends on: E26.17, E26.18, E24. Tests: test/sql/tpcds/dsdgen_readonly.test, test/sql/tpcds/tpcds_sf0.test, test/sql/tpcds/tpcds_options.test_slow, test/sql/tpcds/tpcds_reentrant.test_slow. Done when: CALL dsdgen(sf=1) equals the reference row for row and the listed tests pass unchanged.

### E26.s3 · Tests, results, performance and leaks (2027-12-09 to 2028-02-25)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E26.20 | tests/unit/tpch and tests/unit/tpcds: generator traces | task | p1 | wi_ACHW0HYRYN5B |
| E26.21 | test/sql/tpch passes unchanged | task | p1 | wi_F40GZVF1PNH6 |
| E26.22 | test/sql/tpcds passes unchanged | task | p1 | wi_59ASS36A6XXS |
| E26.23 | Generation performance against the reference | task | p2 | wi_BAYEQX018C29 |
| E26.24 | Native leak check of repeated generation | task | p2 | wi_963WHMR50BDS |

- **E26.20** Loup: tests/unit/tpch, tests/unit/tpcds. Dump traces from the reference generators (RNG stream values after skip-ahead, distribution picks, per-table row hashes at SF 0.01) and compare; one test per wrapping-arithmetic site of E26.1. Depends on: E26.3, E26.8. Done when: all trace tests pass on the host.

- **E26.21** Loup: tests/harness. The 24 files, most of them .test_slow at SF 0.1 and 1 (struct, parquet, hive partitioning, top-N, grouping sets, power test). They need most of the engine, so this is an integration milestone. Depends on: E26.s1, E10, E11, E12, E23. Tests: test/sql/tpch. Done when: every file in test/sql/tpch passes unchanged.

- **E26.22** Loup: tests/harness. The 11 files: all 99 queries at SF 0.01 and 1 against the stored answers, with keys, without ORDER BY, top-N and reentrant generation. Depends on: E26.s2, E10, E11, E12. Tests: test/sql/tpcds. Done when: every file in test/sql/tpcds passes unchanged.

- **E26.23** Loup: tests/compat/perf. Time CALL dbgen(sf=1), CALL dbgen(sf=10) with all threads and CALL dsdgen(sf=1) against the reference build; these are also the load phase of benchmark/tpch and benchmark/tpcds (E35). Depends on: E26.5, E26.19. Tests: benchmark/tpch/sf1, benchmark/tpcds/sf1. Done when: each within 2x of the reference and recorded.

- **E26.24** Loup: tools/leakcheck. Under tools/leakcheck (E35): CALL dbgen(sf=0.1, overwrite=true) and CALL dsdgen(sf=0.1, overwrite=true) 50 times in one session, and tpch_queries()/tpcds_answers() in a loop. Depends on: E26.21, E35. Done when: zero leaked bytes and no resident-memory growth across iterations.

## E27 Loup tables and interop: runtime tables, Arrow, C ABI

2028-01-03 to 2028-07-28 · `wi_C3M624AR0NRY`

### E27.s1 · Loup runtime tables (ask A1) (2028-01-03 to 2028-02-23)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E27.1 | Design: DuckDB vectors and chunks at the runtime-table boundary | task | p1 | wi_CX7GJT946CBZ |
| E27.2 | Query Loup runtime tables in place | feature | p1 | wi_805SQC51GGQR |
| E27.3 | Return results as runtime tables | feature | p1 | wi_5337A69HPGJR |
| E27.4 | Register, append and create tables from runtime tables | feature | p2 | wi_7DQHRGNGSMRR |
| E27.5 | If ask A6 is declined: copy-based conversion to the Loup table type | feature | p3 | wi_Z9BRPYPG4KS0 |
| E27.6 | tests/unit/interop, scan performance and leak check | task | p2 | wi_CDE2XV31ASND |

- **E27.1** Loup: source/main/interop/runtime_table.loup. A design note on top of the E03 vector design: which DuckDB layouts hand over to a runtime table without copying (flat fixed-width columns, validity words, hugeint and decimal storage, list and struct children, string_t if the runtime has a Utf8View-like column) and which must be converted (constant and sequence vectors, dictionary vectors without a runtime dictionary encoding, FSST vectors, interval_t micros versus nanos, enum and union types, BIGNUM, VARIANT, GEOMETRY); how long result buffers stay pinned while a runtime table refers to them; how a runtime table column that is modified while a scan runs is handled; type mapping both ways, with the error for an unsupported type. Depends on ask A1. Depends on: E03, E24. Done when: the note is reviewed and its type mapping table is the spec of E27.6.

- **E27.2** Loup: source/main/interop/runtime_table_scan.loup. Like DuckDB's pandas and Arrow scans: a replacement scan (E24) resolves a runtime table registered or passed by name, and a table function scans its chunked column buffers without copying, in parallel over chunks, with projection pushdown and filter pushdown (zone checks per chunk, E08 table filters), and cardinality for the optimizer. Depends on ask A1. Depends on: E27.1, E20, E24. Done when: SELECT with filters, joins and aggregates over a 100M-row runtime table returns the same result as over the same data in a DuckDB table, with no column copy (checked by allocation counters).

- **E27.3** Loup: source/main/interop/runtime_table_result.loup. Fetch a materialized or streaming result (E24) as a runtime table over the result chunks (the fetchdf()/fetch_arrow_table() counterpart), chunk by chunk for streaming results, with the type mapping of E27.1. Depends on ask A1. Depends on: E27.1, E24. Done when: every type of test/sql/types round-trips through a runtime table, value for value.

- **E27.4** Loup: source/main/interop/runtime_table_register.loup. Register a runtime table as a view, CREATE TABLE ... AS SELECT from it, INSERT INTO from it, and append it through the Appender (E24) in chunk-sized pieces. Depends on ask A1. Depends on: E27.2. Done when: the tests of E27.6 for these paths pass.

- **E27.5** Loup: source/lib/table/. If ask A6 is declined: converters between DuckDB vectors and whatever columnar type Loup offers (or a minimal one in source/lib/table), with copies, behind the same interface as E27.2-E27.4. Depends on: E27.1. Done when: E27.2-E27.4 pass their tests, slower, with the copy cost recorded.

- **E27.6** Loup: tests/unit/interop, tools/leakcheck. Round-trip tests per type and per vector kind (flat, constant, dictionary, sequence, nested), pinned-buffer lifetime tests, a scan benchmark of a 100M-row runtime table against the same data in a DuckDB table, and a leak check (E35) of 10,000 query-to-runtime-table round trips. Depends on: E27.2, E27.3, E27.4, E35. Done when: tests pass, the scan is within 1.2x of the native table scan, and no bytes leak.

### E27.s2 · Arrow export (2028-02-24 to 2028-04-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E27.7 | Design: the Arrow C data interface in Loup | task | p1 | wi_DDY8KZVRM8D8 |
| E27.8 | DuckDB to Arrow schema conversion and Arrow extension types | feature | p1 | wi_HKAKFZ6VP6R3 |
| E27.9 | Arrow appender | feature | p1 | wi_PB78DSRFSFJ0 |
| E27.10 | Arrow query results and result collectors | feature | p1 | wi_DKZF6BZYVR91 |

- **E27.7** Upstream: src/common/arrow/arrow_wrapper.cpp, src/include/duckdb/common/arrow/arrow_wrapper.hpp, src/common/arrow/arrow_util.cpp, src/include/duckdb/common/arrow/result_arrow_wrapper.hpp, src/include/duckdb/common/arrow/arrow_buffer.hpp. Loup: source/common/arrow/arrow.loup, source/common/arrow/arrow_wrapper.loup. ArrowSchema, ArrowArray and ArrowArrayStream (src/include/duckdb/common/arrow/arrow.hpp) are C structs with release callbacks and private_data. Decide their Loup form: Loup structs with the C layout so the host C ABI (E27.s4) can hand them out, release as a Loup interface inside the engine, ownership of buffers (ArrowBuffer, the appenders' growing buffers) and the move semantics of release; and whether runtime tables (ask A1) can wrap Arrow arrays directly. ArrowArrayWrapper, ArrowArrayStreamWrapper, ResultArrowArrayStreamWrapper and ArrowUtil::FetchChunk follow from it. Depends on: E03, E24. Done when: the note is reviewed and the wrappers are ported with unit tests.

- **E27.8** Upstream: src/common/arrow/arrow_converter.cpp, src/include/duckdb/common/arrow/arrow_converter.hpp, src/common/arrow/schema_metadata.cpp, src/common/arrow/arrow_type_extension.cpp, src/include/duckdb/common/arrow/arrow_type_extension.hpp. Loup: source/common/arrow/arrow_converter.loup, source/common/arrow/arrow_type_extension.loup. ArrowConverter::ToArrowSchema with ClientProperties (arrow_lossless_conversion, produce_arrow_string_view, arrow_large_buffer_size, arrow_output_list_view, arrow_output_version), field metadata (ARROW:extension:name, duckdb metadata keys), and the arrow extension type registry (arrow.uuid, arrow.json, arrow.bool8, arrow.opaque for hugeint, bignum, bit, time_tz, geometry). Depends on: E27.7. Tests: test/arrow/arrow_roundtrip.cpp. Done when: schemas produced for every type equal those of the reference (compared field by field through the E27.14 harness).

- **E27.9** Upstream: src/common/arrow/arrow_appender.cpp, src/include/duckdb/common/arrow/arrow_appender.hpp, src/common/arrow/appender/, src/include/duckdb/common/arrow/appender/. Loup: source/common/arrow/arrow_appender.loup, source/common/arrow/appender/. ArrowAppender and the per-type append data templates (scalar with conversion, bool bit packing, varchar with 32/64-bit offsets or string views, list, list view, fixed-size list, map, struct, union, enum dictionary, null); C++ templates instantiated per physical type become Loup generic functions or one function per type, decided in E27.7. Buffers must be byte-identical to the reference's, including offsets and padding. Depends on: E27.8. Tests: test/arrow/arrow_output_version_buffers.cpp, test/arrow/arrow_move_children.cpp. Done when: arrays for every type equal the reference buffer for buffer.

- **E27.10** Upstream: src/common/arrow/arrow_query_result.cpp, src/include/duckdb/common/arrow/arrow_query_result.hpp, src/common/arrow/physical_arrow_collector.cpp, src/include/duckdb/common/arrow/physical_arrow_collector.hpp, src/common/arrow/physical_arrow_batch_collector.cpp, src/include/duckdb/common/arrow/physical_arrow_batch_collector.hpp, src/common/arrow/arrow_merge_event.cpp, src/include/duckdb/common/arrow/arrow_merge_event.hpp. Loup: source/common/arrow/arrow_query_result.loup, source/common/arrow/physical_arrow_collector.loup. ArrowQueryResult and the physical collectors that build Arrow arrays in parallel (unordered, and batch-ordered with ArrowMergeEvent when insertion order is preserved), with the record batch size. Depends on: E27.9, E09. Done when: arrow results of TPC-H SF1 queries equal the reference batch for batch.

### E27.s3 · Arrow scan and IPC (2028-04-16 to 2028-06-06)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E27.11 | arrow_scan table function, Arrow schema import and scan state | feature | p1 | wi_M48VXW9NXHPT |
| E27.12 | Arrow to DuckDB vector conversion | feature | p1 | wi_K76F5YA1PNEB |
| E27.13 | Arrow IPC streams and files | feature | p3 | wi_26DCZ79KQ2EA |
| E27.14 | test/arrow C++ tests ported, Arrow performance and leak check | task | p2 | wi_V9HKJ1VBWHZ3 |

- **E27.11** Upstream: src/function/table/arrow.cpp, src/function/table/arrow/arrow_duck_schema.cpp, src/function/table/arrow/arrow_type_info.cpp, src/function/table/arrow/arrow_array_scan_state.cpp. Loup: source/function/table/arrow.loup, source/function/table/arrow/. arrow_scan and arrow_scan_dumb (pointer arguments become handles in Loup), ArrowTableFunction bind (ArrowType from format strings and extension metadata, the errors "released schema passed"), projection and filter pushdown into the stream factory, parallel scan over the stream, cardinality. Depends on: E27.7, E20. Tests: test/arrow/arrow_filter_pushdown.cpp. Done when: the E27.14 round trips pass through arrow_scan.

- **E27.12** Upstream: src/function/table/arrow_conversion.cpp. Loup: source/function/table/arrow_conversion.loup. ArrowToDuckDB for every Arrow layout: offsets with array offsets and nulls, string and binary views, list/large list/list view, fixed-size lists, run-end encoded and dictionary arrays (kept as DuckDB dictionary vectors where possible), decimals of every width, time units, intervals, unions, extension types; zero-copy where the layout already matches (ask A1 work makes more of it so). Depends on: E27.11. Tests: test/arrow/arrow_roundtrip.cpp. Done when: every array produced by the reference converts to the same vectors.

- **E27.13** Loup: source/common/arrow/ipc/. New (upstream keeps IPC out of tree, in the nanoarrow community extension): read and write the Arrow IPC stream and file formats (flatbuffer schema and record batch messages, dictionary batches, body compression with LZ4 frame and zstd from the runtime, ask A3) over the E27.9 and E27.12 converters, exposed as table and copy functions. Depends on: E27.10, E27.12, E29. Done when: files written by pyarrow read back equal, and files written here read in pyarrow equal.

- **E27.14** Loup: tests/unit/arrow, tools/leakcheck. Port test/arrow (5 files: round trips of every type through export and scan, filter pushdown, children moves, output-version buffers, the test helper) as Loup tests; measure arrow result collection on benchmark/micro/result_collection against the reference; leak check (E35) of 10,000 export and scan round trips. Depends on: E27.10, E27.12, E35. Tests: test/arrow/, benchmark/micro/result_collection/arrow_result.benchmark, benchmark/micro/result_collection/batched_arrow_result.benchmark. Done when: the ported tests pass, both benchmarks are within 1.5x of the reference, and no bytes leak.

### E27.s4 · C API and ADBC on the host (2028-06-07 to 2028-07-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E27.15 | Design: exporting a C ABI from the Loup library on the host | task | p2 | wi_AFP7010P0W90 |
| E27.16 | C API: open, connect, configure, query and results | feature | p2 | wi_0D1912Z45CN8 |
| E27.17 | C API: prepared statements, pending results, appender, data chunks, table description | feature | p2 | wi_657SCYSH20TB |
| E27.18 | C API: values, dates and decimals | feature | p2 | wi_A00S3N1XBRWM |
| E27.19 | C API: logical types and cast helpers | feature | p2 | wi_8P8KQN9SFAPM |
| E27.20 | C API: scalar, aggregate and cast functions | feature | p3 | wi_4JTPHP9R94JW |
| E27.21 | C API: table and copy functions | feature | p3 | wi_TGCF766VJYKY |
| E27.22 | C API: replacement scans, catalog, expressions, file system, logging, profiling, Arrow | feature | p3 | wi_TW7X6CZQPRNP |
| E27.23 | C extension API function table (generated) | feature | p4 | wi_DAPEQTWCJ265 |
| E27.24 | ADBC driver: database, connection, options, transactions and GetInfo | feature | p3 | wi_YF1HBBA920NH |
| E27.25 | ADBC driver: statements, binding and bulk ingestion | feature | p3 | wi_ZYB655HJKZKC |
| E27.26 | ADBC driver: GetObjects, GetTableSchema, table types and nanoarrow helpers | feature | p3 | wi_WHT8D7Q3S8A0 |

- **E27.15** Upstream: src/include/duckdb/main/capi/capi_internal.hpp, src/include/duckdb/main/capi/capi_internal_table.hpp. Loup: source/main/capi/. D2 forbids calling C libraries, not being called from C: host embedders want libduckdb with duckdb.h (src/include/duckdb.h, 10,300 lines of declarations). Establish whether Loup 1.36 can export functions with the C calling convention and data with C layout from a static or shared library, how opaque handles (duckdb_database, duckdb_result, ...) map to Loup objects and who frees them, how C callbacks (scalar functions, replacement scans, table functions) are called from Loup, and how errors cross. If Loup cannot, file a runtime ask with the lead and keep this segment at p3. Not built for Helios. Depends on: E24. Done when: the note is reviewed and a two-function C ABI prototype links into a C test program on the host.

- **E27.16** Upstream: src/main/capi/duckdb-c.cpp, src/main/capi/config-c.cpp, src/main/capi/config_options-c.cpp, src/main/capi/result-c.cpp, src/main/capi/stream-c.cpp, src/main/capi/error_data-c.cpp, src/main/capi/threading-c.cpp. Loup: source/main/capi/duckdb_c.loup, source/main/capi/result_c.loup. duckdb_open_ext with config, connect, duckdb_query, the deprecated column-materialized result access and the chunk API, streaming results, error data, task execution entry points. Depends on: E27.15, E24. Tests: test/api/capi/test_capi.cpp, test/api/capi/test_capi_streaming.cpp, test/api/capi/test_capi_website.cpp, test/api/capi/test_starting_database.cpp, test/api/capi/capi_config_options.cpp. Done when: the listed C API tests, compiled on the host against the Loup library, pass.

- **E27.17** Upstream: src/main/capi/prepared-c.cpp, src/main/capi/pending-c.cpp, src/main/capi/appender-c.cpp, src/main/capi/data_chunk-c.cpp, src/main/capi/table_description-c.cpp. Loup: source/main/capi/prepared_c.loup, source/main/capi/appender_c.loup, source/main/capi/data_chunk_c.loup. Parameter binding by index and name, extract statements, pending execution with polling, the C appender (row and chunk), vector and validity access on data chunks. Depends on: E27.16. Tests: test/api/capi/test_capi_prepared.cpp, test/api/capi/test_capi_pending.cpp, test/api/capi/test_capi_appender.cpp, test/api/capi/test_capi_append_data_chunk.cpp, test/api/capi/test_capi_data_chunk.cpp, test/api/capi/test_capi_vector.cpp, test/api/capi/test_capi_extract.cpp, test/api/capi/test_capi_table_description.cpp. Done when: the listed C API tests pass against the Loup library.

- **E27.18** Upstream: src/main/capi/value-c.cpp, src/main/capi/duckdb_value-c.cpp, src/main/capi/hugeint-c.cpp, src/main/capi/datetime-c.cpp, src/main/capi/cast/from_decimal-c.cpp, src/include/duckdb/main/capi/cast/from_decimal.hpp, src/include/duckdb/main/capi/cast/to_decimal.hpp. Loup: source/main/capi/value_c.loup. duckdb_value constructors and getters for every type, the typed value fetch with casts (duckdb_value_int32 etc. from result columns), hugeint/uhugeint and decimal conversions, date/time struct conversions. Depends on: E27.16. Tests: test/api/capi/test_capi_values.cpp, test/api/capi/test_capi_to_decimal.cpp, test/api/capi/test_capi_complex_types.cpp. Done when: the listed C API tests pass against the Loup library.

- **E27.19** Upstream: src/main/capi/logical_types-c.cpp, src/main/capi/helper-c.cpp, src/main/capi/cast/utils-c.cpp, src/include/duckdb/main/capi/cast/utils.hpp, src/include/duckdb/main/capi/cast/generic.hpp. Loup: source/main/capi/logical_types_c.loup, source/main/capi/helper_c.loup. Logical type construction and inspection (decimal, enum, list, array, map, struct, union, custom types), the C type to DuckDB type mapping of helper-c.cpp, and the generic fetch-and-cast templates. Depends on: E27.16. Tests: test/api/capi/test_capi_any_invalid_type.cpp, test/api/capi/capi_custom_type.cpp, test/api/capi/test_capi_geometry.cpp, test/api/capi/test_capi_variant.cpp. Done when: the listed C API tests pass against the Loup library.

- **E27.20** Upstream: src/main/capi/scalar_function-c.cpp, src/main/capi/aggregate_function-c.cpp, src/main/capi/cast_function-c.cpp. Loup: source/main/capi/function_c.loup. Registering C callbacks as scalar functions (with bind and init, varargs, volatility, special null handling), aggregates (state size, init, update, combine, finalize, destroy) and casts; Loup calls the C function pointers per E27.15. Depends on: E27.19. Tests: test/api/capi/capi_scalar_functions.cpp, test/api/capi/capi_aggregate_functions.cpp. Done when: the listed C API tests pass against the Loup library.

- **E27.21** Upstream: src/main/capi/table_function-c.cpp, src/main/capi/copy_function-c.cpp. Loup: source/main/capi/table_function_c.loup, source/main/capi/copy_function_c.loup. C table functions (bind, init, local init, projection pushdown, cardinality) and C copy functions (COPY TO with bind, sink, finalize; COPY FROM through a table function). Depends on: E27.19. Tests: test/api/capi/capi_table_functions.cpp, test/api/capi/capi_copy_function.cpp. Done when: the listed C API tests pass against the Loup library.

- **E27.22** Upstream: src/main/capi/replacement_scan-c.cpp, src/main/capi/catalog-c.cpp, src/main/capi/expression-c.cpp, src/main/capi/file_system-c.cpp, src/main/capi/logging-c.cpp, src/main/capi/profiling_info-c.cpp, src/main/capi/arrow-c.cpp. Loup: source/main/capi/misc_c.loup, source/main/capi/arrow_c.loup. The remaining C API surface; the Arrow C API hands out the E27.7 structs (duckdb_query_arrow, duckdb_arrow_scan, schema and array conversions). Depends on: E27.19, E27.10, E27.11. Tests: test/api/capi/test_capi_replacement_scan.cpp, test/api/capi/capi_catalog.cpp, test/api/capi/capi_file_system.cpp, test/api/capi/test_capi_logging.cpp, test/api/capi/test_capi_profiling.cpp, test/api/capi/test_capi_arrow.cpp, test/api/capi/test_capi_instance_cache.cpp, test/api/capi/test_without_disabled_functions.cpp. Done when: every file in test/api/capi passes against the Loup library on the host.

- **E27.23** Upstream: src/include/duckdb/main/capi/extension_api.hpp. Loup: source/main/capi/extension_api.loup. The duckdb_ext_api_v1 struct of function pointers that C extensions receive, generated upstream by scripts/generate_c_api.py from src/include/duckdb/main/capi/header_generation; our generator emits the Loup table from the same JSON. Only useful once loadable C extensions exist (D7), which is after this roadmap; kept so DatabaseInstance::GetExtensionAPIV1 has its data. Depends on: E27.22. Done when: the generated table lists the same functions in the same order as the reference.

- **E27.24** Upstream: src/common/adbc/adbc.cpp, src/include/duckdb/common/adbc/adbc.h, src/include/duckdb/common/adbc/options.h. Loup: source/common/adbc/adbc.loup. duckdb_adbc_init and the first part of src/common/adbc/adbc.cpp: DatabaseNew/SetOption/Init/Release with typed options, ConnectionNew/Init/Release, autocommit, Commit/Rollback/Cancel, ConnectionGetInfo with the manually built info arrays, error objects. Over the C ABI of E27.15. Depends on: E27.15, E27.10. Tests: test/api/adbc/test_adbc.cpp. Done when: the database and connection cases of test_adbc.cpp pass against the Loup library.

- **E27.25** Loup: source/common/adbc/adbc_statement.loup. From src/common/adbc/adbc.cpp (charged to E27.24): StatementNew/Prepare/SetSqlQuery/Bind/BindStream, ExecuteQuery and ExecuteSchema, parameter schemas, the result stream (get_schema, get_next, release, last error), and Ingest with create, append, replace and create_append modes and temporary tables. Depends on: E27.24, E27.11. Tests: test/api/adbc/test_adbc.cpp. Done when: the statement and ingestion cases of test_adbc.cpp pass.

- **E27.26** Upstream: src/common/adbc/nanoarrow/, src/include/duckdb/common/arrow/nanoarrow/nanoarrow.hpp, src/include/duckdb/common/adbc/adbc-init.hpp, src/include/duckdb/common/adbc/wrappers.hpp. Loup: source/common/adbc/adbc_metadata.loup, source/common/adbc/nanoarrow/. From src/common/adbc/adbc.cpp (charged to E27.24): ConnectionGetObjects at every depth with its catalog queries and filters, GetTableSchema, GetTableTypes, statistics; and the nanoarrow helpers (schema building, metadata, single-batch array stream, allocator, the nanoarrow.hpp declarations) and the wrapper types of wrappers.hpp. Depends on: E27.24. Tests: test/api/adbc/. Done when: every case of test/api/adbc/test_adbc.cpp passes through the upstream driver manager (test/api/adbc/driver_manager.cpp) against the Loup library.

## E28 Regex: system.regex adapter or a Loup RE2

2027-04-05 to 2027-07-16 · `wi_QVXZGW51NV87`

### E28.s1 · Evaluate and adapt the runtime regex (2027-04-05 to 2027-05-08)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E28.1 | Evaluate system.regex against the RE2 features DuckDB uses | task | p1 | wi_ENK8Y0CQDQP8 |
| E28.2 | RE2-shaped regex interface and the duckdb_re2 compatibility wrapper | feature | p1 | wi_S1V2YS1X0R5K |
| E28.3 | Replacement and extraction semantics | feature | p1 | wi_1XN0GKNSRH69 |
| E28.4 | Regex parse tree for the optimizer | feature | p2 | wi_HA0GF98QBXFE |

- **E28.1** Upstream: third_party/re2/. Loup: docs/regex-verdict.md. With the answer to the E00 regex ask, check system.regex against what DuckDB actually calls (call sites: src/function/scalar/string/regexp.cpp, src/function/scalar/string/regexp/regexp_util.cpp, src/function/scalar/string/regexp/regexp_extract_all.cpp, src/function/scalar/string/regexp_escape.cpp, src/function/scalar/string/string_split.cpp, src/planner/binder/expression/bind_star_expression.cpp, src/optimizer/rule/regex_optimizations.cpp, test/sqlite/result_helper.cpp): RE2 syntax including Perl classes, \p{..} Unicode classes and scripts at the Unicode version of third_party/re2, named groups (?P<name>..), the options case_sensitive, literal and dot_nl (regexp option letters c i l m n p s g), UTF-8 input, leftmost-first submatch semantics, unanchored/anchored matching from a start offset, error text for invalid patterns, linear time, native lowering on libOS and freestanding, and whether its parse tree is reachable (E28.4). Depends on: E00. Done when: a written verdict (adapter over system.regex, or the source/lib/re2 port of E28.s2) is accepted by the lead, with a list of every gap found.

- **E28.2** Upstream: src/common/re2_regex.cpp, src/include/duckdb/common/re2_regex.hpp. Loup: source/lib/re2/re2.loup, source/common/re2_regex.loup. One Loup interface with what the call sites use: compile with Options (case_sensitive, literal, dot_nl), ok()/error(), NumberOfCapturingGroups and NamedCapturingGroups, Match with anchor and start/end positions returning submatch spans, PartialMatch, FullMatch, PartialMatchN, Replace and GlobalReplace with \0-\9 rewrites, Extract, QuoteMeta; and the Regex/RegexMatch/RegexSearch/RegexFindAll wrapper of src/common/re2_regex.cpp. Implemented over system.regex or over E28.s2, chosen by E28.1, so callers never change. The sqllogictest runner (E00.14) starts on system.regex directly and moves onto it, for <REGEX>: results with dot_nl. Depends on: E28.1. Tests: test/sql/function/string/regex_search.test, test/sql/function/string/regex_capture.test, test/sql/function/string/regex_escape.test. Done when: the listed tests pass unchanged and E18 regexp functions run on it.

- **E28.3** Loup: source/lib/re2/rewrite.loup. The parts of RE2 behaviour regexp_replace, regexp_extract and regexp_extract_all rely on: global replace advancing past empty matches by one UTF-8 character (AdvanceOneUTF8Basic in src/function/scalar/string/regexp/regexp_util.cpp), rewrite string validation (MaxSubmatch and the error for a group index above the group count), unmatched optional groups as empty strings, extract_all over overlapping empty matches, and the struct variant keyed by named groups. Depends on: E28.2. Tests: test/sql/function/string/regex_replace.test, test/sql/function/string/regex_extract.test, test/sql/function/string/regex_extract_all.test, test/sql/function/string/regex_extract_all_struct.test, test/sql/function/string/regexp_split_to_table.test, test/sql/function/string/test_string_split.test. Done when: the listed tests pass unchanged.

- **E28.4** Loup: source/lib/re2/regexp_tree.loup. src/optimizer/rule/regex_optimizations.cpp (E08) walks the RE2 parse tree to turn regexp_matches into LIKE, prefix or contains: it reads Regexp ops (Literal, LiteralString, Concat, Star of AnyChar, BeginText, EndText, EmptyMatch), parse_flags FoldCase and OneLine, and the sub-expressions. If system.regex does not expose such a tree, write the RE2 parser subset that produces it (from third_party/re2/re2/parse.cc and simplify.cc, accepting exactly what RE2 accepts) and fall back to no rewrite for anything else, so results never change. Depends on: E28.2. Tests: test/sql/function/string/regex_filter_pushdown.test. Done when: the rewrite fires on the same patterns as the reference (EXPLAIN equal) and the test passes unchanged.

### E28.s2 · If system.regex cannot serve: RE2 in source/lib/re2 (2027-05-09 to 2027-06-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E28.5 | If system.regex cannot serve: RE2 parser, simplifier and Unicode tables | feature | p3 | wi_2ZJ2XK2Q0SFV |
| E28.6 | If system.regex cannot serve: RE2 compiler and program | feature | p3 | wi_2SR1YP7VEHMX |
| E28.7 | If system.regex cannot serve: NFA, one-pass and bit-state matchers | feature | p3 | wi_S1Y6S0MJPAZ6 |
| E28.8 | If system.regex cannot serve: DFA | feature | p3 | wi_7SD99Z0SRJNR |
| E28.9 | If system.regex cannot serve: RE2 front end and utilities | feature | p3 | wi_H9NN68FA43CM |

- **E28.5** Upstream: third_party/re2/re2/parse.cc, third_party/re2/re2/regexp.cc, third_party/re2/re2/regexp.h, third_party/re2/re2/simplify.cc, third_party/re2/re2/tostring.cc, third_party/re2/re2/walker-inl.h, third_party/re2/re2/perl_groups.cc, third_party/re2/re2/unicode_groups.cc, third_party/re2/re2/unicode_casefold.cc. Loup: source/lib/re2/parse.loup, source/lib/re2/regexp.loup, source/lib/re2/unicode_tables.loup. Used only if E28.1 finds system.regex unusable (the E00 regex ask declined or not native). The parser with RE2 error codes and messages, simplification of repeats, and the Unicode group and case-folding tables, generated (data tables) from the Unicode data at the version unicode_groups.cc was built from, so \p{..} membership matches exactly. Depends on: E28.1, E30. Done when: parse and ToString of a pattern corpus equal the C++ RE2 output.

- **E28.6** Upstream: third_party/re2/re2/compile.cc, third_party/re2/re2/prog.cc, third_party/re2/re2/prog.h, third_party/re2/re2/sparse_array.h, third_party/re2/re2/sparse_set.h, third_party/re2/re2/pod_array.h, third_party/re2/re2/bitmap256.cc, third_party/re2/re2/bitmap256.h. Loup: source/lib/re2/compile.loup, source/lib/re2/prog.loup. Compilation to the instruction program (UTF-8 byte ranges, the reversed program for DFA end search, memory budget and the "pattern too large" error), program flattening and byte classes. Depends on: E28.5. Done when: program dumps equal the C++ RE2 dumps on the corpus.

- **E28.7** Upstream: third_party/re2/re2/nfa.cc, third_party/re2/re2/onepass.cc, third_party/re2/re2/bitstate.cc. Loup: source/lib/re2/nfa.loup, source/lib/re2/onepass.loup, source/lib/re2/bitstate.loup. The submatch engines, with the same engine choice as RE2::Match so leftmost-first captures are identical. Depends on: E28.6. Done when: submatch spans equal C++ RE2 on the corpus.

- **E28.8** Upstream: third_party/re2/re2/dfa.cc. Loup: source/lib/re2/dfa.loup. The lazily built DFA with its state cache and memory budget, falling back to the NFA when the budget is exhausted; shared across threads the way RE2 shares it (E09 threads). Depends on: E28.7. Done when: match/no-match equals C++ RE2 on the corpus and E28.11 performance holds.

- **E28.9** Upstream: third_party/re2/re2/re2.cc, third_party/re2/re2/re2.h, third_party/re2/re2/stringpiece.cc, third_party/re2/re2/stringpiece.h, third_party/re2/util/. Loup: source/lib/re2/re2.loup. RE2 object, options, Match dispatch, Replace/GlobalReplace/Extract/QuoteMeta, named groups, rune and string utilities; behind the E28.2 interface. Not ported because DuckDB never calls them: third_party/re2/re2/set.cc, third_party/re2/re2/filtered_re2.cc, third_party/re2/re2/prefilter.cc, third_party/re2/re2/prefilter_tree.cc, third_party/re2/re2/mimics_pcre.cc (dropped). Depends on: E28.8. Done when: E28.2-E28.4 pass on this implementation.

### E28.s3 · Conformance, performance and leaks (2027-06-12 to 2027-07-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E28.10 | tests/unit/regex and differential pattern corpus | task | p1 | wi_RE0EE31KYYEN |
| E28.11 | Regex sweep of the SQL suite | task | p1 | wi_R8XT9Y8YFSYM |
| E28.12 | Regex performance and leak check | task | p2 | wi_1Y9D9P74ERQN |

- **E28.10** Loup: tests/unit/regex. A corpus of patterns and inputs (RE2 syntax corner cases, Unicode classes, case folding, empty matches, invalid patterns) run through regexp_extract_all and regexp_replace on loup-duckdb and on the reference build (E00 oracle), comparing results and error messages. Depends on: E28.2. Done when: no difference on the corpus.

- **E28.11** Loup: tests/harness. Every file that uses regexp functions, SIMILAR TO, ~ and COLUMNS(regex) (42 files across test/sql/function/string, test/sql/parser, test/sql/pivot, test/sql/projection and others). Depends on: E28.3, E28.4, E18. Tests: test/sql/function/string/regexp_unicode_literal.test, test/sql/function/string/test_similar_to.test, test/sql/function/string/test_string_split_large.test_slow. Done when: all 42 files pass unchanged.

- **E28.12** Loup: tests/compat/perf, tools/leakcheck. Benchmarks against the reference; and a leak check (E35) of per-row pattern compilation (non-constant patterns) over 10M rows. Depends on: E28.11, E35. Tests: benchmark/micro/string/regexp_matches.benchmark, benchmark/micro/string/contains_reg.benchmark. Done when: within 1.5x of the reference and zero leaked bytes.

## E29 Codec integration: runtime codecs into files, storage and Parquet

2027-08-02 to 2028-01-28 · `wi_BW8CAYB9DEWS`

### E29.s1 · Codec interface, XXH64 entry and codec tests (2027-08-02 to 2027-09-15)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E29.1 | Design: one codec interface over the runtime, pinned to the reference library versions | task | p1 | wi_RZ29T3P356RK |
| E29.2 | xxHash64 for Parquet bloom filters | feature | p1 | wi_ET6AYST43V2G |
| E29.3 | tests/unit/codec: vectors, stream boundaries and large inputs | task | p1 | wi_7Y5DS1XJC21V |

- **E29.1** Upstream: third_party/miniz/miniz_wrapper.hpp, third_party/zstd/include/zstd.h, third_party/lz4/lz4.hpp, third_party/snappy/snappy.h, third_party/brotli/include/. Loup: source/lib/codec/codec.loup. A design note and the adapter interface every caller uses, so the switch from interim code to the codec package Loup builds (ask A8) or the source/lib fallbacks (E29.s4) is local (E29.16). It lists exactly what DuckDB calls: raw DEFLATE streaming inflate/deflate and CRC-32 (DuckDB writes and parses the gzip header and trailer itself); zstd one-shot compress/decompress, streaming CCtx/DCtx with reset_session_only and compression level, DStream/CStream with ZSTD_e_continue/ZSTD_e_end, bounds and error names; LZ4 block compress_default and decompress_safe; Snappy RawCompress, RawUncompress and GetUncompressedLength; Brotli one-shot encode at default quality, window and mode and streaming decode. Byte compatibility is against the vendored versions: miniz 10.0.3 (not zlib: gzip output from DuckDB is miniz output), zstd 1.5.6, lz4 1.9.4, the vendored snappy and brotli; the note records which outputs must be byte-identical (zstd storage segments and Parquet pages for D4 and file round trips) and which only need to decode both ways (temporary files). Depends on ask A3. Depends on: E00. Done when: the note is reviewed, the interface compiles against a stub, and its version requirements are sent to the A3 thread by the lead.

- **E29.2** Upstream: third_party/zstd/common/xxhash.cpp. Loup: source/lib/codec/xxhash.loup. Parquet bloom filters hash values with duckdb_zstd::XXH64 (seed 0) in extension/parquet/parquet_statistics.cpp and extension/parquet/include/writer/parquet_write_operators.hpp (E23). XXH64 comes from the codec package (ask A8, accepted in E36.19); until then, or if A8 is declined, it is ported here (one-shot, little-endian, with the exact handling of the 1-31 byte tails). Depends on: E29.1. Done when: the XXH64 reference test vectors pass and bloom filters written by the reference are probed correctly.

- **E29.3** Loup: tests/unit/codec. Per codec through the E29.1 interface: RFC and upstream test vectors, streaming with 1-byte input and output buffers, multi-member gzip, empty inputs, inputs over 4 GiB in streaming mode, and decoding output of the reference build (files generated once by the E00 oracle and checked in by hash). Depends on: E29.1. Done when: all pass on the host.

### E29.s2 · Wiring into files, storage and Parquet (2027-09-16 to 2027-10-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E29.4 | gzip file system on the runtime DEFLATE | feature | p1 | wi_W29CS40JB0PT |
| E29.5 | zstd file system for .zst files | feature | p1 | wi_BF7XDAXMV32B |
| E29.6 | zstd in storage segments and temporary files | feature | p1 | wi_6E61C78K3ZR3 |
| E29.7 | Parquet page codecs: read and write | feature | p1 | wi_A7RB83TDP2KY |

- **E29.4** Loup: source/common/gzip_file_system.loup. The MiniZStreamWrapper of src/common/gzip_file_system.cpp (E02) on the codec interface: gzip header parsing with FEXTRA/FNAME/FCOMMENT skipping and the unsupported-flag error, raw inflate, reset at member end so concatenated members and BGZF files read through, CRC-32 and ISIZE trailer on write, IsGZIP detection, compression auto-detection by extension for CSV and JSON. Depends on ask A3. Depends on: E29.1, E02. Tests: test/sql/copy/csv/test_copy_gzip.test, test/sql/copy/csv/test_bgzf_read.test, test/sql/copy/csv/test_compression_flag.test, test/sql/copy/csv/test_lineitem_gz.test, test/sql/copy/csv/csv_write_gz.test_slow, test/sql/copy/csv/test_multiple_big_compressed_csvs.test_slow, test/parquet/concatenated_gzip_members.test. Done when: the listed tests pass unchanged and .gz files written here are byte-identical to the reference's.

- **E29.5** Upstream: extension/parquet/include/zstd_file_system.hpp. Loup: source/extension/parquet/zstd_file_system.loup. ZStdStreamWrapper: streaming decompress and compress (ZSTD_e_continue, ZSTD_e_end on close), DStream in/out buffer sizes, default and minimum level, error names; registered by the parquet extension, which is why COPY ... (COMPRESSION zstd) needs it loaded. Depends on ask A3. Depends on: E29.1, E23. Tests: test/sql/copy/csv/zstd_fs.test, test/sql/copy/csv/zstd_crash.test, test/sql/copy/csv/csv_write_zstd.test_slow, test/sql/copy/csv/test_partition_compression.test, test/sql/json/test_json_copy.test_slow. Done when: the listed tests pass unchanged and .zst output is byte-identical to the reference.

- **E29.6** Loup: source/storage/compression/zstd.loup, source/storage/temporary_file_manager.loup. The codec calls of src/storage/compression/zstd.cpp (E14: per-vector frames for strings through a reused CCtx with reset_session_only and no dictionary, the compression_level setting, DCtx reuse across vectors) and of src/storage/temporary_file_manager.cpp (E13: ZSTD_compress of spilled blocks at the adaptive levels -5 to 5 of TemporaryCompressionLevel, with the size prefix and the bound check before ZSTD_decompress). Storage bytes must equal zstd 1.5.6 output (D4). Depends on ask A3. Depends on: E29.1, E14, E13. Tests: test/sql/storage/compression/zstd/. Done when: test/sql/storage/compression/zstd passes unchanged and a database written with force_compression='zstd' is byte-identical to the reference's.

- **E29.7** Loup: source/extension/parquet/codec.loup. The codec switch of extension/parquet/column_reader.cpp and extension/parquet/column_writer.cpp (E23): GZIP through MiniZStream with gzip framing, SNAPPY raw block with the length preamble, LZ4_RAW block, ZSTD one-shot at the COPY compression_level with the exact-size check on read, BROTLI one-shot encode and streaming decode, UNCOMPRESSED; the codec names accepted by COPY (lz4 maps to LZ4_RAW) and the reference error messages ("LZ4 decompression failure", "Brotli Decompression failure"). Depends on ask A3. Depends on: E29.1, E23. Tests: test/parquet/test_parquet_reader_compression.test, test/sql/copy/parquet/writer/, test/sql/copy/parquet/parquet_6044.test. Done when: the listed tests pass unchanged and Parquet files written with each codec are byte-identical to the reference's.

### E29.s3 · Verification, performance and leaks (2027-10-31 to 2027-12-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E29.8 | Byte compatibility against the reference build | task | p1 | wi_5B25BW9FHVEK |
| E29.9 | Corrupt and truncated compressed input | task | p2 | wi_7SDHGQ21T0D3 |
| E29.10 | Codec performance and leak check | task | p2 | wi_5CNE3DKEX9N9 |

- **E29.8** Loup: tests/compat/codec. For the same data and settings on both builds: COPY TO csv.gz, csv.zst and Parquet with every codec and level, a database with zstd-compressed segments, and a JSON file; compare files byte for byte and decode each side's output with the other. Depends on: E29.4, E29.5, E29.6, E29.7. Done when: identical for gzip, zstd, snappy, lz4 and brotli at the default and at the extreme levels.

- **E29.9** Loup: tests/unit/codec. Truncated and bit-flipped streams for every codec in CSV, JSON, Parquet and storage paths: errors are the reference's error class and message, never a crash or a hang. Depends on: E29.8. Tests: test/parquet/invalid_parquet.test, test/parquet/corrupted_bitwidth.test, test/parquet/parquet_fuzzer_issues.test. Done when: the listed tests pass unchanged and the corruption corpus matches the reference.

- **E29.10** Loup: tests/compat/perf, tools/leakcheck. Reading and writing gzip CSV and Parquet with each codec against the reference; a leak check (E35) of 10,000 compressed file open/read/close cycles and of a session spilling zstd-compressed temporary files. Depends on: E29.8, E35. Tests: benchmark/csv/, benchmark/parquet/. Done when: within 1.5x of the reference (runtime codec speed included) and zero leaked bytes.

### E29.s4 · Codecs in source/lib if ask A8 is declined, and the switch-over (2027-12-15 to 2028-01-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E29.11 | If ask A8 is declined: DEFLATE and CRC-32 compatible with miniz 10.0.3 | feature | p3 | wi_MPQ7H11QN9M8 |
| E29.12 | If ask A8 is declined: zstd decompressor | feature | p3 | wi_7VBDAV6ACRMX |
| E29.13 | If ask A8 is declined: zstd compressor at the levels DuckDB uses | feature | p3 | wi_K3ZTA3TTNYN4 |
| E29.14 | If ask A8 is declined: LZ4 and Snappy block codecs | feature | p3 | wi_WE17PE1N6D5D |
| E29.15 | If ask A8 is declined: Brotli decoder and encoder | feature | p3 | wi_4600HFND0KVB |
| E29.16 | Codec adapter onto Loup's codec package | task | p1 | wi_S146R0W8S5TG |

- **E29.11** Upstream: third_party/miniz/. Loup: source/lib/deflate/. If ask A8 is declined: inflate (all block types) and deflate with the miniz tdefl compressor's exact parsing and Huffman choices at the default level, so gzip output stays byte-identical, plus CRC-32. Replaces third_party/miniz. Depends on: E29.1. Done when: E29.3 and the gzip part of E29.8 pass on it.

- **E29.12** Upstream: third_party/zstd/decompress/, third_party/zstd/common/. Loup: source/lib/zstd/decompress/. If ask A8 is declined: frame and block decoding, FSE and Huffman tables, dictionaries by id (not used by DuckDB but required by RFC 8878 frames), skippable frames, checksums, streaming. Depends on: E29.1, E29.2. Done when: every zstd stream in the E29.3 corpus decodes.

- **E29.13** Upstream: third_party/zstd/compress/. Loup: source/lib/zstd/compress/. If ask A8 is declined: the zstd 1.5.6 compressor for levels -5 to 22 with its block splitter, match finders (fast, double-fast, lazy, opt) and entropy coding, producing the same bytes as the C library; multithreaded compression (zstdmt), the dictionary builder (third_party/zstd/dict/) and the deprecated zbuff API (third_party/zstd/deprecated/) are dropped. Depends on: E29.12. Done when: the zstd part of E29.8 passes on it.

- **E29.14** Upstream: third_party/lz4/, third_party/snappy/. Loup: source/lib/lz4/, source/lib/snappy/. If ask A8 is declined: LZ4 block compress_default and decompress_safe, Snappy raw format, both byte-identical to the vendored versions. Depends on: E29.1. Done when: the LZ4 and Snappy parts of E29.8 pass on them.

- **E29.15** Upstream: third_party/brotli/. Loup: source/lib/brotli/. If ask A8 is declined: the decoder with the built-in static dictionary (data tables, generated from the vendored dictionary), and the encoder at default quality and window producing the vendored library's bytes. Depends on: E29.1. Done when: the Brotli part of E29.8 passes on it.

- **E29.16** Loup: source/lib/codec/. Point the E29.1 interface at the codec package Loup builds (ask A8, accepted in E36.19, E36.24 and E36.31; reached through E36.2 until a Loup Lite release ships it), or at E29.11-E29.15 for any codec Loup declines. Remove the interim code: the test harness inflate (E00.24) and uncompressed temporary files (E13.12). Then run the codec unit tests and the file, storage and Parquet sweeps. Depends on: E36.31, E29.1, E36.2. Done when: E29.3 and E29.8 pass, interpreted and native.

## E30 Unicode: normalization, case mapping, graphemes (replaces utf8proc)

2027-02-01 to 2027-05-07 · `wi_MBGRZ9YHE5RB`

### E30.s1 · Data tables and UTF-8 (2027-02-01 to 2027-03-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E30.1 | Unicode property tables converted from utf8proc 2.9 (generated data tables) | task | p1 | wi_8DDW5VTB7A18 |
| E30.2 | UTF-8 validation, repair and code point conversion | feature | p1 | wi_3GF71NJSBXRT |

- **E30.1** Upstream: third_party/utf8proc/utf8proc_data.cpp, third_party/utf8proc/include/utf8proc.hpp. Loup: source/lib/unicode/data.loup, tools/gen/unicode. Data tables, generated: a tools/gen script converts the 17,000-line utf8proc_data.cpp (the property records, the two-stage index, the decomposition/case/composition sequence table, Unicode 15.1) into Loup constant tables with the same record layout (category, combining class, bidi, decomposition and case sequence indexes, comb index, charwidth, boundclass, indic_conjunct_break). Converting rather than regenerating from the UCD keeps utf8proc's own choices (its charwidth overrides for emoji and ambiguous characters). A second check regenerates the classes from UnicodeData.txt, GraphemeBreakProperty.txt, emoji-data.txt, DerivedCoreProperties.txt and EastAsianWidth.txt 15.1 and reports any difference. Whether the Loup runtime has Unicode tables matters only if they are exactly 15.1 with the same widths; otherwise these are used. Depends on: E00. Done when: the tables are committed with the script and input hashes, and a lookup of every code point returns the utf8proc record.

- **E30.2** Upstream: third_party/utf8proc/utf8proc_wrapper.cpp, third_party/utf8proc/include/utf8proc_wrapper.hpp. Loup: source/lib/unicode/utf8.loup. Utf8Proc::Analyze (ASCII, UTF8 or INVALID with the reason BYTE_MISMATCH or INVALID_UNICODE and the byte position used in error messages; surrogates and overlong forms rejected), IsValid, MakeValid with the replacement byte, RemoveInvalid, UTF8ToCodepoint, CodepointToUtf8, CodepointLength and utf8proc_iterate. Hot path: string validation in src/common/types/string_type.cpp and src/common/types/value.cpp, CSV and Parquet string readers, read_text. ASCII fast path required. Depends on: E30.1. Tests: test/sql/function/string/test_unicode.test, test/sql/function/string/test_ascii.test. Done when: the listed tests pass and the invalid-UTF-8 errors of the CSV reader match the reference.

### E30.s2 · Algorithms DuckDB uses (2027-03-05 to 2027-04-05)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E30.3 | Character properties: category and display width | feature | p1 | wi_DKG6CVT6VP55 |
| E30.4 | Simple case mapping | feature | p1 | wi_5Q1AZ1TAHE1A |
| E30.5 | NFC normalization and accent stripping | feature | p1 | wi_8SBPCEY686KX |
| E30.6 | Grapheme cluster boundaries | feature | p1 | wi_T1Q92P643CVX |

- **E30.3** Loup: source/lib/unicode/properties.loup. utf8proc_get_property, utf8proc_category (used by trim in extension/core_functions/scalar/string/trim.cpp and the CSV header sniffer in src/execution/operator/csv_scanner/sniffer/header_detection.cpp) and charwidth through Utf8Proc::RenderWidth (box renderer, tree renderers, the shell and its line editor). Depends on: E30.1. Tests: test/sql/function/string/test_trim.test, test/sql/function/string/test_pad.test. Done when: the listed tests pass and duckbox output with CJK and emoji matches the reference.

- **E30.4** Loup: source/lib/unicode/case.loup. Utf8Proc::CodepointToUpper/CodepointToLower (utf8proc_toupper/tolower): one-to-one simple mappings only, so upper('ß') stays 'ß' and lengths never change; used by src/function/scalar/string/caseconvert.cpp (upper, lower, ILIKE and the NOCASE collation through lower). ASCII fast path required. Depends on: E30.1. Tests: test/sql/function/string/test_caseconvert.test, test/sql/function/string/like_unicode.test. Done when: the listed tests pass and every code point maps as in the reference.

- **E30.5** Upstream: third_party/utf8proc/utf8proc.cpp. Loup: source/lib/unicode/normalize.loup. utf8proc_decompose_char and utf8proc_normalize_utf32 with the options DuckDB passes: STABLE|COMPOSE for NFC (Utf8Proc::Normalize, nfc_normalize and the NFC collation) and STABLE|COMPOSE|STRIPMARK for utf8proc_remove_accents (strip_accents and the NOACCENT collation): canonical decomposition, Hangul syllables, canonical ordering by combining class, composition with the exclusions. The NFD/NFKC/case-fold entry points of utf8proc are not called and are not ported. Depends on: E30.1. Tests: test/sql/function/string/strip_accents.test, test/sql/collate/test_collate_accent_insensitive.test. Done when: the listed tests pass and NormalizationTest.txt 15.1 passes for NFC (E30.7).

- **E30.6** Loup: source/lib/unicode/grapheme.loup. utf8proc_grapheme_break_stateful with the extended rules of Unicode 15.1 (including GB9c with Indic_Conjunct_Break and the regional-indicator and emoji ZWJ state), Utf8Proc::NextGraphemeCluster, PreviousGraphemeCluster, GraphemeCount and GraphemeIterator; used by length_grapheme, substring_grapheme and reverse, the box renderer, the shell line editor and query error carets (src/parser/query_error_context.cpp). Depends on: E30.1. Tests: test/sql/function/string/test_complex_unicode.test, test/sql/function/string/test_reverse.test, test/sql/function/string/test_length.test. Done when: the listed tests pass and GraphemeBreakTest.txt 15.1 passes (E30.7).

### E30.s3 · Conformance, performance and leaks (2027-04-06 to 2027-05-07)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E30.7 | tests/unit/unicode: conformance files and exhaustive comparison | task | p1 | wi_QG7ABKCXGQE4 |
| E30.8 | Unicode string suite sweep | task | p1 | wi_42KNPPVAVEF1 |
| E30.9 | Unicode performance and leak check | task | p2 | wi_Z36J0HQ4E5MY |

- **E30.7** Loup: tests/unit/unicode. NormalizationTest.txt (NFC column) and GraphemeBreakTest.txt at Unicode 15.1, and an exhaustive run over all 1,114,112 code points comparing upper, lower, nfc_normalize, strip_accents, length_grapheme and the display width with values dumped from the reference build through SQL (E00 oracle). Depends on: E30.s2. Done when: zero differences.

- **E30.8** Loup: tests/harness. The string function and collation files that exercise Unicode. Depends on: E30.s2, E18. Tests: test/sql/function/string/test_instr_utf8.test, test/sql/function/string/test_bit_length.test, test/sql/function/string/regexp_unicode_literal.test, test/sql/collate/test_collate_case_insensitive.test, test/sql/collate/test_default_collations.test. Done when: the listed files and those named in E30.2-E30.6 pass unchanged.

- **E30.9** Loup: tests/compat/perf, tools/leakcheck. length, upper/lower, nfc_normalize and validation over the long and short string benchmarks against the reference; a leak check (E35) of 10M normalizations. Depends on: E30.8, E35. Tests: benchmark/micro/string/length_long.benchmark, benchmark/micro/string/length_short.benchmark. Done when: within 1.3x of the reference and zero leaked bytes.

## E31 ICU replacement: time zones, TIMESTAMPTZ, collations

2027-08-02 to 2028-03-31 · `wi_VNRXFZNYWKZR`

### E31.s1 · Design, ICU data and the resource reader (2027-08-02 to 2027-09-18)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E31.1 | Design: what replaces ICU, and the behaviours that must carry over | task | p1 | wi_B744MSD18K15 |
| E31.2 | ICU data file embedded (generated data tables) | task | p1 | wi_ZK3Y11VT4G1D |
| E31.3 | ICU common data, resource bundles and locales | feature | p1 | wi_8502MM251XMC |

- **E31.1** Upstream: extension/icu/scripts/makedata.sh, extension/icu/scripts/inline-data.py, extension/icu/filters.json, extension/icu/include/icu-helpers.hpp. Loup: source/lib/icu/, source/extension/icu/. A design note. The ICU library (437k lines) is not ported; only the ICU classes the extension calls are written in Loup under source/lib/icu: Calendar and its subclasses, TimeZone/OlsonTimeZone, Collator with precompiled tailorings, Locale, and a resource-bundle reader. The data is not taken from IANA or CLDR sources but from the exact file DuckDB ships: makedata.sh builds ICU 66.1 code with ICU 77.1 collation data and tzdata 2026d (icu-data icunew/2026d/44, zoneinfo64 format), filtered by filters.json, inlined into stubdata.cpp. Behaviours to carry over: ICU fields are milliseconds (DuckDB adds the micros), lenient set/add with ICU's skipped and repeated wall-time resolution, proleptic Gregorian through ucal_setGregorianChange(U_DATE_MIN) in icu-datefunc.cpp but NOT in icu-table-range.cpp (range() over TIMESTAMPTZ before 1582-10-15 uses ICU's Julian switch), ISO week settings set per call in icu-datepart.cpp and icu-datesub.cpp, and the default time zone from the host (TZ, /etc/localtime; UTC on Helios unless configured). Depends on: E01, E03. Done when: the note is reviewed and each later item cites the ICU sources it ports.

- **E31.2** Upstream: extension/icu/third_party/icu/stubdata/stubdata.cpp. Loup: source/lib/icu/data/icudt66l.loup, tools/gen/icu. Data tables, generated: a tools/gen script reads the byte array of stubdata.cpp (the 4,026,016-byte icudt66l.dat with 189 items: zoneinfo64.res, metaZones.res, timezoneTypes.res, windowsZones.res, supplementalData.res, keyTypeData.res, likelySubtags.res and 170 collation items including the root ucadata) and emits a Loup byte constant plus its table of contents. Updating tzdata later means rerunning makedata.sh upstream-style and this script (procedure in E31.17). Depends on: E31.1. Done when: the embedded bytes hash equal to the upstream array and the TOC lists the same 189 items.

- **E31.3** Upstream: extension/icu/third_party/icu/common/udata.cpp, extension/icu/third_party/icu/common/ucmndata.cpp, extension/icu/third_party/icu/common/uresdata.cpp, extension/icu/third_party/icu/common/uresbund.cpp, extension/icu/third_party/icu/common/resource.cpp, extension/icu/third_party/icu/common/locid.cpp, extension/icu/third_party/icu/common/uloc.cpp, extension/icu/third_party/icu/common/uloc_tag.cpp, extension/icu/third_party/icu/common/loclikely.cpp. Loup: source/lib/icu/data.loup, source/lib/icu/resource.loup, source/lib/icu/locale.loup. Item lookup in the common-data TOC, the resource bundle format (tables, arrays, UTF-16 strings, int vectors, binaries, aliases, the parent/root fallback chain), and the subset of Locale used: language_COUNTRY ids, @calendar= keywords, BCP 47 tags with -u- extensions such as und-u-ks-level1-kc-true, isBogus. Depends on: E31.2. Done when: unit tests read every resource the later items need and equal an ICU dump.

### E31.s2 · Time zones and calendars (2027-09-19 to 2027-11-06)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E31.4 | Time zone database: OlsonTimeZone over zoneinfo64 | feature | p1 | wi_DDD2VQAYZKQX |
| E31.5 | Gregorian calendar engine and the extension's calendar bridge | feature | p1 | wi_CFMJ7HM2GJMN |
| E31.6 | Non-Gregorian calendars | feature | p3 | wi_V99E1GPYVTER |

- **E31.4** Upstream: extension/icu/third_party/icu/i18n/olsontz.cpp, extension/icu/third_party/icu/i18n/timezone.cpp, extension/icu/third_party/icu/i18n/simpletz.cpp, extension/icu/third_party/icu/i18n/basictz.cpp, extension/icu/third_party/icu/i18n/zonemeta.cpp, extension/icu/third_party/icu/i18n/tzrule.cpp, extension/icu/third_party/icu/i18n/tztrans.cpp, extension/icu/third_party/icu/common/putil.cpp. Loup: source/lib/icu/timezone.loup, source/lib/icu/olsontz.loup. Zones and links from zoneinfo64.res (pre-32-bit, 32-bit and post-32-bit transitions, type offsets, the final SimpleTimeZone rule for future dates), createTimeZone with custom GMT+hh:mm ids and Etc/Unknown, createEnumeration in ICU order, getEquivalentID (the pg_timezone_names abbrev column picks the shortest equivalent id), getCanonicalID, getOffset(date, local, raw, dst), and host zone detection through the platform layer (E01) instead of putil.cpp. Depends on: E31.3. Tests: test/sql/timezone/test_icu_timezone.test. Done when: offsets of every zone at every hour from 1900 to 2100 equal the reference (E31.16).

- **E31.5** Upstream: extension/icu/third_party/icu/i18n/calendar.cpp, extension/icu/third_party/icu/i18n/gregocal.cpp, extension/icu/third_party/icu/i18n/gregoimp.cpp, extension/icu/third_party/icu/i18n/ucal.cpp, extension/icu/icu-datefunc.cpp, extension/icu/include/icu-datefunc.hpp, extension/icu/include/tz_calendar.hpp. Loup: source/lib/icu/calendar.loup, source/lib/icu/gregocal.loup, source/extension/icu/icu_datefunc.loup. Field computation from milliseconds with the zone offset, setTime/getTime, set/add/roll in lenient mode, first day of week and minimal days, skipped and repeated wall-time handling, the Gregorian change date; ICUDateFunc::BindData (TimeZone and Calendar settings, InitCalendar), SetTime, GetField, SubtractField and the TZCalendar wrapper. Depends on: E31.4. Tests: test/sql/timezone/icu_calendar_operations.test. Done when: field extraction for every day from year -10000 to 10000 in five zones equals the reference (E31.16).

- **E31.6** Upstream: extension/icu/third_party/icu/i18n/japancal.cpp, extension/icu/third_party/icu/i18n/erarules.cpp, extension/icu/third_party/icu/i18n/buddhcal.cpp, extension/icu/third_party/icu/i18n/taiwncal.cpp, extension/icu/third_party/icu/i18n/persncal.cpp, extension/icu/third_party/icu/i18n/islamcal.cpp, extension/icu/third_party/icu/i18n/hebrwcal.cpp, extension/icu/third_party/icu/i18n/chnsecal.cpp, extension/icu/third_party/icu/i18n/dangical.cpp, extension/icu/third_party/icu/i18n/astro.cpp, extension/icu/third_party/icu/i18n/indiancal.cpp, extension/icu/third_party/icu/i18n/cecal.cpp, extension/icu/third_party/icu/i18n/coptccal.cpp, extension/icu/third_party/icu/i18n/ethpccal.cpp. Loup: source/lib/icu/calendars/. The calendars the Calendar setting accepts and icu_calendar_names() lists (japanese with eras from supplementalData, buddhist, roc, persian, the islamic variants including umalqura, hebrew, chinese and dangi on the astronomical code, indian, coptic, ethiopic, iso8601), and TZCalendar::SupportsIntervals for calendars with 13 months. Depends on: E31.5. Tests: test/sql/timezone/test_icu_calendar.test. Done when: test_icu_calendar.test passes unchanged.

### E31.s3 · TIMESTAMPTZ functions of the icu extension (2027-11-07 to 2027-12-24)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E31.7 | Time zone conversion, casts and current time | feature | p1 | wi_4QMBWJM9WF7M |
| E31.8 | date_part, extract and the struct form over TIMESTAMPTZ | feature | p1 | wi_1MGKNSM6PDCR |
| E31.9 | date_trunc and time_bucket over TIMESTAMPTZ | feature | p1 | wi_3M58MA79EFC3 |
| E31.10 | Interval arithmetic, age and date_diff over TIMESTAMPTZ | feature | p1 | wi_34Q3VV7CVG87 |
| E31.11 | range and generate_series over TIMESTAMPTZ | feature | p1 | wi_WGVKJ4N8GEKR |
| E31.12 | strftime and strptime with time zones; VARCHAR casts | feature | p1 | wi_WH9TG203DC05 |

- **E31.7** Upstream: extension/icu/icu-timezone.cpp, extension/icu/include/icu-timezone.hpp, extension/icu/icu-makedate.cpp, extension/icu/include/icu-makedate.hpp, extension/icu/include/icu-casts.hpp, extension/icu/icu-current.cpp, extension/icu/include/icu-current.hpp. Loup: source/extension/icu/icu_timezone.loup, source/extension/icu/icu_makedate.loup. pg_timezone_names(), timezone()/AT TIME ZONE in both directions, current_localtimestamp and current_localtime, the TIMESTAMP and TIMESTAMPTZ casts (and their disabling setting with the reference error), TIMESTAMPTZ to DATE and TIME_TZ, make_timestamptz, get_current_time and current_date/today in the session zone. Depends on: E31.5. Tests: test/sql/timezone/test_icu_casts.test, test/sql/timezone/disable_timestamptz_casts.test, test/sql/types/timestamp/test_timestamp_to_tz_cast.test, test/sql/types/timestamp/timestamp_timezone_cast.test, test/sql/types/timestamp/utc_offset.test, test/sql/function/timetz/test_icu_cast.test, test/sql/function/timestamp/test_icu_makedate.test, test/sql/function/timestamp/current_timestamp.test, test/sql/function/timestamp/current_time.test. Done when: the listed tests pass unchanged.

- **E31.8** Upstream: extension/icu/icu-datepart.cpp, extension/icu/include/icu-datepart.hpp. Loup: source/extension/icu/icu_datepart.loup. Every part (era to microsecond, ISO week and year with Monday/4-day settings, julian, epoch, timezone, timezone_hour/minute), the multi-part struct variant with its serialized bind data, last_day, dayname and monthname. Depends on: E31.5. Tests: test/sql/function/timestamp/test_icu_datepart.test. Done when: the test passes unchanged.

- **E31.9** Upstream: extension/icu/icu-datetrunc.cpp, extension/icu/include/icu-datetrunc.hpp, extension/icu/icu-timebucket.cpp, extension/icu/include/icu-timebucket.hpp. Loup: source/extension/icu/icu_datetrunc.loup, source/extension/icu/icu_timebucket.loup. Truncation in local time across DST changes; time_bucket with width in micros, days or months, origin and offset arguments, the default origins, and a time zone argument. Depends on: E31.5. Tests: test/sql/function/timestamp/test_icu_datetrunc.test, test/sql/function/timestamp/test_icu_time_bucket_timestamptz.test. Done when: the listed tests pass unchanged.

- **E31.10** Upstream: extension/icu/icu-dateadd.cpp, extension/icu/include/icu-dateadd.hpp, extension/icu/icu-datesub.cpp, extension/icu/include/icu-datesub.hpp. Loup: source/extension/icu/icu_dateadd.loup, source/extension/icu/icu_datesub.loup. TIMESTAMPTZ plus and minus INTERVAL (months and days in local calendar time, micros on the instant), timestamp subtraction and age() in calendar terms, date_diff and date_sub by part. Depends on: E31.5. Tests: test/sql/function/timestamp/test_icu_dateadd.test, test/sql/function/timestamp/test_icu_datesub.test, test/sql/function/timestamp/test_icu_age.test, test/sql/function/timestamp/test_icu_datediff.test. Done when: the listed tests pass unchanged.

- **E31.11** Upstream: extension/icu/icu-list-range.cpp, extension/icu/include/icu-list-range.hpp, extension/icu/icu-table-range.cpp, extension/icu/include/icu-table-range.hpp. Loup: source/extension/icu/icu_range.loup. List and table forms, steps of months, days and micros in the session calendar, inclusive and exclusive ends, infinities and the errors; the table form keeps ICU's Julian switch (E31.1). Depends on: E31.10. Tests: test/sql/table_function/icu_range_timestamptz.test, test/sql/table_function/range_function_lateral.test, test/sql/table_function/range_non_foldable.test. Done when: the listed tests pass unchanged.

- **E31.12** Upstream: extension/icu/icu-strptime.cpp, extension/icu/include/icu-strptime.hpp. Loup: source/extension/icu/icu_strptime.loup. strptime/try_strptime returning TIMESTAMPTZ when a format has %z or %Z (zone names resolved through E31.4, offsets clearing the TZ for each row), strftime of TIMESTAMPTZ in the session zone, the VARCHAR to TIMESTAMPTZ and TIME_TZ casts and TIMESTAMPTZ to VARCHAR with the +HH[:MM[:SS]] offset; on top of the core StrpTimeFormat/StrfTimeFormat (E18). Depends on: E31.7, E18. Tests: test/sql/function/timestamp/test_icu_strftime.test, test/sql/function/timestamp/test_icu_strptime.test. Done when: the listed tests pass unchanged.

### E31.s4 · Collations and the extension (2027-12-25 to 2028-02-11)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E31.13 | Collation data: root, tailorings and settings | feature | p2 | wi_1BXKMPN5XRAK |
| E31.14 | Collation elements and ICU sort keys | feature | p2 | wi_QB2AMRF09VNT |
| E31.15 | icu extension: registration, settings, collations and calendar names | feature | p1 | wi_FE5SW47DFJPK |

- **E31.13** Upstream: extension/icu/third_party/icu/i18n/collationdatareader.cpp, extension/icu/third_party/icu/i18n/collationtailoring.cpp, extension/icu/third_party/icu/i18n/collationroot.cpp, extension/icu/third_party/icu/i18n/collationdata.cpp, extension/icu/third_party/icu/i18n/collationrootelements.cpp, extension/icu/third_party/icu/i18n/collationsettings.cpp, extension/icu/third_party/icu/i18n/ucol_res.cpp, extension/icu/third_party/icu/i18n/coll.cpp. Loup: source/lib/icu/collation/data.loup. Load the precompiled root and per-locale tailoring binaries from the embedded data (no rule builder is needed: genrb compiled the tailorings), apply settings from locale keywords (strength, case level, alternate handling), Collator::createInstance by locale with fallback, getAvailableLocales in ICU order. Depends on: E31.3. Done when: every available locale loads and its settings equal an ICU dump.

- **E31.14** Upstream: extension/icu/third_party/icu/i18n/collationiterator.cpp, extension/icu/third_party/icu/i18n/utf16collationiterator.cpp, extension/icu/third_party/icu/i18n/collationfcd.cpp, extension/icu/third_party/icu/i18n/collationkeys.cpp, extension/icu/third_party/icu/i18n/collation.cpp, extension/icu/third_party/icu/i18n/rulebasedcollator.cpp, extension/icu/third_party/icu/common/normalizer2impl.cpp, extension/icu/third_party/icu/common/norm2_nfc_data.h. Loup: source/lib/icu/collation/iterator.loup, source/lib/icu/collation/sortkey.loup. Collation element iteration with contractions, expansions, implicit weights and FCD checks (the NFC data is compiled into ICU, not in the data file), and getSortKey: primary compression, secondary/tertiary/case/quaternary levels, exactly ICU's bytes, because icu_sort_key and every COLLATE ordering expose them. Depends on: E31.13, E30. Tests: test/sql/collate/test_icu_collate.test. Done when: sort keys of a corpus in every collation equal the reference (E31.16).

- **E31.15** Upstream: extension/icu/icu_extension.cpp, extension/icu/include/icu_extension.hpp. Loup: source/extension/icu/icu_extension.loup. LoadInternal: one icu_collate_<locale> collation per available locale (language or language_COUNTRY), icu_noaccent with tag und-u-ks-level1-kc-true, icu_sort_key, the hex sort key output and the serialized bind data (language, country, tag); the TimeZone and Calendar options with host defaults and their set callbacks (GetNormalizedTimeZone mapping UTC+NN to Etc/GMT-N, the case-insensitive retry and the "did you mean" candidates error); icu_calendar_names(); static registration (D7) so `require icu` is satisfied. Depends on: E31.4, E31.14, E24. Tests: test/sql/settings/settings_icu.test, test/sql/collate/icu_collation_propagation.test, test/sql/collate/test_collate_and_grouping_sets.test, test/sql/collate/test_icu_extensive.test_slow. Done when: the listed tests pass unchanged.

### E31.s5 · Conformance, data updates, performance and leaks (2028-02-12 to 2028-03-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E31.16 | tests/unit/icu: exhaustive comparison with the reference | task | p1 | wi_NH5NR4VWQ800 |
| E31.17 | Every `require icu` file passes unchanged; tzdata update procedure | task | p1 | wi_M9MC7MQADNW1 |
| E31.18 | TIMESTAMPTZ performance and leak check | task | p2 | wi_VNBH1066CZEN |

- **E31.16** Loup: tests/unit/icu. Through SQL on both builds (E00 oracle): offsets and DST flags of every zone hourly 1900-2100, date parts of every day in five zones over a wide year range, icu_sort_key of a multilingual corpus in every collation, and each non-Gregorian calendar over 200 years. Depends on: E31.s3, E31.s4. Done when: zero differences.

- **E31.17** Loup: tests/harness, tools/gen/icu. The 63 files that `require icu` (test/sql/function/timestamp, test/sql/timezone, test/sql/types/timestamp, test/sql/collate, test/sql/table_function, test/sql/copy/csv, test/optimizer, test/fuzzer, test/issues and others); and a written, tested procedure to move to a new tzdata release the way upstream does (makedata.sh with a new icunew directory, then E31.2). Depends on: E31.16. Tests: test/sql/timezone, test/sql/function/timestamp/test_last_modified.test, test/sql/types/timestamp/infinity_cast_coverage.test, test/sql/function/timetz/timetz_group_by.test. Done when: all 63 files pass unchanged and the update procedure has been run once on a test copy.

- **E31.18** Loup: tests/compat/perf, tools/leakcheck. ICU extraction benchmarks against the reference, plus date_trunc and AT TIME ZONE over 100M rows; a leak check (E35) of calendar cloning per thread and per query. Depends on: E31.17, E35. Tests: benchmark/micro/date/extract_multiple_icu.benchmark, benchmark/micro/date/extract_struct_icu.benchmark. Done when: within 1.5x of the reference and zero leaked bytes.

## E32 Number formatting and parsing (replaces fmt and fast_float)

2027-01-18 to 2027-04-30 · `wi_J6XE4ZVY6RDX`

### E32.s1 · Design and floating point (2027-01-18 to 2027-02-20)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E32.1 | Design: number text conversion without libc, pinned to fmt 6.1.2 and DuckDB's fast_float | task | p1 | wi_1SX017V2NSBM |
| E32.2 | Shortest round-trip float and double to text | feature | p1 | wi_BXTKEE5HV3CV |
| E32.3 | Correctly rounded fixed and exponent formatting at any precision | feature | p1 | wi_EYMAZZ9PNXCH |
| E32.4 | Correctly rounded float parsing with strict mode and decimal separator | feature | p1 | wi_Q1BNRWC48RY1 |

- **E32.1** Upstream: third_party/fmt/, third_party/fast_float/. Loup: source/lib/fmt/, source/lib/fast_float/. A design note. Call sites of the vendored fmt 6.1.2 (patched by DuckDB for hugeint and thousands separators): src/common/operator/string_cast.cpp (float and double to VARCHAR with "{}"), src/common/types/geometry.cpp (WKT output), src/common/operator/cast_operators.cpp (pointer as "0x{:x}"), src/common/exception_format_value.cpp (StringUtil::Format, every error message), src/common/tree_renderer/yaml_tree_renderer.cpp ("\u%04x"), extension/core_functions/scalar/string/printf.cpp, and the two-digit table used by src/include/duckdb/common/types/cast_helpers.hpp and src/function/scalar/strftime_format.cpp. Call sites of the vendored fast_float (modified with strict mode and a decimal separator): src/include/duckdb/common/operator/double_cast_operator.hpp, src/common/types/geometry.cpp, src/common/types/geometry_crs.cpp. fmt falls back to the C library snprintf for precisions above 17, for Grisu failures and for %a; Loup has no libc, so those paths need an exact implementation. Record whether the Loup runtime already offers shortest round-trip printing and correctly rounded parsing; it is used only if its output text is identical. Depends on: E00. Done when: the note is reviewed and the source/lib/fmt interface is fixed for E02, E04 and E18.

- **E32.2** Upstream: third_party/fmt/include/fmt/format-inl.h. Loup: source/lib/fmt/float_shortest.loup. fmt "{}" for float and double exactly as 6.1.2 prints it: shortest digits that round-trip (Grisu with the bigint fallback_format; floats use single-precision boundaries), fixed notation when the decimal exponent is in [-4, 16) and otherwise exponent form such as 1e+16 or 1.5e-07, "-0", inf and nan spellings; used by DOUBLE/FLOAT to VARCHAR and WKT output. Depends on: E32.1. Tests: test/sql/types/float/ieee_floating_points.test, test/sql/types/float/nan_cast.test, test/sql/types/float/infinity_test.test. Done when: the listed tests pass and 10^8 random bit patterns plus the edge-case corpus print identically to the reference (E32.9).

- **E32.3** Upstream: third_party/fmt/include/fmt/format.h. Loup: source/lib/fmt/float_precision.loup. The precision paths of fmt (%f, %e, %g, %.Nf, {:.Nf}, {:e}): Grisu with a precision and, where fmt calls snprintf (precision above 17, Grisu failure, %a hexadecimal floats), an exact big-integer decimal expansion that prints what glibc printf prints, including round-half-even on exact ties and trailing-zero removal for %g. Depends on: E32.2. Done when: a corpus of doubles at precisions 0-40 in every conversion equals the reference.

- **E32.4** Upstream: third_party/fast_float/fast_float/fast_float.h. Loup: source/lib/fast_float/parse.loup. from_chars for float and double: the fast path, Eisel-Lemire, and the big-decimal fallback for hard cases, so every input rounds to the nearest double; DuckDB's changes (the decimal_separator argument used by CSV with decimal_separator=',', strict mode rejecting leading plus, leading zeros and trailing text), inf/infinity/nan spellings, and TryDoubleCast's whitespace handling. Callers: VARCHAR to DOUBLE casts, the CSV reader, WKT and CRS parsing. Depends on: E32.1, E04. Tests: test/sql/types/float/nan_test.test. Done when: the hard-case corpus (E32.9) parses to the same bits as the reference and the test passes.

### E32.s2 · Formatting engines and the SQL functions (2027-02-21 to 2027-03-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E32.5 | printf-style formatting engine | feature | p1 | wi_VASDF26V6HCJ |
| E32.6 | Brace-style formatting engine | feature | p1 | wi_90JE3RJP3FF7 |
| E32.7 | printf() and format() SQL functions | feature | p1 | wi_GX30WPM738KE |
| E32.8 | Two-digit table and integer text helpers | feature | p1 | wi_00AVAMXNMZFZ |

- **E32.5** Upstream: third_party/fmt/include/fmt/printf.h. Loup: source/lib/fmt/printf.loup. fmt::vsprintf with the printf context as DuckDB uses it: flags (-, +, space, #, 0), width and precision including *, length modifiers accepted and ignored, %s %d %i %u %x %X %o %c %e %f %g %a %p %%, hugeint and uhugeint arguments, the DuckDB thousands-separator flags (%,d %.d %_d %'d), and fmt's error messages for bad format strings. Used by StringUtil::Format (src/common/exception_format_value.cpp, E02), so every error message depends on it. Depends on: E32.3. Tests: test/sql/function/string/test_printf.test. Done when: the test passes and a format-string corpus with mixed arguments renders identically to the reference.

- **E32.6** Upstream: third_party/fmt/include/fmt/core.h, third_party/fmt/format.cc, third_party/fmt/include/fmt/ostream.h. Loup: source/lib/fmt/format.loup. fmt::vformat: {} and {n} replacement fields, format specs (fill, align, sign, #, 0, width, precision, type), the DuckDB separators {:,} and {:_}, hugeint arguments, and the error text for malformed fields; also the "0x{:x}" pointer cast. Depends on: E32.3. Tests: test/sql/function/string/test_format.test, test/sql/function/string/test_format_extensions.test. Done when: the listed tests pass unchanged.

- **E32.7** Upstream: extension/core_functions/scalar/string/printf.cpp. Loup: source/extension/core_functions/scalar/string/printf.loup. Binding (integers widened to BIGINT/UBIGINT, hugeints kept, DECIMAL cast to DOUBLE, other types cast to VARCHAR, parameters rebound), constant-NULL short cut, per-row format strings, and the two engines of E32.5 and E32.6. Depends on: E32.5, E32.6, E18. Tests: test/sql/function/string/test_printf.test, test/sql/function/string/test_format.test. Done when: the listed tests pass unchanged.

- **E32.8** Loup: source/lib/fmt/digits.loup. The duckdb_fmt::internal::data::digits table and the digit-pair loops that src/include/duckdb/common/types/cast_helpers.hpp (integer, hugeint and decimal to text) and src/function/scalar/strftime_format.cpp use, exposed for E03, E04 and E18. Depends on: E32.1. Done when: integer and decimal casts to VARCHAR use it with unit tests.

### E32.s3 · Conformance, performance and leaks (2027-03-27 to 2027-04-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E32.9 | tests/unit/numfmt: corpora against the reference | task | p1 | wi_SYWK3ZA29J6Y |
| E32.10 | Float and formatting suite sweep | task | p1 | wi_XB3XVVYG1T6E |
| E32.11 | Number conversion performance and leak check | task | p2 | wi_WX0BZWJBHRKJ |

- **E32.9** Loup: tests/unit/numfmt. Through SQL on both builds (E00 oracle): 10^8 random double and float bit patterns cast to VARCHAR and back, a hard-case parsing corpus (halfway cases, long mantissas, subnormals, exponents at the limits), printf and format corpora across every conversion and flag. Depends on: E32.s1, E32.s2. Done when: zero differences.

- **E32.10** Loup: tests/harness. Depends on: E32.9, E18. Tests: test/sql/types/float, test/sql/function/string/format_bytes.test. Done when: test/sql/types/float (12 files) and the printf and format files pass unchanged.

- **E32.11** Loup: tests/compat/perf, tools/leakcheck. Cast benchmarks against the reference, plus reading a CSV of 100M doubles; a leak check (E35) of 10M printf calls with varied formats. Depends on: E32.10, E35. Tests: benchmark/micro/cast/cast_double_string.benchmark, benchmark/micro/cast/cast_decimal_double_1.benchmark. Done when: within 1.2x of the reference and zero leaked bytes.

## E33 Cryptography: digests, AES for encrypted files, signatures

2027-05-03 to 2027-08-27 · `wi_87X55HK70XAB`

### E33.s1 · Design and digests (2027-05-03 to 2027-06-10)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E33.1 | Design: the crypto interface and the encryption provider model | task | p1 | wi_GZTPRZ86JY1N |
| E33.2 | MD5 in the crypto layer: md5.test on the E00.46 port | task | p2 | wi_A76SJQR07F6S |
| E33.3 | SHA-1 | feature | p1 | wi_0T4CQ7AF6HSJ |
| E33.4 | SHA-256 on loup.crypto.hash | feature | p1 | wi_44V52Y8AX7K2 |
| E33.5 | Key derivation, key cache, key wiping and encryption metadata | feature | p1 | wi_8SMZCYWZ9RH6 |

- **E33.1** Upstream: third_party/mbedtls/mbedtls_wrapper.cpp, third_party/mbedtls/include/mbedtls_wrapper.hpp, src/common/encryption_state.cpp, src/include/duckdb/common/encryption_state.hpp. Loup: source/lib/crypto/crypto.loup, source/common/encryption_state.loup. A design note. What DuckDB calls (MbedTlsWrapper): SHA1State, SHA256State (AddBytes, AddSalt, FinishHex, FinalizeDerivedKey), ComputeSha256Hash, ToBase16, IsValidSha256Signature, AESStateMBEDTLS (GCM and CTR with 128/192/256-bit keys, AAD, Process, Finalize, tag), SecureClearData and random data. Not called in-tree and dropped: Hmac256 (only httpfs uses it), the rest of mbedtls (platform, PSA, cipher modes other than GCM/CTR); PBKDF2 exists in v1.5.6 only as a KeyDerivationFunction name in encryption_types.cpp, the one KDF implemented is SHA-256. The provider model: upstream picks mbedtls (read-only unless force_mbedtls_unsafe) or OpenSSL from httpfs (out of scope, D1) through EncryptionUtil; decide that loup-duckdb behaves like a reference build without httpfs by default, so errors and settings match, and how the runtime AES-GCM (ask A4) is registered. The EncryptionState virtual interface becomes a Loup interface. Depends on: E01, E02. Done when: the note is reviewed by the lead.

- **E33.2** Loup: source/common/crypto/md5.loup. The MD5 port itself moved to E00.46 (decided 2026-12-19: the runner needs it first). Here: fold it into the crypto layer of E33.1 next to SHA-1 and SHA-256, and check the SQL functions md5(), md5_number() and md5_number_lower/upper (src/function/scalar/string/md5.cpp, E18.36) on it. Depends on: E33.1, E00.46. Tests: test/sql/function/string/md5.test. Done when: RFC 1321 vectors pass and md5.test passes unchanged.

- **E33.3** Upstream: third_party/mbedtls/library/sha1.cpp, third_party/mbedtls/include/sha1_alt.h. Loup: source/lib/crypto/sha1.loup. SHA1State for sha1() (src/function/scalar/string/sha1.cpp, E18): Loup Lite has no SHA-1, so a Loup implementation here unless the runtime adds it. Depends on: E33.1. Tests: test/sql/function/string/sha1.test. Done when: FIPS 180-4 vectors pass and sha1.test passes unchanged.

- **E33.4** Upstream: third_party/mbedtls/library/sha256.cpp, third_party/mbedtls/library/md.cpp, third_party/mbedtls/include/sha256_alt.h. Loup: source/lib/crypto/sha256.loup. SHA256State and ComputeSha256Hash over loup.crypto.hash (already in Lite): sha256() (src/function/scalar/string/sha256.cpp, E18), the database identifier and key checks in src/storage/storage_manager.cpp, key derivation (E33.5) and extension signature hashing in src/main/extension/extension_load.cpp. Depends on: E33.1. Tests: test/sql/function/string/sha256.test. Done when: FIPS 180-4 vectors pass and sha256.test passes unchanged.

- **E33.5** Upstream: src/common/encryption_key_manager.cpp, src/include/duckdb/common/encryption_key_manager.hpp, src/common/encryption_functions.cpp, src/include/duckdb/common/encryption_functions.hpp, src/common/encryption_types.cpp, src/include/duckdb/common/encryption_types.hpp. Loup: source/common/encryption_key_manager.loup, source/common/encryption_functions.loup, source/common/encryption_types.loup. EncryptionKeyManager: base64 key decoding with the raw-string fallback, KDF = SHA-256 over the 16-byte database identifier salt and the key, derived keys cached in the object cache under random key ids, and SecureClearData wiping of every user and derived key copy (a wipe the compiler may not remove); EncryptionEngine with AAD and temporary-file keys; EncryptionTypes cipher, version (v0, v1) and KDF names, nonce sizes (12 for GCM, 16 for CTR) and the deprecated layout, tag and canary. Depends on: E33.4. Done when: the ported key wiping test (E33.11) passes and derived keys equal the reference for a key corpus.

### E33.s2 · Ciphers, randomness and signatures (2027-06-11 to 2027-07-19)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E33.6 | AES-GCM adapter over the runtime and secure randomness | feature | p1 | wi_XCE3MKDQNE0R |
| E33.7 | If ask A9 is declined: AES-GCM in source/lib/crypto | feature | p3 | wi_7SJ1ZQ98MVN1 |
| E33.8 | AES-CTR for CTR-encrypted databases | feature | p1 | wi_57RAAG42E1GE |
| E33.9 | Encryption provider selection and force_mbedtls_unsafe | feature | p1 | wi_SCTQPQ0XZWWX |
| E33.10 | RSA signature verification for extension signing | feature | p3 | wi_J7SAWF3051AT |

- **E33.6** Loup: source/lib/crypto/aes_gcm.loup. AESStateMBEDTLS for GCM on loup.crypto's AES-GCM (constant-time and streaming asked of Loup as A9, accepted in E36.11, reached through E36.2; E33.7 if declined): InitializeEncryption/Decryption with nonce, key and AAD, streaming Process, Finalize writing the 16-byte tag and constant-time tag check on decryption, the reference errors for wrong keys; GenerateRandomData from the runtime CSPRNG, and the insecure RandomEngine fallback allowed only under force_mbedtls_unsafe (InternalException otherwise). Consumers: block encryption in src/storage/single_file_block_manager.cpp, the WAL (src/storage/write_ahead_log.cpp, src/storage/wal_replay.cpp), temporary files, and Parquet modular encryption (extension/parquet/parquet_crypto.cpp, nonce then ciphertext then tag). Ciphertext and tags must equal the reference byte for byte for the same key, nonce and AAD. Depends on ask A4. Depends on: E33.1, E33.5. Done when: NIST GCM vectors pass and E33.12 interchange holds for GCM.

- **E33.7** Upstream: third_party/mbedtls/library/aes.cpp, third_party/mbedtls/library/gcm.cpp, third_party/mbedtls/library/cipher.cpp, third_party/mbedtls/library/cipher_wrap.cpp, third_party/mbedtls/library/constant_time.cpp, third_party/mbedtls/library/platform_util.cpp. Loup: source/lib/crypto/aes.loup, source/lib/crypto/gcm.loup. If ask A9 is declined: AES-128/192/256 key schedules and block encryption without secret-dependent table lookups, GHASH, GCM with streaming and AAD, a CSPRNG over platform entropy (E01), behind the E33.6 interface. Depends on: E33.6. Done when: NIST GCM vectors pass and E33.12 interchange holds on this implementation.

- **E33.8** Loup: source/lib/crypto/aes_ctr.loup. ENCRYPTION_CIPHER 'CTR' (accepted by src/storage/storage_manager.cpp, handled in src/storage/wal_replay.cpp): CTR with a 16-byte IV and mbedtls's 128-bit big-endian counter increment, no tag. On loup.crypto's cipher/aesctr, streaming over bytes (ask A9), or E33.7's AES if A9 is declined; check that its counter increment equals mbedtls's. Depends on ask A4. Depends on: E33.6. Done when: NIST CTR vectors pass and E33.12 interchange holds for CTR.

- **E33.9** Loup: source/main/encryption_provider.loup. DatabaseInstance::GetEncryptionUtil and GetMbedTLSUtil (src/main/database.cpp, E24) on the E33.1 decision: without an OpenSSL-class provider a write to an encrypted database or Parquet file raises the reference InvalidConfigurationException ("DuckDB currently has a read-only crypto module loaded ...") unless READ_ONLY or SET force_mbedtls_unsafe = true; the force_mbedtls_unsafe setting (src/main/settings/custom_settings.cpp); and a documented option to register the runtime AES-GCM as the secure provider. Depends on: E33.6, E24. Tests: test/sql/attach/attach_encryption_fallback_readonly.test. Done when: the read-only, forced and secure-provider paths behave as the reference without and with httpfs respectively.

- **E33.10** Upstream: third_party/mbedtls/library/rsa.cpp, third_party/mbedtls/library/rsa_alt_helpers.cpp, third_party/mbedtls/library/bignum.cpp, third_party/mbedtls/library/bignum_core.cpp, third_party/mbedtls/library/pk.cpp, third_party/mbedtls/library/pk_wrap.cpp, third_party/mbedtls/library/pkparse.cpp, third_party/mbedtls/library/pem.cpp, third_party/mbedtls/library/asn1parse.cpp, third_party/mbedtls/library/asn1write.cpp, third_party/mbedtls/library/base64.cpp, third_party/mbedtls/library/oid.cpp, third_party/mbedtls/library/platform.cpp. Loup: source/lib/crypto/rsa_verify.loup. IsValidSha256Signature: PEM public key parsing and RSA-2048 PKCS#1 v1.5 verification of the two-level SHA-256 hash that src/main/extension/extension_load.cpp computes. Only reached when loadable extensions exist (D7); kept so allow_unsigned_extensions and signature errors behave as in the reference. Depends on: E33.4. Done when: the ported test/mbedtls/test_mbedtls.cpp (E33.11) passes.

### E33.s3 · Tests, interchange, performance and leaks (2027-07-20 to 2027-08-27)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E33.11 | tests/unit/crypto: vectors and ported C++ tests | task | p1 | wi_1SEPN32CF7EQ |
| E33.12 | Encrypted file interchange with the reference | task | p1 | wi_Q9PR3Z1YCJ1B |
| E33.13 | Digest and encryption performance and leak check | task | p2 | wi_0ZSY1SN715MK |

- **E33.11** Loup: tests/unit/crypto. NIST and RFC vectors for MD5, SHA-1, SHA-256, AES-GCM and AES-CTR; ported test/encryption/test_encryption_key_wiping.cpp (key bytes zeroed after use) and test/mbedtls/test_mbedtls.cpp (signature of test/mbedtls/dummy_file with test/mbedtls/public.pem). Depends on: E33.5, E33.10. Tests: test/encryption/test_encryption_key_wiping.cpp, test/mbedtls/test_mbedtls.cpp. Done when: all pass on the host.

- **E33.12** Loup: tests/compat/encryption. Nearly every upstream encryption test (test/sql/copy/encryption, test/sql/storage/encryption, test/sql/attach encryption files, the Parquet encryption files) starts with `require httpfs` and is skipped by an unchanged runner, and test/configs/encryption.json loads httpfs statically. So the measure is interchange with the reference build (with httpfs, or with force_mbedtls_unsafe): databases encrypted with GCM and CTR at encryption versions v0 and v1 including WAL and temporary files, and encrypted Parquet, written by each side and read by the other, and identical bytes for identical nonces. Depends on: E33.6, E33.8, E33.9, E13, E23. Tests: test/sql/copy/encryption, test/sql/storage/encryption, test/sql/copy/parquet/parquet_encryption.test. Done when: every interchange case passes, and the listed suites pass under a runner configuration that treats the Loup provider as httpfs's crypto module (recorded separately in tests/compat).

- **E33.13** Loup: tests/compat/perf, tools/leakcheck. md5/sha256 over 100M strings, and TPC-H SF1 on an encrypted database against the reference with force_mbedtls_unsafe; a leak check (E35) of 1,000 attach/detach cycles of encrypted databases that also verifies the key cache is emptied and wiped. Depends on: E33.12, E35. Tests: test/sql/copy/encryption/tpch_sf1_encrypted.test_slow. Done when: within 1.5x of the reference and zero leaked bytes.

## E34 Helios port: platform backend, CLI and the suite on Helios

2028-03-06 to 2028-11-30 · `wi_V4E540YQY8RF`

### E34.s1 · Design, build profile and Helios asks (2028-03-06 to 2028-06-03)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E34.1 | Design: mapping the platform layer onto Helios user programs | task | p1 | wi_BGR3KA3XGCXV |
| E34.2 | Thread hosts: the globals rule audit and lint | task | p1 | wi_TGT19J3Z9PDW |
| E34.3 | If the globals ask is not delivered: module state in a heap-anchored context | feature | p3 | wi_B69VRVGDHGKT |
| E34.4 | Helios build profile | task | p1 | wi_T19Y8FBGPGHT |
| E34.5 | Helios asks: file and track | task | p1 | wi_2Y0PEKA3N51Z |

- **E34.1** Loup: source/platform/helios/. A design note from helios/CLAUDE.md and helios/specs/USERSPACE.md. loup-duckdb on Helios is a host.native-class user program over the Helios platform target and the Layer-5 runtime (runtime.* over the capability syscall ABI). Map each source/platform service (E01): files through the VFS and HeliosFS reached only through namespace capabilities (no ambient paths: the database directory, temp_directory, the test tree and DATA_DIR must be granted at launch), the heap, threads, clocks, entropy, argv/env/cwd, and the structured console with its PTY adapter for the shell. List per service what exists, what is missing (asks, E34.5) and the workaround. Depends on: E01. Done when: the note is reviewed and the capability matrix of E01 has a Helios column.

- **E34.2** Loup: tools/lint/thread_globals.loup. On Helios the Loup toolchain zero-initialises every module global in the @entry prologue and a ring-3 thread starts at the process entry, so starting a TaskScheduler worker resets every module global of the process (USERSPACE.md, the globals rule for thread hosts). Inventory every module `var` in source/ (function registries, settings tables, caches, the default allocator, logging), and add a lint like Helios's check-user-tools.py T6 that fails on a new one. The Tier-2 Loup ask (an @entry attribute or image-initialised globals) is tracked with Helios. Depends on: E34.1. Done when: the inventory is complete and the lint runs in CI.

- **E34.3** Loup: source/platform/helios/process_state.loup. If the Tier-2 Loup ask is declined or late: move every module global found by E34.2 into one heap-allocated process state reached through a word the runtime keeps per process (the pattern Helios's hsh uses), or into caches whose zero means "recompute"; the host build keeps plain globals behind the same accessor. Depends on: E34.2. Done when: a 16-thread TPC-H Q1 run on Helios gives the host answer.

- **E34.4** Loup: build/helios. Build profile for the engine, the shell and the sqllogictest runner on the Helios platform target with the llbe toolchain (Helios ships no clang or C compiler): no libc, no C imports, statically linked extensions (D7); package layout under /pkg with a manifest that requests the capabilities of E34.1. Depends on: E34.1. Done when: the build links and a test entry point boots under QEMU.

- **E34.5** Loup: docs/helios-asks.md. File what the platform layer needs and Helios lacks as GitHub issues in the helios repository labelled `Loup Ask` (not through Link-AI), and track them with its asks report: byte-range or whole-file advisory locks (DuckDB takes F_SETLK read/write locks on database files), durable sync of file data and of directory entries after rename, positional reads and writes on files over 4 GiB, truncate, physical memory and CPU count queries, a monotonic clock with microsecond resolution, an entropy source, a configured time zone, and console interrupt delivery. Depends on: E34.1. Done when: every ask is answered or has a p3 workaround item here.

### E34.s2 · Helios platform backend (2028-06-04 to 2028-09-01)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E34.6 | Helios backend: files and directories | feature | p1 | wi_MJX5CK834ZDK |
| E34.7 | Helios backend: file locking | feature | p1 | wi_XEMB8CX3HTC4 |
| E34.8 | If the Helios ask for file locks is declined: lock files | feature | p3 | wi_KVRVZY2Q8FKN |
| E34.9 | Helios backend: memory | feature | p1 | wi_CC1R9JZ6VN31 |
| E34.10 | Helios backend: threads and synchronization | feature | p1 | wi_GC050QV62Q8P |
| E34.11 | Helios backend: clocks, time zone, entropy and environment | feature | p1 | wi_HFAR5TJH65Z5 |

- **E34.6** Loup: source/platform/helios/file_system.loup. The E01 FileSystem on Helios: open with create/truncate/append flags, pread and pwrite, file size and modification time, truncate, sync, remove, rename, mkdir and directory listing for glob, paths resolved inside the granted namespace capabilities, home directory for ~/.duckdbrc and the default temp_directory (<db>.tmp) inside the granted directory, and the reference error messages for missing files and permission failures. Depends on: E34.4, E01. Done when: the platform unit tests (E01) pass on Helios.

- **E34.7** Loup: source/platform/helios/file_lock.loup. The read and write locks DuckDB takes on database files (shared for READ_ONLY attach, exclusive otherwise) with the reference "Could not set lock on file" error naming the conflicting holder, on the Helios lock primitive from E34.5. Depends on: E34.6. Done when: two processes attaching one database on Helios behave as on the host.

- **E34.8** Loup: source/platform/helios/file_lock.loup. If the Helios ask for file locks is declined: an exclusive-create lock file next to the database holding the owner's process id, with stale-lock recovery when that process no longer exists; shared readers documented as unsupported on Helios. Depends on: E34.7. Done when: the two-process test of E34.7 gives the reference result for writers.

- **E34.9** Loup: source/platform/helios/memory.loup. The E01 allocator on the Helios heap: large aligned block allocations for the buffer manager (block size 256 KiB by default), release of freed memory to the kernel (the reference trims through its allocator), the physical memory query behind the default memory_limit (80 percent of RAM) and the out-of-memory error path. Depends on: E34.4, E01. Done when: a query that spills under memory_limit='100MB' runs on Helios and memory returns to the baseline after it.

- **E34.10** Loup: source/platform/helios/threads.loup. Worker threads for the TaskScheduler on the Helios scheduler, mutexes, condition variables, the lightweight semaphore, sleep and yield, thread ids, and the CPU count behind the default threads setting; respecting E34.2 or E34.3 for every thread start. Depends on: E34.2, E01. Done when: the parallel tests of tests/unit/platform pass on Helios with 1, 4 and 16 threads.

- **E34.11** Loup: source/platform/helios/system.loup. Wall clock for current_timestamp and file times, a monotonic clock for the profiler and progress bar, the default TimeZone (Helios has no /etc/localtime: a configured zone or UTC, used by E31), entropy for random(), uuid() and crypto (E33), argv, environment variables (HOME, TZ, DuckDB variables), exit codes and interrupt delivery to the running query. Depends on: E34.4, E01. Done when: the clock and entropy unit tests pass on Helios and SET TimeZone works without a host zone.

### E34.s3 · The product on Helios (2028-09-02 to 2028-11-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E34.12 | duckdb CLI on the Helios console | feature | p1 | wi_MJCBVH72WPZV |
| E34.13 | Test tree and data on a HeliosFS image; runner on Helios | task | p1 | wi_YDK2E30MMYP7 |
| E34.14 | sqllogictest suite on Helios | task | p1 | wi_RJKNKJ0RSMMY |
| E34.15 | Shell tests against the Helios shell | task | p2 | wi_J0Q9EK7MTHGY |
| E34.16 | Durability and file interchange between Helios and the host | task | p1 | wi_9YVE204QWKK7 |
| E34.17 | Performance and leak check on Helios | task | p3 | wi_0R2GZB4QP0FP |

- **E34.12** Loup: source/tools/shell/platform_helios.loup. The E25 shell on the structured console through its PTY adapter: raw mode for the line editor, window size for the renderers, colour support, Ctrl-C interrupting the query, no pager and no .shell/.system (the reference errors when unavailable), ~/.duckdb_history in the granted home. Depends on: E25, E34.s2. Done when: an interactive session on Helios creates a database, runs TPC-H Q1 and recalls it from history.

- **E34.13** Loup: tools/helios/mkimage.loup. A Loup program (D12) that builds a HeliosFS image holding third_party/duckdb-1.5.6/test, data/ and the runner, and a launch manifest granting the test tree read-only, DATA_DIR, and a writable __TEST_DIR__; results are copied back to the host scoreboard (E00). Depends on: E34.4, E34.6. Done when: a single test file runs on Helios under QEMU and reports to the scoreboard.

- **E34.14** Loup: tests/harness. The full test/sql suite and the other corpora in the default configuration on Helios. Depends on: E34.13, E35. Tests: test/sql/. Done when: the pass list on Helios equals the host's (scoreboard Helios column) apart from tests needing capabilities Helios lacks, each listed with its ask.

- **E34.15** Loup: tests/shell/. Run the Loup port of the shell tests (E25.22) on Helios itself, where there is no Python. The upstream pytest files keep running unchanged on the host only (E25.19). Depends on: E34.12, E34.13, E25.22. Tests: tools/shell/tests/. Done when: the host pass list of tools/shell/tests is reached on Helios.

- **E34.16** Loup: tests/compat/helios. Database, WAL, CSV, JSON and Parquet files written on Helios open in the host reference build and the reverse; QEMU is killed during checkpoints and commits and the database must reopen with every committed transaction (checks sync semantics on HeliosFS). Depends on: E34.14. Tests: test/sql/storage/wal/. Done when: the E13 compatibility corpus round-trips and 100 kill-restart cycles lose no committed data.

- **E34.17** Loup: tests/compat/perf, tools/leakcheck. TPC-H SF1 on Helios against loup-duckdb on the host on the same hardware, and the E35 native leak check run inside a Helios session. Depends on: E34.14, E35. Tests: benchmark/tpch/sf1/. Done when: recorded in tests/compat/perf with a written analysis of gaps over 1.5x, and zero leaked bytes.

## E35 Conformance and performance

2027-01-04 to 2028-12-31 · `wi_WVFA8MPHA5K2`

### E35.s1 · Statement verification (2027-01-04 to 2027-05-04)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.1 | Statement verifier framework and the plan-level verifiers | feature | p1 | wi_0ETTC2Z425YZ |
| E35.2 | Prepared, caching, fetch-row, explain and external verifiers | feature | p1 | wi_8SDRDW5NW9MT |

- **E35.1** Upstream: src/verification/statement_verifier.cpp, src/include/duckdb/verification/statement_verifier.hpp, src/verification/copied_statement_verifier.cpp, src/verification/deserialized_statement_verifier.cpp, src/verification/parsed_statement_verifier.cpp, src/verification/unoptimized_statement_verifier.cpp, src/include/duckdb/verification/copied_statement_verifier.hpp, src/include/duckdb/verification/deserialized_statement_verifier.hpp, src/include/duckdb/verification/parsed_statement_verifier.hpp, src/include/duckdb/verification/unoptimized_statement_verifier.hpp. Loup: source/verification/. StatementVerifier: the verification types, Run with result materialisation, Compare with the reference error texts ("Query results do not match", "Query failed but original statement succeeded"), and the checks: Copy() equality of statements, ToString re-parse (parsed), binary serialize/deserialize round trip (deserialized, through E06 and E04 serializers), and the plan without optimizers (unoptimized). Called from ClientContext::VerifyQuery (E24) when PRAGMA enable_verification is on. Depends on: E24, E06. Done when: enabling verification on the E00 smoke set gives no false mismatches.

- **E35.2** Upstream: src/verification/prepared_statement_verifier.cpp, src/verification/no_operator_caching_verifier.cpp, src/verification/fetch_row_verifier.cpp, src/verification/explain_statement_verifier.cpp, src/verification/external_statement_verifier.cpp, src/include/duckdb/verification/prepared_statement_verifier.hpp, src/include/duckdb/verification/no_operator_caching_verifier.hpp, src/include/duckdb/verification/fetch_row_verifier.hpp, src/include/duckdb/verification/explain_statement_verifier.hpp, src/include/duckdb/verification/external_statement_verifier.hpp. Loup: source/verification/. Prepared re-execution with constants extracted as parameters (PREPARE/EXECUTE/DEALLOCATE), running without operator caching, fetch-row scans (verify_fetch_row), EXPLAIN of the statement, and external execution (verify_external), with their settings and the skip rules for statements that cannot be verified. Depends on: E35.1. Done when: each verifier runs on the E00 smoke set without false mismatches.

### E35.s2 · Test configurations (2027-05-05 to 2027-09-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.3 | enable_verification configuration passes as the reference does | task | p1 | wi_YH8KKZ0ZNJE2 |
| E35.4 | Storage configurations pass as the reference does | task | p1 | wi_54Q3KFKJY3Y3 |
| E35.5 | Execution and parser configurations pass as the reference does | task | p2 | wi_JECM70Q2BKKB |
| E35.6 | Serialization backward compatibility with DuckDB v1.1.0 to v1.4.4 | task | p2 | wi_3D18DYYB33VK |

- **E35.3** Loup: tests/harness/configs. The whole test/sql tree and the corpora under enable_verification and enable_verification_for_debug (the runner's config support is E00). Depends on: E35.s1, E00. Tests: test/configs/enable_verification.json, test/configs/enable_verification_for_debug.json. Done when: the pass list equals the reference baseline (E00) for both configurations.

- **E35.4** Loup: tests/harness/configs. Every test run against an on-disk database, restarted, with 16 kB blocks, at the latest storage version, with block checksums verified, with storage compatibility options, compressed in-memory tables, prefetching, forced index rebuild on vacuum, WAL verification and a 100 MiB block allocator. Depends on: E13, E14, E35.3. Tests: test/configs/force_storage.json, test/configs/force_storage_restart.json, test/configs/block_size_16kB.json, test/configs/latest_storage.json, test/configs/latest_storage_block_size_16kB.json, test/configs/block_verification.json, test/configs/block_verification_latest.json, test/configs/storage_compatibility.json, test/configs/compressed_in_memory.json, test/configs/prefetch_all_storage.json, test/configs/vacuum_rebuild_indexes_force_storage.json, test/configs/wal_verification.json, test/configs/verify_fetch_row.json, test/configs/block_allocator_100mib.json. Done when: each of the 14 configurations matches the reference baseline.

- **E35.5** Loup: tests/harness/configs, build/vector_size_512. hash_zero (all hashes 0), vector_size_512 (a compile-time vector size: a separate build profile with STANDARD_VECTOR_SIZE 512, skip_compiled), peg_parser and peg_parser_strict (E05), no_local_filesystem, one_schema_per_test, prefetch_all_parquet_files, variant_vector and release_assertions. encryption.json loads httpfs and is measured by E33 instead. Depends on: E35.3. Tests: test/configs/hash_zero.json, test/configs/vector_size_512.json, test/configs/peg_parser.json, test/configs/peg_parser_strict.json, test/configs/no_local_filesystem.json, test/configs/one_schema_per_test.json, test/configs/prefetch_all_parquet_files.json, test/configs/variant_vector.json, test/configs/release_assertions.json. Done when: each of the 9 configurations matches the reference baseline.

- **E35.6** Loup: tests/compat/bwc. Port the nightly BWC flow (test/bwc/runner.py): released DuckDB binaries v1.1.0-v1.4.4 serialize the plans of the test queries, and loup-duckdb deserializes and runs them (serialization versions 1-7, E06); the per-version skip lists are the configurations. Depends on: E06, E35.3. Tests: test/configs/serialization_bwc_base.json, test/configs/serialization_bwc_v1.1.0.json, test/configs/serialization_bwc_v1.4.4.json. Done when: for each of the 15 versions the pass list equals the reference's.

### E35.s3 · Suites, corpora and C++ test ports (2027-09-03 to 2028-01-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.7 | The whole test/sql tree passes unchanged | task | p1 | wi_3X19AHRN68XE |
| E35.8 | Fuzzer corpus passes unchanged | task | p1 | wi_QQV39P20QCQZ |
| E35.9 | Issue corpus passes unchanged | task | p1 | wi_8J72EVR8SE7K |
| E35.10 | Remaining corpora outside test/sql pass unchanged | task | p2 | wi_FZPCSEF6H9BK |
| E35.11 | Port the test/common C++ tests | task | p2 | wi_YD5RHS7YW197 |
| E35.12 | Port the C++ tests under test/sql | task | p2 | wi_WS24RKEXXH0G |
| E35.13 | Port the remaining C++ tests: catalog, serialization, extensions, helpers | task | p3 | wi_VHWFXWJWQPP5 |
| E35.14 | Differential random testing against the reference | task | p2 | wi_DDD7SZ9EH8DC |
| E35.15 | Parser and file-format fuzzing | task | p3 | wi_93NB44167G1M |

- **E35.7** Loup: tests/harness. All 4,120 files (707 of them .test_slow) in the default configuration; the per-directory sweeps belong to the epics that own them, this item closes the gaps between them and tracks the remainder on the scoreboard. Depends on: E00, E35.3. Tests: test/sql/. Done when: the pass list equals the reference baseline.

- **E35.8** Loup: tests/harness. Regression files from AFL, duckfuzz, sqlsmith, pedro and the public fuzzers: mostly crash and internal-error cases, so the measure includes the exact error class. Depends on: E35.7. Tests: test/fuzzer/. Done when: all 282 files pass unchanged.

- **E35.9** Loup: tests/harness. GitHub, internal, MonetDB-derived, fuzz and rigger (SQLancer) issue regressions. Depends on: E35.7. Tests: test/issues/. Done when: all 221 files pass unchanged.

- **E35.10** Loup: tests/harness. test/optimizer (143 files; subsets are also in E07 and E08), test/sqlserver (2), test/db-benchmark (2), test/ldbc (1), test/sakila (1) and test/planner (1). Depends on: E35.7. Tests: test/optimizer/, test/sqlserver/, test/db-benchmark/, test/ldbc/, test/sakila/, test/planner/. Done when: all listed files pass unchanged.

- **E35.11** Loup: tests/unit/common. The C++ unit tests not owned by another epic, as Loup tests with the same assertions: casts and numeric casts, string utilities, strftime, UTF-8, expression and logical type parsing, Value::ToSQLString, the LRU cache, checksums, the file system, and allocator debug info. Depends on: E02, E03, E04. Tests: test/common/test_cast.cpp, test/common/test_numeric_cast.cpp, test/common/test_string_util.cpp, test/common/test_strftime.cpp, test/common/test_utf.cpp, test/common/test_parse_expression.cpp, test/common/test_parse_logical_type.cpp, test/common/test_value_to_sql_string.cpp, test/common/test_lru_cache.cpp, test/common/test_checksum.cpp, test/common/test_file_system.cpp, test/common/test_allocator_debug_info.cpp. Done when: the 12 ported files pass on the host.

- **E35.12** Loup: tests/unit/sql. Storage (test_storage, database size, WAL checkpoint markers, torn WAL writes, persistent sequences), table functions with bind_replace, in-out and partition info, the filter cache, concurrent attach/detach and prepared statements, multi-statement PIVOT parsing and aggregate UDFs. Depends on: E13, E24. Tests: test/sql/storage/test_storage.cpp, test/sql/storage/test_database_size.cpp, test/sql/storage/wal_checkpoint_marker.cpp, test/sql/storage/wal_torn_write.cpp, test/sql/storage/catalog/test_storage_sequences.cpp, test/sql/function/table/table_bind_replace.cpp, test/sql/function/table/table_in_out.cpp, test/sql/function/table/table_partition_info.cpp, test/sql/filter/filter_cache.cpp, test/sql/parallelism/interquery/concurrent_attach_detach.cpp, test/sql/parallelism/interquery/test_concurrent_prepared.cpp, test/sql/pivot/multi_statement_parsing.cpp, test/sql/udf_function/test_aggregate_udf.cpp. Done when: the 13 ported files pass on the host.

- **E35.13** Loup: tests/unit/main. Catalog version counters, plan serialization round trips over the test queries, the extension demos (ported as the reference extension, E24.40), the C API tester helper used by E27 ports, and the unittest main and pid helper replaced by the Loup test runner. Depends on: E06, E24. Tests: test/catalog/test_catalog_version.cpp, test/serialize/serialization_test.cpp, test/extension/loadable_extension_demo.cpp, test/extension/loadable_extension_optimizer_demo.cpp, test/extension/test_remote_optimizer.cpp, test/helpers/capi_tester.cpp, test/helpers/pid.cpp, test/unittest.cpp. Done when: each file is ported or recorded as not applicable with the reason.

- **E35.14** Loup: tools/difftest. A sqlsmith-style generator (after test/fuzzer/sqlsmith and duckfuzz) runs random queries over the TPC-H and all-types schemas on the reference and on loup-duckdb through the E00 oracle, comparing results, error classes and error texts; findings become test files in tests/regress. Depends on: E35.7. Done when: a week-long run finds no new difference.

- **E35.15** Loup: tools/fuzz. Port the OSS-Fuzz targets (SQL parsing, and the cases corpus) and add mutational fuzzing of CSV, JSON, Parquet and database files; any crash or hang is a bug. Depends on: E35.14. Tests: test/ossfuzz/parse_fuzz_test.cpp, test/ossfuzz/test_ossfuzz.cpp, test/ossfuzz/cases/. Done when: 48 hours per target find no crash.

### E35.s4 · Benchmarks and performance (2028-01-03 to 2028-05-02)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.16 | Benchmark runner for the upstream .benchmark files | feature | p1 | wi_HFMJ4XM0RBR6 |
| E35.17 | IMDB/JOB data loader | feature | p2 | wi_SE2T0JRSTRR2 |
| E35.18 | Performance harness and regression gate | task | p1 | wi_75F4G75QEK2B |
| E35.19 | Performance target: TPC-H and TPC-DS | task | p1 | wi_26AWFV117WY9 |
| E35.20 | Workload suites: micro, h2oai, ClickBench, CSV, Parquet, ingestion and others | task | p2 | wi_0Q4G70YVSEBM |
| E35.21 | Large-scale runs: SF100 | task | p3 | wi_2114JXW3EPDZ |

- **E35.16** Upstream: benchmark/benchmark_runner.cpp, benchmark/interpreted_benchmark.cpp, benchmark/include/. Loup: tools/benchmark/. The interpreted benchmark format (load, run, result, cleanup, require, template parameters and includes, cache files), timing with warm-up and repetitions, per-run timeouts and result checks, run unchanged against loup-duckdb, with the reference build run by the same runner for the comparison. Depends on: E24, E00. Done when: benchmark/micro and benchmark/tpch/sf1 run unchanged on both builds.

- **E35.17** Upstream: third_party/imdb/. Loup: source/third_party/imdb.loup. The IMDB schema and query constants (imdb_constants.hpp) and the loader used by benchmark/imdb and test_imdb.test (E21); the data itself is downloaded, not ported. Depends on: E35.16. Tests: benchmark/imdb/. Done when: benchmark/imdb loads and runs.

- **E35.18** Loup: tests/compat/perf. Same machine, same threads and memory_limit for both builds; median of five runs; results stored per commit; a regression of 10 percent on a tracked benchmark fails CI. Per-epic performance items report through it. Depends on: E35.16. Done when: the nightly run publishes a table per benchmark group.

- **E35.19** Loup: tests/compat/perf. Proposed target 2x: total TPC-H SF10 and TPC-DS SF1 query time against the reference on the same host and threads, plus a 1.5x target per query group with a written analysis for each outlier. Depends on: E35.18. Tests: benchmark/tpch/, benchmark/tpcds/. Done when: met and recorded.

- **E35.20** Loup: tests/compat/perf. Track the remaining suites against the reference and assign regressions to epics. Depends on: E35.18. Tests: benchmark/micro/, benchmark/h2oai/, benchmark/clickbench/, benchmark/csv/, benchmark/parquet/, benchmark/ingestion/, benchmark/realnest/, benchmark/taxi/, benchmark/ldbc/, benchmark/types/, benchmark/cast/, benchmark/pivot/, benchmark/appian_benchmarks/, benchmark/trainbenchmark/. Done when: every suite runs, and each benchmark over 2x of the reference has an owner.

- **E35.21** Loup: tests/compat/perf. TPC-H and TPC-DS at SF100 with a memory_limit below the data size (out-of-core joins and aggregates, temporary files). Depends on: E35.19. Tests: benchmark/large/. Done when: all queries complete with correct results and times are recorded.

### E35.s5 · Memory and leak checks (2028-05-03 to 2028-08-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.22 | tools/leakcheck: native leak harness for loup-duckdb | task | p1 | wi_38CPD2N229HA |
| E35.23 | Ported memory leak tests | task | p2 | wi_99V1CE2WZXQX |
| E35.24 | Whole-suite leak run, memory_limit and temporary file cleanup | task | p2 | wi_YQT03Z193EKC |

- **E35.22** Loup: tools/leakcheck/. Rewrite in Loup (D12) what the loup-postgresql harness does in shell and Python (tools/leakcheck.sh and tools/leakcheck/: wrap.py turning a native check into a looped program printing RSS per pass, session.py measuring growth per statement in a long session, census.patch for live-object counts in probe builds, dupfuncs.py for Loup 1.36's same-name function leak, uw_scan.py for the raise-edge use-after-free shape, queries.py for statement corpora). Subsystems for loup-duckdb: parser, binder/planner, execution per operator family, storage checkpoint, CSV/Parquet/JSON readers, and the shell. Every epic's leak item runs through it. Depends on: E00. Done when: the harness runs per subsystem with a pass/fail threshold (RSS growth from pass 2 to the last below 64 KB by default) and documents the known Loup native pitfalls.

- **E35.23** Loup: tests/leak. The upstream memory leak tests (repeated appender use, temporary tables created and dropped, issue #5501) as long runs under tools/leakcheck. Depends on: E35.22, E24. Tests: test/memoryleak/test_appender.cpp, test/memoryleak/test_temporary_tables.cpp, test/memoryleak/test_memory_leaks.py. Done when: both tests show no RSS growth over 10,000 iterations.

- **E35.24** Loup: tests/leak. test/sql in one long-lived process per directory under the session mode, checking RSS returns to the baseline after each file, that memory_limit holds (peak RSS) on the out-of-core tests, and that temporary directories are empty after each file. Depends on: E35.22, E35.7. Tests: test/sql/outofcore/. Done when: no directory leaks, memory_limit holds within 10 percent, and no temporary files remain.

### E35.s6 · Tracking and release (2028-09-01 to 2028-12-31)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E35.25 | Nightly scoreboard and per-epic tracking | task | p1 | wi_8QZ1CJSPM59D |
| E35.26 | Release sign-off against the goal | task | p1 | wi_DGT2KDV7JZWE |

- **E35.25** Loup: tools/scoreboard. The E00 scoreboard runs nightly over every configuration and corpus above, maps failures to epics by test path, and records the performance table and leak results. Depends on: E00. Done when: the trend is published and each regression opens a bug with an owner epic.

- **E35.26** Loup: docs/release. Final sweep of every goal criterion on the host and on Helios (E34): suites and configurations, file compatibility, performance targets, leak checks. Depends on: E35.s2, E35.s3, E35.s4, E35.s5, E34. Done when: each criterion has a recorded, reproducible result.

## E36 Loup runtime packages: asks A5-A11, spec reviews, test data and acceptance

2026-12-21 to 2028-01-14 · `wi_V5M8JXVB8WEX`

### E36.s1 · Asks, spec reviews and packages before a release (2026-12-21 to 2027-01-29)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.1 | Track asks A5-A11 and adapt the plan to Loup's answers | task | p1 | wi_53H9CXPCY62A |
| E36.2 | Use merged packages before they ship in Loup Lite (ask A10) | task | p1 | wi_1060DS19X901 |
| E36.39 | Native processes: io.proc on the libOS and on Helios (ask A11) | task | p1 |  |
| E36.3 | Review the shared table package spec (ask A6) with loup-sqlite and loup-postgresql | task | p1 | wi_YES9JZ2C6419 |

- **E36.1** Loup: status/loup-asks/FILED.md, specs/loup-runtime.md. Follow A5 libm (ak_3FT9NFEWQJTR), A6 tables (ak_0VWM8SNRVYKJ), A7 JSON document API (ak_C3FSHTN1TS4C), A8 codecs (ak_W6AV2BKYAAJR), A9 loup#3479 and ciphers in Lite (ak_MTBRD33RQND5) and A10 packages before a release (ak_2SFVGVS5C03W), and A11 native io.proc and processes on Helios (to file) through Link-AI as the liaison of loup. Record each answer and its version, move the consuming epics' dates, and when an ask is declined promote its fallback items (p3 to p1 or p2). loup-duckdb does not contribute code to loup (D11). Depends on: E00.1. Done when: every ask is decided and the roadmap reflects it.

- **E36.2** Loup: tools/env.sh, the package manifest. Follow Loup's answer to A10: a prerelease channel or point release to pin, or packages from a pinned loup commit on LOUPPATH after source/. Pin, check the pin in tools/env.sh, refresh deliberately; the same for Helios builds (E34). Depends on: E36.1. Done when: a unit test imports a merged package (loup.crypto.aead first) from the pinned source, interpreted and native.

- **E36.39** Loup: status/loup-asks/A11-native-processes.md, tests/harness/run.loup. In a script io.proc works on 1.36.1 (cwd, env, timeoutMs, memoryLimit, start, kill); a native libOS program can only exec(argv) (loup#2443), and main's L7.1a defines the primitives on Linux. Follow A11; when a Lite release carries it, run the A11 probe natively, move the native children of E00.27 from exec plus a watchdog to io.proc, and drop the watchdog. For Helios, take Loup's answer into E34.13. Depends on: E36.1. Done when: the probe prints the same natively on Linux as under loup run, and E34 has Loup's Helios answer.

- **E36.3** Loup: specs/loup-runtime.md (A1, A6). When Loup writes the spec, review it against DuckDB's needs: the Arrow layouts of A6 (view types, list views, Decimal128, MonthDayNano, Dictionary and Run-End), raw-buffer access, and a written mapping of every DuckDB type (UHUGEINT, BIT, BIGNUM, TIME_TZ, ENUM, UUID, VARIANT, GEOMETRY), coordinated with loup-sqlite:lead and loup-postgres:lead so one spec serves all three engines. Depends on: E36.1, E03.1. Done when: our review is posted in the A6 thread and the spec Loup merges covers E03's needs, or the gaps are listed as follow-up asks.

### E36.s2 · Shared table package (A6): test data and acceptance (2027-02-01 to 2027-04-16)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.4 | Table test data: DuckDB vectors as Arrow arrays from the reference build | task | p1 | wi_37SMMR76QB5K |
| E36.5 | Prerelease testing: the E03 adapter over the table package | task | p1 | wi_GY01HRTNJ50S |
| E36.9 | Accept the table package | task | p1 | wi_KY19HHAK38BW |

- **E36.4** Loup: tests/compat/arrow-corpus/. With the reference build's Arrow export, record every DuckDB type and vector kind (flat, constant, dictionary, nested, NULL patterns, views of long strings) as Arrow IPC files with their expected buffers, and offer the corpus to Loup for the A6 package tests. Depends on: E00.6, E36.3. Done when: the corpus is published and Loup has it.

- **E36.5** Loup: source/lib/columnar/ (E03 adapter). Run E03's vector and chunk tests and the E36.4 corpus on each prerelease of the table package reached through E36.2, and report what fails in the A6 thread with a minimal repro. Depends on: E36.2, E36.4, E03.4. Done when: E03's tests pass on a prerelease, interpreted and native.

- **E36.9** Loup: tests/compat/. Layout conformance against the E36.4 corpus, zero-copy round trips, no leaks on native builds, and scan and build throughput against DuckDB's own vectors on the reference build. Record the accepted version in specs/loup-runtime.md, then E03.4 switches over. If A6 is declined, E03.5, E04.29 and E27.5 apply instead. Depends on: E36.5. Done when: accepted or declined, and recorded.

### E36.s3 · libm (A5) and crypto (A9): test data and acceptance (2027-04-19 to 2027-05-28)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.10 | libm differential corpus and acceptance (ask A5) | task | p1 | wi_RAR0G6EXWKRK |
| E36.11 | Crypto vectors and acceptance of loup.crypto (ask A9) | task | p1 | wi_2T9G7SJVFPQP |

- **E36.10** Loup: tests/compat/libm-corpus/. For every function of A5, 10^6 seeded arguments in 8 classes plus specials, with glibc's results recorded on the reference machine, offered to Loup. Run Loup's libm through the E18.24 adapter on it, interpreted and native, and report differences in the A5 thread. If A5 is declined, E18.65 applies. Depends on: E36.1, E00.48. Done when: Loup's libm matches the corpus (with the documented exceptions), or A5 is declined.

- **E36.11** Loup: tests/compat/crypto-corpus/. NIST AES, GCM and CTR vectors plus ciphertexts and tags recorded from the reference build (mbedtls) for block, WAL and Parquet-page shapes, streamed in 1-byte updates, offered to Loup. Check the constant-time AES and streaming AEAD of loup#3479 on them through the E33.6 adapter, and that Lite ships aead/, cipher/ and random/. If A9 is declined, E33.7, E13.47 and E23.49 apply. Depends on: E36.1, E36.2. Done when: loup.crypto passes the corpus in a Lite release, or A9 is declined.

### E36.s4 · system.json document API (A7): review, corpora and acceptance (2027-06-01 to 2027-07-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.13 | Review the system.json document API spec (ask A7) | task | p1 | wi_4R79X02N02C3 |
| E36.14 | JSON corpora from the reference build (ask A7) | task | p1 | wi_G882E2617PCY |
| E36.15 | Prerelease testing and acceptance of the document API | task | p1 | wi_4R5E83CNBG4Q |

- **E36.13** Loup: specs/loup-runtime.md (A2, A7). Review Loup's spec against the yyjson call inventory of E22.1 and the core uses (profiler, JSON renderer, VARIANT casts, GEOMETRY CRS, Arrow extension types, StringUtil): reader flags, exact numbers, writer options, streaming and JSON Pointer, reachable from engine code on every lane. Depends on: E36.1. Done when: our review is posted in the A7 thread.

- **E36.14** Loup: tests/compat/json-corpus/. Reader cases with the flags DuckDB sets and their expected trees and errors; writer output recorded from yyjson through the reference build (to_json, json_serialize_sql, EXPLAIN (FORMAT JSON), the profiler); NDJSON and split-array streams. Offered to Loup. Depends on: E00.6, E36.13. Done when: the corpus is published and Loup has it.

- **E36.15** Loup: source/lib/yyjson/ (E22.2 adapter). Run the E36.14 corpus and E22's adapter tests on each prerelease reached through E36.2; report failures in the A7 thread; accept a version when writer output is byte-identical to yyjson's. If A7 is declined, E22.23-E22.25, E18.17 and E23.48 apply. Depends on: E36.2, E36.14. Done when: accepted or declined, and recorded.

### E36.s5 · Codec package (A8) stage 1: review, corpus and acceptance (2027-08-02 to 2027-09-30)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.17 | Review the codec package spec (ask A8) | task | p1 | wi_46PQGJXBQMEQ |
| E36.18 | Byte-identical codec corpus from the C libraries (ask A8) | task | p1 | wi_NE2JXMB97VD6 |
| E36.19 | Acceptance of stage 1: DEFLATE, XXH64 and zstd decoding | task | p1 | wi_2BERASDY3048 |

- **E36.17** Loup: specs/loup-runtime.md (A3, A8). Review Loup's spec against E29.1's call inventory and the byte-identical list: miniz 10.0.3 deflate, zstd 1.5.6 at every level DuckDB uses, the LZ4 block format, Snappy raw, Brotli at quality 11, XXH64 and CRC-32. Depends on: E36.1, E29.1. Done when: our review is posted in the A8 thread.

- **E36.18** Loup: tests/compat/codec-corpus/. For each codec and each setting DuckDB uses, inputs (DuckDB storage segments, CSV, Parquet pages, text, binary, incompressible, empty, over 4 GiB in streaming form) with the C library's output recorded on the reference build, offered to Loup. Shared with E29.3. Depends on: E00.6, E36.17. Done when: the corpus is published and Loup has it.

- **E36.19** Loup: source/lib/codec/ (E29.1 adapter). Run the E36.18 corpus and E29.3 on each prerelease reached through E36.2; report failures in the A8 thread; accept a version. If A8 is declined, E29.11, E29.12, E02.30 and E14.17 apply. Depends on: E36.2, E36.18. Done when: accepted or declined, and recorded.

### E36.s6 · Codec package (A8) stage 2: zstd compression acceptance (2027-10-01 to 2027-11-26)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.24 | Acceptance of stage 2: zstd compression byte-identical to libzstd 1.5.6 | task | p1 | wi_Q7JYVE396X1S |

- **E36.24** Loup: source/lib/codec/. zstd frames equal to libzstd's on the E36.18 corpus at level 3 streaming (storage segments), -5 to 5 one-shot (temporary files) and every level the compression settings allow, then the storage byte-compatibility sweep (E14.30) on it. If A8 is declined, E29.13 applies. Depends on: E36.19. Done when: accepted or declined, and recorded.

### E36.s7 · Codec package (A8) stage 3: LZ4, Snappy and Brotli acceptance (2027-11-29 to 2028-01-14)

| Key | Item | Tag | Priority | Board id |
| --- | --- | --- | --- | --- |
| E36.31 | Acceptance of stage 3: LZ4, Snappy and Brotli | task | p1 | wi_94P9JQP565AN |

- **E36.31** Loup: source/lib/codec/. LZ4 block, Snappy raw and Brotli at quality 11 equal to the C libraries on the E36.18 corpus, then Parquet page round trips with the reference (E29.7). If A8 is declined, E29.14, E29.15 and E23.47 apply. Depends on: E36.24. Done when: accepted or declined, and recorded; E29.16 then switches loup-duckdb over.

## Retired items

Taken off the roadmap after they were on the board; their keys stay used.

| Key | Board id | Why |
| --- | --- | --- |
| E36.6 | wi_Z6FCGM6VNSTP | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; nested columns are part of ask A6 (accepted in E36.9; fallback E03.5). |
| E36.7 | wi_G7SNNYDHQDWK | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; dictionary, run-end, decimal and temporal columns are part of ask A6 (E36.9; fallback E03.5). |
| E36.8 | wi_VKY7TZDME2C8 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; tables, schemas and builders are part of ask A6 (E36.9; fallback E03.5, E27.5). |
| E36.12 | wi_BBWMD3ZW9TTF | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; streaming AEAD is part of ask A9 (accepted in E36.11; fallback E33.7). |
| E36.16 | wi_JX8P814EKTJB | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; streaming and JSON Pointer are part of ask A7 (E36.15; fallback E22.25). |
| E36.20 | wi_3FCXV3ZVN8HK | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; XXH64 is part of ask A8 (E36.19; fallback E29.2). |
| E36.21 | wi_12ZPKW1NREYD | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd frame decoding is part of ask A8 (E36.19; fallback E29.12). |
| E36.22 | wi_YJMZQEE01BZT | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd block decoding is part of ask A8 (E36.19; fallback E29.12). |
| E36.23 | wi_PP8JMCKBFGY2 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd Huffman decoding is part of ask A8 (E36.19; fallback E29.12). |
| E36.25 | wi_PXN40JWH99MD | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd block compression is part of ask A8 (E36.24; fallback E29.13). |
| E36.26 | wi_PGCAMF02ZQYD | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd Huffman compression is part of ask A8 (E36.24; fallback E29.13). |
| E36.27 | wi_4VV5AJJPY3ZS | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd FSE and sequence coding is part of ask A8 (E36.24; fallback E29.13). |
| E36.28 | wi_55BYZ3R6C1G9 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd fast and double-fast are part of ask A8 (E36.24; fallback E29.13). |
| E36.29 | wi_5KMVBGC0QJ96 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd lazy strategies are part of ask A8 (E36.24; fallback E29.13). |
| E36.30 | wi_MCB7YXP768NA | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; zstd optimal parsing is part of ask A8 (E36.24; fallback E29.13). |
| E36.32 | wi_2T37QBSDNPRS | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; Snappy is part of ask A8 (E36.31; fallback E29.14). |
| E36.33 | wi_EETWDGW8MR36 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; Brotli's data tables are part of ask A8 (E36.31; fallback E29.15). |
| E36.34 | wi_XW20P5DR2SAH | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; the Brotli decoder is part of ask A8 (E36.31; fallback E29.15). |
| E36.35 | wi_YASGRW2972GR | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; the Brotli encoder is part of ask A8 (E36.31; fallback E29.15). |
| E36.36 | wi_5SQRT3W4MDM1 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; the Brotli encoder is part of ask A8 (E36.31; fallback E29.15). |
| E36.37 | wi_QX084PFXT1M8 | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; the Brotli encoder is part of ask A8 (E36.31; fallback E29.15). |
| E36.38 | wi_NN8TD5X9D0BR | Reworked 2026-12-20: loup-duckdb asks Loup to build this instead of contributing it (D11). E36 now tracks the ask, supplies test data and accepts the result; codec conformance is E36.19, E36.24 and E36.31 (fallback E29.11-E29.15). |
