"""E35 Conformance and performance (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E35', "title": 'E35 Conformance and performance',
    "start": '2027-01-04', "end": '2028-12-31',
    "segments": [
        {"key": 'E35.s1', "title": 'Statement verification', "items": [
            ('E35.1', 'Statement verifier framework and the plan-level verifiers', F, 'p1',
             'Upstream: src/verification/statement_verifier.cpp, src/include/duckdb/verification/statement_verifier.hpp, '
             'src/verification/copied_statement_verifier.cpp, src/verification/deserialized_statement_verifier.cpp, '
             'src/verification/parsed_statement_verifier.cpp, src/verification/unoptimized_statement_verifier.cpp, '
             'src/include/duckdb/verification/copied_statement_verifier.hpp, '
             'src/include/duckdb/verification/deserialized_statement_verifier.hpp, '
             'src/include/duckdb/verification/parsed_statement_verifier.hpp, '
             'src/include/duckdb/verification/unoptimized_statement_verifier.hpp. '
             'Loup: source/verification/. '
             'StatementVerifier: the verification types, Run with result materialisation, Compare with the '
             'reference error texts ("Query results do not match", "Query failed but original statement '
             'succeeded"), and the checks: Copy() equality of statements, ToString re-parse '
             '(parsed), binary serialize/deserialize round trip (deserialized, through E06 and E04 '
             'serializers), and the plan without optimizers (unoptimized). Called from '
             'ClientContext::VerifyQuery (E24) when PRAGMA enable_verification is on. '
             'Depends on: E24, E06. '
             'Done when: enabling verification on the E00 smoke set gives no false mismatches.'),
            ('E35.2', 'Prepared, caching, fetch-row, explain and external verifiers', F, 'p1',
             'Upstream: src/verification/prepared_statement_verifier.cpp, src/verification/no_operator_caching_verifier.cpp, '
             'src/verification/fetch_row_verifier.cpp, src/verification/explain_statement_verifier.cpp, '
             'src/verification/external_statement_verifier.cpp, '
             'src/include/duckdb/verification/prepared_statement_verifier.hpp, '
             'src/include/duckdb/verification/no_operator_caching_verifier.hpp, '
             'src/include/duckdb/verification/fetch_row_verifier.hpp, '
             'src/include/duckdb/verification/explain_statement_verifier.hpp, '
             'src/include/duckdb/verification/external_statement_verifier.hpp. '
             'Loup: source/verification/. '
             'Prepared re-execution with constants extracted as parameters (PREPARE/EXECUTE/DEALLOCATE), running '
             'without operator caching, fetch-row scans (verify_fetch_row), EXPLAIN of the statement, and '
             'external execution (verify_external), with their settings and the skip rules for statements '
             'that cannot be verified. '
             'Depends on: E35.1. '
             'Done when: each verifier runs on the E00 smoke set without false mismatches.'),
        ]},
        {"key": 'E35.s2', "title": 'Test configurations', "items": [
            ('E35.3', 'enable_verification configuration passes as the reference does', T, 'p1',
             'Loup: tests/harness/configs. '
             'The whole test/sql tree and the corpora under enable_verification and '
             'enable_verification_for_debug (the runner\'s config support is E00). '
             'Depends on: E35.s1, E00. '
             'Tests: test/configs/enable_verification.json, test/configs/enable_verification_for_debug.json. '
             'Done when: the pass list equals the reference baseline (E00) for both configurations.'),
            ('E35.4', 'Storage configurations pass as the reference does', T, 'p1',
             'Loup: tests/harness/configs. '
             'Every test run against an on-disk database, restarted, with 16 kB blocks, at the latest storage '
             'version, with block checksums verified, with storage compatibility options, compressed in-memory '
             'tables, prefetching, forced index rebuild on vacuum, WAL verification and a 100 MiB block '
             'allocator. '
             'Depends on: E13, E14, E35.3. '
             'Tests: test/configs/force_storage.json, test/configs/force_storage_restart.json, '
             'test/configs/block_size_16kB.json, test/configs/latest_storage.json, '
             'test/configs/latest_storage_block_size_16kB.json, test/configs/block_verification.json, '
             'test/configs/block_verification_latest.json, test/configs/storage_compatibility.json, '
             'test/configs/compressed_in_memory.json, test/configs/prefetch_all_storage.json, '
             'test/configs/vacuum_rebuild_indexes_force_storage.json, test/configs/wal_verification.json, '
             'test/configs/verify_fetch_row.json, test/configs/block_allocator_100mib.json. '
             'Done when: each of the 14 configurations matches the reference baseline.'),
            ('E35.5', 'Execution and parser configurations pass as the reference does', T, 'p2',
             'Loup: tests/harness/configs, build/vector_size_512. '
             'hash_zero (all hashes 0), vector_size_512 (a compile-time vector size: a separate build profile '
             'with STANDARD_VECTOR_SIZE 512, skip_compiled), peg_parser and peg_parser_strict (E05), '
             'no_local_filesystem, one_schema_per_test, prefetch_all_parquet_files, variant_vector and '
             'release_assertions. encryption.json loads httpfs and is measured by E33 instead. '
             'Depends on: E35.3. '
             'Tests: test/configs/hash_zero.json, test/configs/vector_size_512.json, test/configs/peg_parser.json, '
             'test/configs/peg_parser_strict.json, test/configs/no_local_filesystem.json, '
             'test/configs/one_schema_per_test.json, test/configs/prefetch_all_parquet_files.json, '
             'test/configs/variant_vector.json, test/configs/release_assertions.json. '
             'Done when: each of the 9 configurations matches the reference baseline.'),
            ('E35.6', 'Serialization backward compatibility with DuckDB v1.1.0 to v1.4.4', T, 'p2',
             'Loup: tests/compat/bwc. '
             'Port the nightly BWC flow (test/bwc/runner.py): released DuckDB binaries v1.1.0-v1.4.4 serialize '
             'the plans of the test queries, and loup-duckdb deserializes and runs them (serialization versions '
             '1-7, E06); the per-version skip lists are the configurations. '
             'Depends on: E06, E35.3. '
             'Tests: test/configs/serialization_bwc_base.json, test/configs/serialization_bwc_v1.1.0.json, '
             'test/configs/serialization_bwc_v1.4.4.json. '
             'Done when: for each of the 15 versions the pass list equals the reference\'s.'),
        ]},
        {"key": 'E35.s3', "title": 'Suites, corpora and C++ test ports', "items": [
            ('E35.7', 'The whole test/sql tree passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'All 4,120 files (707 of them .test_slow) in the default configuration; the per-directory sweeps '
             'belong to the epics that own them, this item closes the gaps between them and tracks the '
             'remainder on the scoreboard. '
             'Depends on: E00, E35.3. '
             'Tests: test/sql/. '
             'Done when: the pass list equals the reference baseline.'),
            ('E35.8', 'Fuzzer corpus passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'Regression files from AFL, duckfuzz, sqlsmith, pedro and the public fuzzers: mostly crash and '
             'internal-error cases, so the measure includes the exact error class. '
             'Depends on: E35.7. '
             'Tests: test/fuzzer/. '
             'Done when: all 282 files pass unchanged.'),
            ('E35.9', 'Issue corpus passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'GitHub, internal, MonetDB-derived, fuzz and rigger (SQLancer) issue regressions. '
             'Depends on: E35.7. '
             'Tests: test/issues/. '
             'Done when: all 221 files pass unchanged.'),
            ('E35.10', 'Remaining corpora outside test/sql pass unchanged', T, 'p2',
             'Loup: tests/harness. '
             'test/optimizer (143 files; subsets are also in E07 and E08), test/sqlserver (2), '
             'test/db-benchmark (2), test/ldbc (1), test/sakila (1) and test/planner (1). '
             'Depends on: E35.7. '
             'Tests: test/optimizer/, test/sqlserver/, test/db-benchmark/, test/ldbc/, test/sakila/, test/planner/. '
             'Done when: all listed files pass unchanged.'),
            ('E35.11', 'Port the test/common C++ tests', T, 'p2',
             'Loup: tests/unit/common. '
             'The C++ unit tests not owned by another epic, as Loup tests with the same assertions: casts and '
             'numeric casts, string utilities, strftime, UTF-8, expression and logical type parsing, '
             'Value::ToSQLString, the LRU cache, checksums, the file system, and allocator debug info. '
             'Depends on: E02, E03, E04. '
             'Tests: test/common/test_cast.cpp, test/common/test_numeric_cast.cpp, test/common/test_string_util.cpp, '
             'test/common/test_strftime.cpp, test/common/test_utf.cpp, test/common/test_parse_expression.cpp, '
             'test/common/test_parse_logical_type.cpp, test/common/test_value_to_sql_string.cpp, '
             'test/common/test_lru_cache.cpp, test/common/test_checksum.cpp, test/common/test_file_system.cpp, '
             'test/common/test_allocator_debug_info.cpp. '
             'Done when: the 12 ported files pass on the host.'),
            ('E35.12', 'Port the C++ tests under test/sql', T, 'p2',
             'Loup: tests/unit/sql. '
             'Storage (test_storage, database size, WAL checkpoint markers, torn WAL writes, persistent '
             'sequences), table functions with bind_replace, in-out and partition info, the filter cache, '
             'concurrent attach/detach and prepared statements, multi-statement PIVOT parsing and aggregate UDFs. '
             'Depends on: E13, E24. '
             'Tests: test/sql/storage/test_storage.cpp, test/sql/storage/test_database_size.cpp, '
             'test/sql/storage/wal_checkpoint_marker.cpp, test/sql/storage/wal_torn_write.cpp, '
             'test/sql/storage/catalog/test_storage_sequences.cpp, test/sql/function/table/table_bind_replace.cpp, '
             'test/sql/function/table/table_in_out.cpp, test/sql/function/table/table_partition_info.cpp, '
             'test/sql/filter/filter_cache.cpp, test/sql/parallelism/interquery/concurrent_attach_detach.cpp, '
             'test/sql/parallelism/interquery/test_concurrent_prepared.cpp, test/sql/pivot/multi_statement_parsing.cpp, '
             'test/sql/udf_function/test_aggregate_udf.cpp. '
             'Done when: the 13 ported files pass on the host.'),
            ('E35.13', 'Port the remaining C++ tests: catalog, serialization, extensions, helpers', T, 'p3',
             'Loup: tests/unit/main. '
             'Catalog version counters, plan serialization round trips over the test queries, the extension '
             'demos rebuilt as statically linked test extensions (D7), the C API tester helper used by E27 '
             'ports, and the unittest main and pid helper replaced by the Loup test runner. '
             'Depends on: E06, E24. '
             'Tests: test/catalog/test_catalog_version.cpp, test/serialize/serialization_test.cpp, '
             'test/extension/loadable_extension_demo.cpp, test/extension/loadable_extension_optimizer_demo.cpp, '
             'test/extension/test_remote_optimizer.cpp, test/helpers/capi_tester.cpp, test/helpers/pid.cpp, '
             'test/unittest.cpp. '
             'Done when: each file is ported or recorded as not applicable with the reason.'),
            ('E35.14', 'Differential random testing against the reference', T, 'p2',
             'Loup: tools/difftest. '
             'A sqlsmith-style generator (after test/fuzzer/sqlsmith and duckfuzz) runs random queries over the '
             'TPC-H and all-types schemas on the reference and on loup-duckdb through the E00 oracle, comparing '
             'results, error classes and error texts; findings become test files in tests/regress. '
             'Depends on: E35.7. '
             'Done when: a week-long run finds no new difference.'),
            ('E35.15', 'Parser and file-format fuzzing', T, 'p3',
             'Loup: tools/fuzz. '
             'Port the OSS-Fuzz targets (SQL parsing, and the cases corpus) and add mutational fuzzing of CSV, '
             'JSON, Parquet and database files; any crash or hang is a bug. '
             'Depends on: E35.14. '
             'Tests: test/ossfuzz/parse_fuzz_test.cpp, test/ossfuzz/test_ossfuzz.cpp, test/ossfuzz/cases/. '
             'Done when: 48 hours per target find no crash.'),
        ]},
        {"key": 'E35.s4', "title": 'Benchmarks and performance', "items": [
            ('E35.16', 'Benchmark runner for the upstream .benchmark files', F, 'p1',
             'Upstream: benchmark/benchmark_runner.cpp, benchmark/interpreted_benchmark.cpp, benchmark/include/. '
             'Loup: tools/benchmark/. '
             'The interpreted benchmark format (load, run, result, cleanup, require, template parameters and '
             'includes, cache files), timing with warm-up and repetitions, per-run timeouts and result checks, '
             'run unchanged against loup-duckdb, with the reference build run by the same runner for the '
             'comparison. '
             'Depends on: E24, E00. '
             'Done when: benchmark/micro and benchmark/tpch/sf1 run unchanged on both builds.'),
            ('E35.17', 'IMDB/JOB data loader', F, 'p2',
             'Upstream: third_party/imdb/. '
             'Loup: source/third_party/imdb.loup. '
             'The IMDB schema and query constants (imdb_constants.hpp) and the loader used by benchmark/imdb and '
             'test_imdb.test (E21); the data itself is downloaded, not ported. '
             'Depends on: E35.16. '
             'Tests: benchmark/imdb/. '
             'Done when: benchmark/imdb loads and runs.'),
            ('E35.18', 'Performance harness and regression gate', T, 'p1',
             'Loup: tests/compat/perf. '
             'Same machine, same threads and memory_limit for both builds; median of five runs; results stored '
             'per commit; a regression of 10 percent on a tracked benchmark fails CI. Per-epic performance items '
             'report through it. '
             'Depends on: E35.16. '
             'Done when: the nightly run publishes a table per benchmark group.'),
            ('E35.19', 'Performance target: TPC-H and TPC-DS', T, 'p1',
             'Loup: tests/compat/perf. '
             'Proposed target 2x: total TPC-H SF10 and TPC-DS SF1 query time against the reference on the same '
             'host and threads, plus a 1.5x target per query group with a written analysis for each outlier. '
             'Depends on: E35.18. '
             'Tests: benchmark/tpch/, benchmark/tpcds/. '
             'Done when: met and recorded.'),
            ('E35.20', 'Workload suites: micro, h2oai, ClickBench, CSV, Parquet, ingestion and others', T, 'p2',
             'Loup: tests/compat/perf. '
             'Track the remaining suites against the reference and assign regressions to epics. '
             'Depends on: E35.18. '
             'Tests: benchmark/micro/, benchmark/h2oai/, benchmark/clickbench/, benchmark/csv/, benchmark/parquet/, '
             'benchmark/ingestion/, benchmark/realnest/, benchmark/taxi/, benchmark/ldbc/, benchmark/types/, '
             'benchmark/cast/, benchmark/pivot/, benchmark/appian_benchmarks/, benchmark/trainbenchmark/. '
             'Done when: every suite runs, and each benchmark over 2x of the reference has an owner.'),
            ('E35.21', 'Large-scale runs: SF100', T, 'p3',
             'Loup: tests/compat/perf. '
             'TPC-H and TPC-DS at SF100 with a memory_limit below the data size (out-of-core joins and '
             'aggregates, temporary files). '
             'Depends on: E35.19. '
             'Tests: benchmark/large/. '
             'Done when: all queries complete with correct results and times are recorded.'),
        ]},
        {"key": 'E35.s5', "title": 'Memory and leak checks', "items": [
            ('E35.22', 'tools/leakcheck: native leak harness for loup-duckdb', T, 'p1',
             'Loup: tools/leakcheck.sh, tools/leakcheck/. '
             'Port the loup-postgresql harness (tools/leakcheck.sh and tools/leakcheck/: wrap.py turning a '
             'native check into a looped program printing RSS per pass, session.py measuring growth per '
             'statement in a long session, census.patch for live-object counts in probe builds, dupfuncs.py for '
             'Loup 1.36\'s same-name function leak, uw_scan.py for the raise-edge use-after-free shape, '
             'queries.py for statement corpora). Subsystems for loup-duckdb: parser, binder/planner, execution '
             'per operator family, storage checkpoint, CSV/Parquet/JSON readers, and the shell. Every epic\'s '
             'leak item runs through it. '
             'Depends on: E00. '
             'Done when: the harness runs per subsystem with a pass/fail threshold (RSS growth from pass 2 to '
             'the last below 64 KB by default) and documents the known Loup native pitfalls.'),
            ('E35.23', 'Ported memory leak tests', T, 'p2',
             'Loup: tests/leak. '
             'The upstream memory leak tests (repeated appender use, temporary tables created and dropped, '
             'issue #5501) as long runs under tools/leakcheck. '
             'Depends on: E35.22, E24. '
             'Tests: test/memoryleak/test_appender.cpp, test/memoryleak/test_temporary_tables.cpp, '
             'test/memoryleak/test_memory_leaks.py. '
             'Done when: both tests show no RSS growth over 10,000 iterations.'),
            ('E35.24', 'Whole-suite leak run, memory_limit and temporary file cleanup', T, 'p2',
             'Loup: tests/leak. '
             'test/sql in one long-lived process per directory under the session mode, checking RSS returns to '
             'the baseline after each file, that memory_limit holds (peak RSS) on the out-of-core tests, and that '
             'temporary directories are empty after each file. '
             'Depends on: E35.22, E35.7. '
             'Tests: test/sql/outofcore/. '
             'Done when: no directory leaks, memory_limit holds within 10 percent, and no temporary files remain.'),
        ]},
        {"key": 'E35.s6', "title": 'Tracking and release', "items": [
            ('E35.25', 'Nightly scoreboard and per-epic tracking', T, 'p1',
             'Loup: tools/scoreboard. '
             'The E00 scoreboard runs nightly over every configuration and corpus above, maps failures to epics '
             'by test path, and records the performance table and leak results. '
             'Depends on: E00. '
             'Done when: the trend is published and each regression opens a bug with an owner epic.'),
            ('E35.26', 'Release sign-off against the goal', T, 'p1',
             'Loup: docs/release. '
             'Final sweep of every goal criterion on the host and on Helios (E34): suites and configurations, '
             'file compatibility, performance targets, leak checks. '
             'Depends on: E35.s2, E35.s3, E35.s4, E35.s5, E34. '
             'Done when: each criterion has a recorded, reproducible result.'),
        ]},
    ],
}
