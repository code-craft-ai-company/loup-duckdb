"""E00 Foundation: toolchain, upstream reference, sqllogictest runner, runtime asks (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E00', "title": 'E00 Foundation: toolchain, upstream reference, sqllogictest runner, runtime asks',
    "start": '2026-12-21', "end": '2027-02-26',
    "segments": [
        {"key": 'E00.s1', "title": 'Toolchain, package and conventions', "items": [
            ('E00.1', 'Install Loup Lite 1.36.1 and pin it for the project', T, 'p1',
             'Loup: tools/env.sh, tools/toolchain-pin.txt. Install from the Loup releases into ~/.loup, verify '
             'SHA256SUMS and record the pinned version in CLAUDE.md and tools/toolchain-pin.txt; tools/env.sh '
             'refuses to run with another version. Done when: `loup --version` reports 1.36.1 and a hello-world '
             '.loup builds natively for the host libOS lane with no libc.'),
            ('E00.2', 'Package manifest and the `duckdb` library and binary skeleton', T, 'p1',
             'Loup: loup-duckdb.lppkg, source/main/version.loup, source/shell/main.lphc. The engine library '
             '(source/) and the shell entry (source/shell), host libOS lane, no libc (D2); the version line and '
             'source id come from upstream (v1.5.6, 069cc9f9b5be). Done when: `tools/build.sh` produces '
             "build/duckdb whose `-version` line matches the reference v1.5.6 build's byte for byte."),
            ('E00.3', 'Coding conventions and upstream-mapping rules', T, 'p2',
             'Loup: docs/conventions.md. Upstream src/<area>/<path>.cpp maps to source/<area>/<path>.loup '
             '(specs/compatibility-target.md); each module header names the upstream files it ports; module modes '
             '(host.dual for engine logic, host.native only for platform/host and entry points); naming rule for '
             'upstream classes that clash with Loup built-ins (DuckDB has its own String, and Result/Option/List '
             'are taken); where the Loup pitfalls list lives (copied rules from ../loup-postgresql/CLAUDE.md). '
             'Done when: reviewed and referenced from CLAUDE.md.'),
            ('E00.4', 'Continuous build-and-test program', T, 'p2',
             'Loup: tools/ci.loup. One Loup program (D12; run with `loup run`, so it works wherever Loup does, '
             'Helios included): build, unit tests (`loup test --strict tests/unit`), code-generator freshness '
             'check (E00.s5), and the sqllogictest scoreboard on the configured subset. Depends on: E00.s4. Done '
             'when: one command reproduces the status of main and exits non-zero on any regression against the '
             'previous scoreboard.'),
        ]},
        {"key": 'E00.s2', "title": 'Upstream DuckDB v1.5.6 and the reference oracle', "items": [
            ('E00.5', 'tools/fetch-upstream.sh: download and verify DuckDB v1.5.6', T, 'p1',
             'Loup: tools/fetch-upstream.sh. Fetch tag v1.5.6 (commit 069cc9f9b5be), verify commit and archive '
             'hash, unpack into third_party/duckdb-1.5.6; idempotent; fails if the clone has local changes, since '
             'test/ and data/ are used in place and never edited. Done when: a clean checkout reproduces the tree '
             'bit for bit.'),
            ('E00.6', 'Reference DuckDB v1.5.6 build as the differential oracle (host only, never shipped)', T, 'p1',
             'Upstream: CMakeLists.txt, Makefile, test/CMakeLists.txt. Loup: tools/build-reference.sh. CMake '
             'release build of third_party/duckdb-1.5.6 with BUILD_EXTENSIONS '
             'core_functions;json;parquet;icu;tpch;tpcds;autocomplete, plus the upstream `unittest` and '
             '`benchmark_runner` binaries, into a host-only directory outside the package. Never linked into or '
             'shipped with loup-duckdb (D2). Done when: reference `duckdb`, `unittest` and `benchmark_runner` run '
             'and report v1.5.6 069cc9f9b5be.'),
            ('E00.7', 'Reference builds for the compile-time test configurations', T, 'p2',
             'Upstream: test/configs/vector_size_512.json, test/configs/latest_storage.json, '
             'test/configs/block_verification.json. Loup: tools/build-reference.sh. Some upstream configs need a '
             'different compile, not only a config file: STANDARD_VECTOR_SIZE=512 (require vector_size, 7+5+2 '
             'files), DUCKDB_LATEST_STORAGE (require no_latest_storage, 8 files), DUCKDB_ALTERNATIVE_VERIFY '
             '(require no_alternative_verify, 50 files) and the debug/relassert build that enables vector '
             'verification. Build each variant once so the baseline (E00.8) covers them. Done when: each variant '
             'builds and its unittest runs one file.'),
            ('E00.8', 'Reference baseline: which upstream tests pass on the reference', T, 'p1',
             'Loup: tests/compat/reference-baseline.json. Run the reference unittest over every test/**/*.test and '
             '*.test_slow (4,870 files) in the default configuration, then under each config in test/configs that '
             'the project targets, and record pass/skip(reason)/fail and wall time per file. This list defines '
             "'passes' for the goal and for every sweep item. Depends on: E00.6, E00.7. Done when: the baseline is "
             "committed with the reference build's version line and can be regenerated with one command."),
            ('E00.9', 'Differential oracle harness', T, 'p2',
             "Loup: tools/diff-sql. Run the same statements on the reference CLI, or read the reference's recorded"
             ' answers (E00.49) where no reference runs, and on loup-duckdb; compare results, error text, EXPLAIN '
             'output and duckdb_settings(); cross-open files (.duckdb, .wal, CSV, JSON, Parquet) written by either'
             ' side and report the first differing byte with its structure (block, row group, page). Used by E13, '
             'E14, E21, E22 and E23 for byte compatibility. Depends on: E00.6. Done when: it reports a first diff '
             'on a seeded corpus (test/sql/select) and a byte diff on a pair of .duckdb files.'),
            ('E00.47', 'Deterministic reference build for byte-identical files', T, 'p1',
             'Loup: tools/reference-patches/, tools/build-reference.sh. Decided 2026-12-19: .duckdb, WAL and '
             'CSV/JSON/Parquet output is byte-identical to DuckDB v1.5.6, not only interchangeable. The random '
             'fields DuckDB writes (the 16-byte db identifier from storage version 67, the persisted reservoir '
             'table sample, encryption nonces and salts) come from RandomEngine without a fixed seed, so a '
             'second reference variant takes its seed from an environment variable. The patch is applied to a '
             'copy under $LOUP_DUCKDB_SCRATCH, never to third_party/duckdb-1.5.6, and loup-duckdb honours the '
             'same variable. Comparisons run with threads=1. Byte-identical zstd and gzip output is A3\'s part '
             '(frames equal to libzstd 1.5.6 and miniz 10.0.3); EXPLAIN order is E08.2\'s. Depends on: E00.6. '
             'Done when: two runs of one workload with one seed give identical files on the reference, and '
             'E13.55 uses it.'),
            ('E00.49', 'Recorded reference answers, so comparisons run where only Loup runs', T, 'p1',
             'Loup: tests/compat/reference/, tools/record-reference.loup. Helios runs only Loup code (D12), so '
             "upstream's C++ reference can never run there; what the reference knows is recorded on a development "
             "host as data instead. A Loup program drives the deterministic reference build's own binaries "
             '(duckdb, unittest; E00.47) and stores: per-file verdicts (the E00.8 baseline), per-command outcomes '
             "of every file from upstream's runner in mode output_result (names, types, values rendered by the "
             'engine, error text; values with tabs or newlines flagged; E00.28), the EXPLAIN corpus (E08.4), the '
             'files the byte-compatibility workloads write (.duckdb, WAL, CSV, JSON, Parquet; D4) and the shell '
             'outputs (E25.22). E00.9, E00.28, E08.4 and the D4 checks compare against the recording whenever no '
             'reference build is at hand; on the host they can still run the reference live, and both must agree. '
             'Recordings are regenerated by one command and are checked for staleness against the reference '
             "build's version line and patch stamp. Depends on: E00.8, E00.47. Done when: a copy of the repository"
             ' with no reference build and no C++ toolchain runs E00.9 and the D4 checks from the recording with '
             'the same verdicts as the live run.'),
        ]},
        {"key": 'E00.s3', "title": 'Loup sqllogictest runner: test-file format and directives', "items": [
            ('E00.10', 'Runner design: architecture and the engine interface', T, 'p1',
             'Upstream: test/sqlite/sqllogic_test_runner.hpp, test/sqlite/sqllogic_command.hpp, '
             'test/sqlite/README.md, test/include/test_helpers.hpp, third_party/catch. Loup: '
             'tests/harness/sqllogictest/. Decide: how the runner drives an engine (an in-process Loup backend on '
             'the E24 Connection API, and a host-only backend on the reference build for validation, behind one '
             'interface: open database with config, connections by name, run SQL, materialized typed result or '
             'error); one process per test file for crash isolation; the result model the comparisons need (typed '
             'columns, values cast to VARCHAR through the engine, as upstream does). Catch (third_party/catch) is '
             'dropped: the runner is its own driver and reporter. Done when: the design note is reviewed and the '
             'interface compiles with a stub backend.'),
            ('E00.11', 'Test-file reader and tokenizer', F, 'p1',
             'Upstream: test/sqlite/sqllogic_parser.cpp, test/sqlite/sqllogic_parser.hpp. Loup: '
             'tests/harness/sqllogictest/parser.loup. Lines with \\r stripped; blank or #-comment lines separate '
             'records; statement text up to a blank line or ----; expected results up to the next empty line; '
             'expected error text only for statement error/maybe (and required for them outside the original '
             'sqlite tests); whitespace tokenizing of the directive line; the rule that single-line directives '
             "must be followed by a blank or comment line; failures reported as '<file>:<line>: <message>' like "
             'upstream. Done when: all 4,870 files under third_party/duckdb-1.5.6/test tokenize with no unknown '
             'directive and the record count per file equals a reference dump.'),
            ('E00.12', 'Test discovery, groups and skip lists', F, 'p1',
             'Upstream: test/sqlite/test_sqllogictest.cpp, test/unittest.cpp, scripts/get_test_list.py. Loup: '
             'tests/harness/sqllogictest/discover.loup, tests/harness/skip.json. Find every .test, .test_slow and '
             '.test_coverage under test/ (and the in-tree extensions\' test dirs) with upstream\'s group names and '
             'the slow/coverage tags; select by path, glob, group or tag; a project skip list with a reason and '
             'owning epic per entry for files that cannot run as sqllogictest here (out-of-scope extensions are '
             'skipped by require, not listed). Working directory is the upstream root, because tests name '
             'data/... relative paths. Done when: the discovered list equals the reference unittest --list-test-'
             'names-only output.'),
            ('E00.13', 'Substitutions, test directories and environment variables', F, 'p1',
             'Upstream: test/helpers/test_helpers.cpp, test/helpers/test_config.cpp, test/include/test_config.hpp. '
             'Loup: tests/harness/sqllogictest/env.loup. __TEST_DIR__ (3,551 uses), {DATA_DIR} (3,116), '
             '{TEMP_DIR} (510), {TEST_DIR}, {UUID}, {TEST_NAME}, {BASE_TEST_NAME}, {TEST_NAME__NO_SLASH}, '
             '__WORKING_DIRECTORY__, __BUILD_DIRECTORY__ and ${VAR} or {VAR} for test-env variables; a fresh '
             'per-test temp directory, created and cleared like ClearTestDirectory, and deletion of database files '
             'the test created; both the raw and the substituted expected text are accepted when comparing, as '
             'upstream does. Depends on: E01. Done when: a unit test covers each keyword and the files under '
             'test/sql/copy/csv that use {DATA_DIR} resolve their paths.'),
            ('E00.14', 'statement ok / error / maybe and error matching', F, 'p1',
             'Upstream: test/sqlite/result_helper.cpp, test/sqlite/sqllogic_command.cpp. Loup: '
             'tests/harness/sqllogictest/statement.loup. statement ok (4,620 files), error (1,662), maybe (52), '
             'debug and debug_skip; optional connection name. Error matching: substring of the error message '
             '(raw and keyword-substituted), <REGEX>: and <!REGEX>: as a full match with dot matching newlines '
             '(629 files), matched with Loup\'s system.regex directly through a small harness adapter '
             '(tests/harness/sqllogictest/regex.loup, full match, dot matching newlines) that moves onto E28.2 '
             'once it lands; a sweep of the 629 files lists any pattern system.regex reads differently from RE2. An internal error never satisfies statement error '
             '(TestIsInternalError, always_fail_error_messages); ignore_error_messages turns a match into a skip '
             'of the rest of the file. Depends on: E24, E00.44. Done when: on the reference backend the verdicts '
             'equal unittest for test/sql/error and test/sql/catalog.'),
            ('E00.15', 'query: header, value rendering and result layouts', F, 'p1',
             'Upstream: test/sqlite/result_helper.cpp, test/sqlite/result_helper.hpp. Loup: '
             'tests/harness/sqllogictest/query.loup. query <T|I|R...> [sort|connection] [label] (3,990 files): '
             'column count from the type string; rendering each value through a VARCHAR cast in the engine, NULL, '
             '(empty) for empty strings, booleans as 1/0, NUL bytes as \\0, and for the original sqlite tests '
             'floats and decimals cast to BIGINT; expected values either one per line or one row per line split '
             'on tabs, with upstream\'s guess rules; column-count mismatch handling and the messages that go '
             'with it; <FILE>: expected results read with read_csv (62 files; needs E21). Depends on: E03, E24. '
             'Done when: on the reference backend the verdicts equal unittest for test/sql/select and '
             'test/sql/types.'),
            ('E00.16', 'Sort modes and value comparison', F, 'p1',
             'Upstream: test/sqlite/result_helper.cpp. Loup: tests/harness/sqllogictest/compare.loup. nosort, '
             'rowsort/sort (row-wise, byte order of the rendered strings) and valuesort (each value '
             'independently); the default sort_style from the config with the second comparison pass; exact '
             'string comparison first, then <REGEX>: per value, then numeric comparison by casting both sides to '
             "the column's SQL type (Value::ValuesAreEqual tolerance for floats) and boolean true/false vs 1/0. "
             "Mismatch report 'Mismatch on row N, column C(index i)'. Depends on: E03. Done when: unit tests over "
             'recorded results, and the reference-backend verdicts equal unittest for test/sql/aggregate.'),
            ('E00.17', 'Hashed results and query labels', F, 'p2',
             'Upstream: test/sqlite/result_helper.cpp. Loup: tests/harness/sqllogictest/hash.loup. '
             "'N values hashing to <md5>' results (43 files): MD5 over each rendered value plus newline after "
             'sorting; hash-threshold; labels (233 files) whose hash is shared across queries and connections '
             'under a lock, reset label; mode output_hash prints instead of comparing. MD5 is the engine\'s own '
             'port, done early for the runner (E00.46). Depends on: E00.46. Done when: hashes '
             'equal the reference for test/sql/tpch and the label files in test/sql/join.'),
            ('E00.18', 'skipif/onlyif, mode, halt, hash-threshold, set and reset', F, 'p2',
             'Upstream: test/sqlite/sqllogic_test_runner.cpp. Loup: tests/harness/sqllogictest/runner.loup. '
             'skipif/onlyif on system names (duckdb; postgresql counts as ours for the original sqlite tests) and '
             'on loop variables with = <> < <= > >= joined by && (numeric for ordering, string for equality); '
             'mode skip/unskip (89 and 35 uses), output_result, output_hash, no_output, debug; halt; '
             'hash-threshold; set ignore_error_messages / always_fail_error_messages (comma lists with spaces) and '
             'set seed (runs SELECT SETSEED and forces skip_reload); reset label. Done when: unit tests per '
             'directive and the reference-backend verdicts equal unittest for test/sql/function.'),
            ('E00.19', 'loop, foreach, endloop and continue', F, 'p1',
             'Upstream: test/sqlite/sqllogic_test_runner.cpp, test/sqlite/sqllogic_command.cpp. Loup: '
             'tests/harness/sqllogictest/loops.loup. loop i start end (380 files), foreach (425), nested loops, '
             'commands buffered until the outer endloop and then executed; substitution of ${i} and {i} in SQL, '
             'expected results and load paths; foreach token groups <compression>, <alltypes>, <numeric>, '
             '<integral>, <signed>, <unsigned>, <all_types_columns> and !token removal, and comma-separated '
             'multi-variable foreach; continue skips the rest of the innermost iteration. Done when: the '
             'reference-backend verdicts equal unittest for test/sql/storage/compression and test/sql/types.'),
            ('E00.20', 'concurrentloop and concurrentforeach', F, 'p2',
             'Upstream: test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/concurrent.loup. '
             'Each iteration on its own thread with a fresh connection (on_new_connection applied), iterations '
             'shuffled, at most max_test_threads at once; only statement, query, sleep and reset label allowed '
             'inside; no nesting of parallel loops, no named connections, no restart; first failure stops the '
             'file and is reported with its iteration. 98 + 6 files. Depends on: E01, E09. Done when: '
             'test/sql/parallelism/interquery passes on the reference backend as under unittest.'),
            ('E00.21', 'require, require-env and test-env', F, 'p1',
             'Upstream: test/sqlite/sqllogic_test_runner.cpp. Loup: tests/harness/sqllogictest/require.loup. '
             'require on extensions (1,225 files: parquet 415, json 171, tpch 159, autocomplete 82, icu 63, tpcds '
             '25 are built in and present, D7; httpfs 46, sqlite_scanner 3, inet 3 are not built and skip, as on '
             'a reference build without them; unknown names fail); on build properties vector_size, '
             'exact_vector_size, block_size, 64bit, longdouble, ram, disk_space, noforcestorage, skip_reload, '
             'no_alternative_verify, no_latest_storage, no_vector_verification, no_extension_autoloading with '
             'its EXPECTED/FIXME explanation, allow_unsigned_extensions, vacuum_rebuild_indexes, notwindows, '
             'windows, notmusl, notmingw, mingw, nothreadsan, strinline; --require turning a missing requirement '
             'into a failure; require-env and test-env with the implicit env[...] tags. Depends on: E01. Done '
             'when: the skip counts per reason equal the reference baseline (E00.8).'),
            ('E00.22', 'load, restart, reconnect and named connections', F, 'p1',
             'Upstream: test/sqlite/sqllogic_command.cpp. Loup: tests/harness/sqllogictest/lifecycle.loup. load '
             '<path> [readonly|readwrite] [version] (705 files): delete the target unless read-only, set '
             'access_mode and serialization_compatibility, initial_db from the config; restart (373 files) '
             'keeping config options, user settings, client config, search path and the query log writer, with '
             'no_extension_load; the force-reload mode that restarts before each query when CanRestart holds (no '
             'attached databases, prepared statements, open transaction or temporary objects); reconnect re-'
             'running on_init/on_new_connection; named connections created on first use (148 files). Depends on: '
             'E24, E13. Done when: test/sql/storage/wal and test/sql/attach verdicts on the reference backend equal '
             'unittest.'),
            ('E00.23', 'sleep, unzip and tags', F, 'p2',
             'Upstream: test/sqlite/sqllogic_test_runner.cpp, test/sqlite/validate_tags_usage.sh, test/sqlite/tags/. '
             'Loup: tests/harness/sqllogictest/misc.loup. sleep N second(s)/milli/micro/nano; unzip <file.gz> '
             '[target|NULL] into __TEST_DIR__ (21 files, gzip through E00.24 until the codec package lands); tags declared once, before any test '
             'command, plus implicit tags (slow, coverage, env[...]); select-tag, select-tag-set, skip-tag, '
             'skip-tag-set with OR between sets and AND inside a set, selects before skips. '
             'Depends on: E00.24. Done when: test/sqlite/validate_tags_usage.sh passes against the Loup runner and '
             'the unzip files reach their first statement.'),
            ('E00.24', 'Minimal inflate in the test harness until the codec package lands', T, 'p2',
             'Loup: tests/harness/sqllogictest/inflate.loup. A small RFC 1951/1952 decoder (stored, fixed and '
             'dynamic Huffman blocks, CRC-32 check, multi-member), used only by unzip (E00.23). The codec package '
             '(ask A8) is wanted by 2027-07, months after the runner. E29.16 removes it. Done when: E00.23 '
             'passes without the codec package.'),
            ('E00.25', 'Test configuration files (test/configs)', F, 'p2',
             'Upstream: test/helpers/test_config.cpp, test/include/test_config.hpp, test/configs/, '
             'scripts/test_config_compare.py. Loup: tests/harness/sqllogictest/config.loup. Read the 42 JSON '
             'configs (system.json is enough here): extends and inherit_skip_tests, skip_tests with reasons, '
             'settings, on_init, on_load (incl. skip), on_new_connection, on_cleanup, initial_db with '
             '{TEST_DIR}/{BASE_TEST_NAME}, force_restart, max_threads, max_test_threads, block_size, '
             'checkpoint_wal_size, statically_loaded_extensions, sort_style, skip_error_messages, test_env, '
             'select/skip tags, verify_vector, debug_initialize, storage_version, autoloading; the command-line '
             'equivalents (--force-storage, --force-reload, ...). Done when: every config loads, and the runs of '
             'force_storage.json and peg_parser_strict.json on the reference backend equal unittest --test-config.'),
            ('E00.26', 'Failure reports and logs', F, 'p2',
             'Upstream: test/sqlite/sqllogic_test_logger.cpp, test/sqlite/sqllogic_test_logger.hpp, '
             'test/sqlite/termcolor.hpp. Loup: tests/harness/sqllogictest/logger.loup. Upstream-style failure '
             "text ('Wrong result in query!', 'Query unexpectedly failed', expected vs actual tables, the SQL "
             'and file:line), ANSI colours only on a terminal, CI annotations, summarize_failures, and one '
             'machine-readable JSON record per file (status, first failing line, reason, time) for the '
             'scoreboard. Done when: a failing file prints the same report as unittest, minus colours, and its '
             'JSON record validates.'),
            ('E00.46', 'MD5 for the runner and the engine (RFC 1321)', F, 'p1',
             'Upstream: src/common/crypto/md5.cpp, src/include/duckdb/common/crypto/md5.hpp. Loup: '
             'source/common/crypto/md5.loup. Brought forward from E33 (decided 2026-12-19) because the runner\'s '
             'hashed results (E00.17, 43 files) need it in E00, and neither Loup Lite nor loup.crypto has MD5. '
             'DuckDB\'s own MD5Context (not mbedtls): streaming Add, Finish, FinishHex with ToBase16, as used by '
             'md5(), md5_number() and md5_number_lower/upper (E18.36). @mode(host.dual), so the interpreted '
             'runner and the native engine share it. Depends on: E00.1. Done when: the RFC 1321 vectors and '
             'hashes of rendered results recorded from the reference match, interpreted and native.'),
        ]},
        {"key": 'E00.s4', "title": 'Runner at scale: parallel runs, validation and the scoreboard', "items": [
            ('E00.27', 'Parallel file runner', F, 'p1',
             'Upstream: scripts/run_tests_one_by_one.py. Loup: tests/harness/run.loup (the one command, no shell '
             'wrapper, D12). Run test files in parallel, one process each, with a per-file timeout, memory cap '
             '(io.proc start, timeoutMs, memoryLimit; the runner is a script until ask A11 brings io.proc to '
             'native programs, E36.39), crash detection (signal, abort, Loup panic), retries off, sharding and '
             'resume from a previous run; deterministic ordering of the report. Depends on: E01. Done when: the '
             'full suite runs on the reference backend in one command and a crashing or hanging file is reported '
             'without stopping the run.'),
            ('E00.28', 'Runner validation against the reference build', T, 'p1',
             'Loup: tests/harness/backend/reference.loup. No C++ (D12). The reference backend replays outcomes '
             "recorded from upstream's own runner (E00.49: copies of the test files in mode output_result, run by "
             'the reference build from its own copy of the tree), so it serves every file, named connections, '
             "restarts and concurrent loops included, and runs anywhere Loup runs. Compare the runner's verdict "
             'per file with the baseline from unittest (E00.8); every difference is a runner bug. The duckdb CLI '
             'was studied for this and set aside (no column types, errors not tied to commands; '
             'specs/sqllogictest-runner.md section 3). Depends on: E00.8, E00.49. Done when: identical '
             'pass/skip/fail lists on every recorded file in the default config.'),
            ('E00.29', 'Runner self-tests', T, 'p2',
             'Upstream: test/sqlite/select1.test_slow, test/sqlite/select2.test_slow, test/sqlite/select3.test_slow, '
             'test/sqlite/select4.test_slow, test/sqlite/tags/. Loup: tests/unit/harness/. Unit tests for the '
             'reader, comparisons, loops and conditions; the original sqlite select tests (integer_division on, '
             'floats rendered as integers, skipif postgresql semantics) and the tag fixtures as end-to-end '
             'checks. Done when: green in CI on the reference backend.'),
            ('E00.30', 'Compatibility scoreboard in tests/compat', T, 'p1',
             'Loup: tests/compat/, tests/compat/scoreboard.loup. Dated JSON and markdown per run: pass/fail/skip '
             'per file and per test/sql/<dir> against the reference baseline, the epic each directory belongs to '
             '(specs/epic-breakdown.md), newly passing and newly failing files against the previous run, and the '
             'first failure reason grouped by message. Depends on: E00.26, E00.27. Done when: one run is recorded '
             "and its summary is posted to the project's coordination channel."),
            ('E00.31', 'Scoreboard over the test-config matrix', T, 'p2',
             'Upstream: test/configs/. Loup: tests/compat/. Columns for the configs the project targets '
             '(default, force_storage, force_restart, latest_storage, block_size_16kB, vector_size_512, '
             'peg_parser_strict, verify_vector variants), each against its own reference baseline. Depends on: '
             'E00.25. Done when: the matrix is produced nightly by tools/ci.sh.'),
            ('E00.32', 'Runner performance', T, 'p3',
             'Loup: tests/harness/. Measure the runner\'s own overhead: wall time of the full test/sql sweep on '
             'the reference backend against upstream unittest on the same machine and thread count, and the '
             'per-file start-up cost. Done when: the sweep is within 1.5x of unittest and per-file overhead is '
             'under 50 ms.'),
            ('E00.33', 'Runner leak check', T, 'p3',
             'Loup: tests/harness/. The runner process stays flat over a long file (the loop-heavy '
             'test/sql/storage/compression files) under tools/leakcheck. Depends on: E35. Done when: no growth '
             'per iteration is reported.'),
        ]},
        {"key": 'E00.s5', "title": "Code generators for upstream's JSON-specified sources", "items": [
            ('E00.34', 'Generator framework and freshness check', T, 'p1',
             'Upstream: scripts/python_helpers.py. Loup: tools/codegen/. Loup programs (D12: a generator can be '
             'rerun on Helios) that read upstream JSON in place and write Loup modules under source/ with a header'
             ' naming the JSON source and the generator; deterministic output; a --check mode regenerates into a '
             "temp tree and diffs. Upstream's Python generators are read for the behaviour to match, never run. "
             'Done when: CI fails on stale generated files.'),
            ('E00.35', 'Serialization generator', F, 'p1',
             'Upstream: scripts/generate_serialization.py, src/include/duckdb/storage/serialization/. Loup: '
             'tools/codegen/serialization.loup. Emit Serialize and Deserialize for the 18 JSON specs (739 '
             'members): field ids, defaults and default-skipping, pointer types, base classes with enum-switched '
             'constructors, custom implementations left to hand-written code, and fields gated by a minimum '
             'serialization version. Output goes to source/storage/serialization/ (E02.s4). Depends on: E13 (owns '
             'the shared files). Done when: generated code for types.json and parsed_expression.json compiles and '
             'round-trips against bytes written by the reference.'),
            ('E00.36', 'Enum utilities generator', F, 'p1',
             'Upstream: scripts/generate_enum_util.py, scripts/generate_enums.py, '
             'extension/json/include/json_enums.json. Loup: tools/codegen/enum_util.loup. Scan the enum '
             "declarations under src/include/duckdb (and the JSON extension's enum JSON) and emit ToString / "
             "FromString with upstream's exact string spellings and its alias table. Output: "
             'source/common/enum_util.loup (E02.s3). Done when: every enum round-trips and the strings equal the '
             'upstream enum_util.cpp.'),
            ('E00.37', 'Function list generator', F, 'p1',
             'Upstream: scripts/generate_functions.py, src/function/scalar/string/functions.json, '
             'extension/core_functions/scalar/string/functions.json. Loup: tools/codegen/functions.loup. From the '
             'functions.json files under src/function and extension/core_functions: names, aliases, descriptions, '
             'examples, categories and the registration list (function_list), so that duckdb_functions() matches. '
             'Done when: the generated list has the same entries, in the same order, as upstream '
             'function_list.cpp.'),
            ('E00.38', 'Settings generator', F, 'p1',
             'Upstream: scripts/generate_settings.py, scripts/settings_scripts/. Loup: '
             'tools/codegen/settings.loup. Setting classes with name, description, type, scope, default, aliases, '
             'on-set/on-reset hooks to hand-written code, in upstream order, for duckdb_settings() and SET/RESET '
             '(E24). Depends on: E24 (owns the shared files). Done when: the generated table equals upstream '
             'settings.hpp and autogenerated_settings.cpp entry by entry.'),
            ('E00.39', 'Storage-info, metric and vector-size generators', F, 'p2',
             'Upstream: scripts/generate_storage_info.py, scripts/generate_metric_enums.py, scripts/metrics/, '
             'scripts/generate_vector_sizes.py, scripts/generate_storage_version.py. Loup: '
             'tools/codegen/storage_info.loup, tools/codegen/metrics.loup. version_map.json to the storage and '
             'serialization version tables (versions 64-68, serialization 1-7, the version-name strings); '
             'metric_type.json to the MetricType enum, groups and profiling helpers; the incremental selection '
             'vector for each supported STANDARD_VECTOR_SIZE. Depends on: E02 (owns the shared files). Done when: '
             'tables equal upstream storage_info.cpp and metric_type.cpp.'),
            ('E00.40', 'Extension entries generator', F, 'p2',
             'Upstream: scripts/generate_extensions_function.py. Loup: tools/codegen/extension_entries.loup. The '
             'function, setting, type, copy-function and secret type lists per extension, used for "... is in the '
             'X extension" errors and autoloading. With static extensions (D7) the in-tree ones resolve directly; '
             'the out-of-tree entries (httpfs, spatial, ...) still drive the error text. Depends on: E24 (owns the'
             ' shared files). Done when: the generated tables equal upstream extension_entries.hpp.'),
        ]},
        {"key": 'E00.s6', "title": 'Loup runtime asks', "items": [
            ('E00.41', 'Ask Loup: A1 Arrow-compatible columnar tables in the runtime', T, 'p1',
             'Loup: status/loup-asks/A1-runtime-tables.md. File and track ask A1 (specs/loup-runtime.md, filed '
             '2026-12-19 as ak_04XH9802KRNA): a pandas-style table type with an Arrow-compatible layout incl. '
             'Utf8View/ListView, dictionary and run-end encodings, raw buffer access, freestanding and native on '
             'libOS. Gates E03.s1 and E27. Answered 2026-12-19 (M-16-23): yes, one Arrow-compatible table package '
             'shared with loup-sqlite and loup-postgresql, but built by us. The user chose to ask Loup to build it '
             'instead (A6, D11), tracked in E36.s2. Done when: the answer is recorded (specs/loup-runtime.md).'),
            ('E00.42', 'Ask Loup: A2 JSON library in the runtime', T, 'p1',
             'Loup: status/loup-asks/A2-runtime-json.md. File and track ask A2 (ak_NGCBGS0FXJCM): read-only '
             'compact document, mutable document, exact numbers, duplicate-key/comment/NaN/UTF-8 options with byte '
             'offsets, streaming NDJSON, JSON Pointer. Not only E22 needs it: the core uses yyjson too '
             '(StringUtil JSON maps and errors_as_json, the JSON EXPLAIN renderer, GEOMETRY CRS PROJJSON, VARIANT '
             'to JSON, the profiler output, Arrow extension types). Answered 2026-12-19 (M-16-23): yes, a document '
             'API in system.json, but built by us; asked of Loup instead as A7 (D11), tracked in E36.s4. Done when: '
             'the answer is recorded (specs/loup-runtime.md).'),
            ('E00.43', 'Ask Loup: A3 compression codecs in the runtime', T, 'p1',
             'Loup: status/loup-asks/A3-runtime-codecs.md. File and track ask A3 (ak_N49F02WTRCVJ): '
             'DEFLATE/zlib/gzip, zstd, LZ4 (block format only), Snappy, Brotli and XXH64; one-shot and streaming, '
             'levels, output byte-identical to the reference libraries (zstd 1.5.6, miniz 10.0.3, snappy 1.2.1, '
             'brotli 1.1.0). Answered 2026-12-19 (M-16-23): yes, as a codec package that loup-duckdb writes and '
             'Loup\'s lead reviews (spec PR, then one PR per codec); scope corrections posted in the thread. '
             'Gates E02.s6, E14, E21, E23, E29. Asked of Loup to build instead as A8 (D11), tracked in E36.s5 to '
             'E36.s7. Done when: the answer is recorded (specs/loup-runtime.md).'),
            ('E00.44', 'Ask Loup: confirm system.regex is native, freestanding and RE2-compatible', T, 'p1',
             'Loup: status/loup-asks/. The open question in specs/loup-runtime.md: does system.regex lower '
             'natively on libOS and freestanding, does it accept RE2 syntax with RE2 capture semantics, error text '
             'and the options DuckDB sets (dot_nl, case-insensitive, longest match)? Gates whether E28 is an '
             'adapter or an RE2 port, and the runner\'s <REGEX>: matching, which uses system.regex directly '
             '(E00.14). Done when: answered.'),
            ('E00.45', 'Ask Loup: A4 AES-GCM in the runtime', T, 'p1',
             'Loup: status/loup-asks/A4-runtime-aes-gcm.md. Track ask A4 (filed 2026-12-19 as ak_WX649SEZ09JR): '
             'AES-128/192/256-GCM (NIST SP 800-38D), one-shot and streaming, AAD, constant-time tag check, native '
             'on libOS and freestanding, and confirmation that runtime.entropy() is a CSPRNG; optionally AES-CTR, '
             'SHA-256 HMAC and PBKDF2. Gates encrypted database files (E13, E33) and Parquet modular encryption '
             '(E23). Answered 2026-12-19: AES-GCM, AES-CTR, HMAC and the DRBGs exist in the loup repository\'s '
             'loup.crypto (Lite 1.36.1 ships only its hash and util parts); the gaps, constant-time AES and '
             'streaming AEAD (loup#3479), are ours to build as PRs to loup. MD5 is E00.46; SHA-1 and RSA '
             'verification stay E33 work. The gaps and Lite shipping are asked of Loup as A9 (D11), tracked in '
             'E36.11. Done when: the answer is recorded (specs/loup-runtime.md).'),
            ('E00.48', 'Ask Loup: A5 glibc-identical libm in the runtime', T, 'p1',
             'Loup: status/loup-asks/A5-runtime-libm.md. File and track ask A5 (decided 2026-12-19): the C '
             'math functions DuckDB calls, with results equal bit for bit to glibc on x86-64 and AArch64, '
             'native on libOS and freestanding; offer the pure-Loup libm of loup-postgresql as a starting '
             'point. Gates E18.24 (and E14 ALP, E19, E32 through it). Done when: accepted with a version, or '
             'declined (then E18.65 applies); we ask Loup to build it, not us (D11; follow-up posted 2026-12-20). '
             'Acceptance is E36.10.'),
        ]},
    ],
}
