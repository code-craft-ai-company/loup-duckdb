"""E20 Table functions, PRAGMAs and system views (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E20', "title": 'E20 Table functions, PRAGMAs and system views',
    "start": '2027-07-19', "end": '2027-12-17',
    "segments": [
        {"key": 'E20.s1', "title": 'Table function framework', "items": [
            ('E20.1', 'Loup design: table function state, in-out functions and parallel scans', T, 'p1',
             'Upstream: src/include/duckdb/function/table_function.hpp. Loup: docs/design/table_functions.md. '
             'How the TableFunction callbacks (bind, bind_replace, init_global, init_local, function, '
             'in_out_function, in_out_function_final, cardinality, statistics, pushdown_complex_filter, '
             'get_partition_data, to_string, dependency, serialize) become Loup function values; ownership of '
             'global and local state across worker threads (E09 scheduler); MaxThreads and the "one row group per '
             'task" protocol; projection and filter pushdown flags; named parameters and varargs; how a system '
             'view walks the catalog without holding locks across chunks. Depends on: E09, E18.1. Done when: '
             'reviewed, and range and duckdb_tables are written on it.'),
            ('E20.2', 'TableFunction objects, replacement scans and partition statistics', F, 'p1',
             'Upstream: src/function/table_function.cpp, src/include/duckdb/function/partition_stats.hpp, '
             'src/include/duckdb/function/replacement_scan.hpp, src/include/duckdb/function/table/list.hpp, '
             'src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp, '
             'src/include/duckdb/function/table/arrow/enum/. Loup: source/function/table_function.loup, '
             'source/function/table/system_functions.loup. TableFunction and TableFunctionSet equality and '
             'overloads, the replacement-scan hook (used by E21 file scans and the Loup-table scan of E27), '
             'PartitionStatistics, and the registration of every system table function in upstream order; the '
             "small arrow enum headers under function/table/arrow are declared here for E27's arrow scan. Depends "
             'on: E18.2, E20.1. Tests: test/sql/function/generic/table_func_varargs.test, '
             'test/sql/table_function/test_table_function.test, test/sql/table_function/lateral_table_function.test. '
             'Done when: those pass unchanged.'),
        ]},
        {"key": 'E20.s2', "title": 'Generator and utility table functions', "items": [
            ('E20.3', 'range and generate_series table functions', F, 'p1',
             'Upstream: src/function/table/range.cpp, src/include/duckdb/function/table/range.hpp. Loup: '
             'source/function/table/range.loup. range (exclusive) and generate_series (inclusive) over BIGINT '
             'with 1-3 arguments and over TIMESTAMP with an INTERVAL step, the in-out (LATERAL) variants for '
             'non-constant arguments, cardinality estimates, zero-step and overflow errors; TIMESTAMPTZ ranges '
             'come from E31. Depends on: E20.1. Tests: test/sql/table_function/test_range_function.test, '
             'test/sql/table_function/range_function_different_iterators.test, '
             'test/sql/table_function/range_function_lateral.test, test/sql/table_function/range_non_foldable.test, '
             'test/sql/table_function/range_timestamp.test, test/sql/table_function/range_timestamp_lateral_empty.test. '
             'Done when: those pass unchanged.'),
            ('E20.4', 'repeat, repeat_row, unnest, summary, query and query_table', F, 'p1',
             'Upstream: src/function/table/repeat.cpp, src/function/table/repeat_row.cpp, src/function/table/unnest.cpp, '
             'src/function/table/summary.cpp, src/include/duckdb/function/table/summary.hpp, '
             'src/function/table/query_function.cpp. Loup: source/function/table/. repeat(value, n), '
             'repeat_row(values..., num_rows=n) and its binder errors, the unnest table function as an in-out '
             'function ("UNNEST requires a single list as input"), summary over a TABLE argument (the demo '
             'table-in-out function used by the tests), query(sql) and query_table(name or list of names, '
             'by_name) as bind_replace into a parsed TableRef. Depends on: E05, E07, E20.1. Tests: '
             'test/sql/table_function/test_repeat_function.test, test/sql/function/generic/test_table_param.test, '
             'test/sql/types/nested/unnest_range_plan.test. Done when: those pass unchanged and '
             'benchmark/micro/list/unnest.benchmark is within 2x of the reference.'),
            ('E20.5', 'glob, read_text and read_blob', F, 'p1',
             'Upstream: src/function/table/glob.cpp, src/function/table/read_file.cpp, '
             'src/function/table/direct_file_reader.cpp, src/include/duckdb/function/table/direct_file_reader.hpp, '
             'src/include/duckdb/function/table/read_file.hpp. Loup: source/function/table/. glob(pattern) through '
             'the E01/E21 file systems (sorted results, no match gives no rows), read_text and read_blob on the '
             'E21 multi-file reader with the filename, content, size and last_modified columns and projection '
             'pushdown, the invalid-UTF-8 error of read_text. Depends on: E01, E21. Tests: '
             'test/sql/table_function/read_text_and_blob.test, test/sql/function/timestamp/test_last_modified.test. '
             'Done when: those pass unchanged.'),
            ('E20.6', 'DESCRIBE, SHOW and SUMMARIZE', F, 'p1',
             'Upstream: none of its own; SHOW/DESCRIBE/SUMMARIZE are parsed by E05 into ShowRef and bound by '
             'E07 into queries over the system views of this epic and the aggregates of E19. Loup: no new '
             'module. Wire the pieces end to end and fix what the tests show: DESCRIBE column order and the '
             'key/default/extra columns, SHOW TABLES / SHOW ALL TABLES, SUMMARIZE statistics columns (min, max, '
             'approx_unique, avg, std, q25, q50, q75, count, null_percentage) with their exact types and '
             'formatting. Depends on: E05, E07, E19, E20.7. Tests: test/sql/show_select. Done when: '
             'test/sql/show_select (10 files) passes unchanged.'),
        ]},
        {"key": 'E20.s3', "title": 'System views (duckdb_* table functions)', "items": [
            ('E20.7', 'duckdb_databases, duckdb_schemas, duckdb_tables, duckdb_views and duckdb_columns', F, 'p1',
             'Upstream: src/function/table/system/duckdb_databases.cpp, src/function/table/system/duckdb_schemas.cpp, '
             'src/function/table/system/duckdb_tables.cpp, src/function/table/system/duckdb_views.cpp, '
             'src/function/table/system/duckdb_columns.cpp. Loup: source/function/table/system/. One row per '
             'catalog entry across every attached database in upstream order, with oids, internal/temporary '
             'flags, sql text (the ToSQL of E06), estimated_size, column_count, has_primary_key, comments and '
             'tags, column defaults and numeric precision/scale columns; these back information_schema and '
             'pg_catalog (E06). Depends on: E06, E13, E20.1. Tests: test/sql/table_function/duckdb_databases.test, '
             'test/sql/table_function/duckdb_schemas.test, test/sql/table_function/duckdb_tables.test, '
             'test/sql/table_function/duckdb_views.test, test/sql/table_function/duckdb_columns.test, '
             'test/sql/table_function/database_oid.test, test/sql/table_function/information_schema.test, '
             'test/sql/table_function/information_schema_types.test, '
             'test/sql/table_function/information_schema_issue12867.test, '
             'test/sql/table_function/test_information_schema_columns.test, test/sql/table_function/sqlite_master.test, '
             'test/sql/table_function/sqlite_master_quotes.test, test/sql/table_function/sqlite_master_connections.test. '
             'Done when: those pass unchanged.'),
            ('E20.8', 'duckdb_sequences, duckdb_indexes, duckdb_constraints and duckdb_dependencies', F, 'p1',
             'Upstream: src/function/table/system/duckdb_sequences.cpp, src/function/table/system/duckdb_indexes.cpp, '
             'src/function/table/system/duckdb_constraints.cpp, src/function/table/system/duckdb_dependencies.cpp. '
             'Loup: source/function/table/system/. Sequence state columns, index sql and expressions, '
             'constraints with their generated names, constraint_index ordering, referenced tables and columns '
             'of foreign keys, and the dependency manager edges (E06). Depends on: E06, E17, E20.1. Tests: '
             'test/sql/table_function/duckdb_sequences.test, test/sql/table_function/duckdb_indexes.test, '
             'test/sql/table_function/duckdb_constraints.test, test/sql/table_function/duckdb_constraints_fk.test, '
             'test/sql/table_function/duckdb_constraints_issue11284.test, '
             'test/sql/table_function/duckdb_constraints_issue12863.test, '
             'test/sql/table_function/information_schema_fkey_constraint_names.test, '
             'test/sql/table_function/duckdb_dependencies.test. Done when: those pass unchanged.'),
            ('E20.9', 'duckdb_functions, duckdb_types and duckdb_keywords', F, 'p1',
             'Upstream: src/function/table/system/duckdb_functions.cpp, src/function/table/system/duckdb_types.cpp, '
             'src/function/table/system/duckdb_keywords.cpp. Loup: source/function/table/system/. One row per '
             'overload of every scalar, aggregate, window, table, pragma and macro function with parameter '
             'names and types, varargs, return type, function_type, description, examples, categories, '
             'stability and macro_definition; built-in and user types with type_size, logical_type and '
             'type_category; keywords with their category from the parser keyword list (E05). Depends on: E05, '
             'E06, E18.4. Tests: test/sql/table_function/duckdb_functions.test_slow, '
             'test/sql/table_function/duckdb_functions_window.test, test/sql/table_function/duckdb_types.test, '
             'test/sql/table_function/duckdb_keywords.test. Done when: those pass unchanged and the full '
             'duckdb_functions() and duckdb_types() outputs equal the reference dump.'),
            ('E20.10', 'Session, settings and resource views', F, 'p1',
             'Upstream: src/function/table/system/duckdb_settings.cpp, src/function/table/system/duckdb_optimizers.cpp, '
             'src/function/table/system/duckdb_extensions.cpp, src/function/table/system/duckdb_prepared_statements.cpp, '
             'src/function/table/system/duckdb_memory.cpp, src/function/table/system/duckdb_temporary_files.cpp, '
             'src/function/table/system/duckdb_external_file_cache.cpp, src/function/table/system/duckdb_connection_count.cpp, '
             'src/function/table/system/duckdb_approx_database_count.cpp. Loup: source/function/table/system/. '
             'duckdb_settings (value, description, input_type, scope, aliases), duckdb_optimizers, '
             'duckdb_extensions (the seven statically linked extensions shown as installed and loaded per D7, '
             'out-of-tree ones as not installed), duckdb_prepared_statements, duckdb_memory (buffer-manager '
             'tags), duckdb_temporary_files, duckdb_external_file_cache, duckdb_connection_count, '
             'duckdb_approx_database_count. Depends on: E13, E24. Tests: test/sql/table_function/duckdb_settings.test, '
             'test/sql/table_function/duckdb_settings_extension.test, test/sql/table_function/duckdb_optimizers.test, '
             'test/sql/table_function/duckdb_extensions.test, test/sql/table_function/duckdb_prepared_statements.test, '
             'test/sql/table_function/duckdb_memory.test_slow, '
             'test/sql/table_function/duckdb_memory_convert_to_persistent.test, '
             'test/sql/function/generic/test_approx_database_count.test. Done when: those pass unchanged.'),
            ('E20.11', 'Secrets, logs and coordinate-system views', F, 'p2',
             'Upstream: src/function/table/system/duckdb_secrets.cpp, src/function/table/system/duckdb_secret_types.cpp, '
             'src/function/table/system/duckdb_which_secret.cpp, src/function/table/system/duckdb_log.cpp, '
             'src/function/table/system/duckdb_log_contexts.cpp, src/function/table/system/duckdb_coordinate_systems.cpp. '
             'Loup: source/function/table/system/. duckdb_secrets with redaction, duckdb_secret_types, '
             'which_secret(path, type), duckdb_logs and duckdb_log_contexts over the E24 log storage, '
             'duckdb_coordinate_systems (the CRS list of the GEOMETRY type). Depends on: E24, E18.57. Tests: '
             'test/sql/secrets, test/sql/logging/logging.test, test/sql/logging/logging_context_ids.test, '
             'test/sql/logging/test_logging_function.test, test/sql/types/geo. Done when: test/sql/secrets and '
             'those logging files pass unchanged.'),
            ('E20.12', 'Variables: SET VARIABLE, getvariable and duckdb_variables', F, 'p2',
             'Upstream: src/function/scalar/generic/getvariable.cpp, src/function/table/system/duckdb_variables.cpp. '
             'Loup: source/function/scalar/generic/getvariable.loup, source/function/table/system/duckdb_variables.loup. '
             'getvariable folded to a constant at bind time (so it works in prepared statements and macros), '
             'NULL for unknown names, duckdb_variables listing name, value and type; SET VARIABLE and RESET '
             'VARIABLE statements come from E07 and E24. Depends on: E07, E24. Tests: test/sql/variables. Done '
             'when: test/sql/variables passes unchanged.'),
        ]},
        {"key": 'E20.s4', "title": 'PRAGMAs', "items": [
            ('E20.13', 'Table and storage inspection: pragma_table_info, pragma_storage_info and friends', F, 'p1',
             'Upstream: src/function/table/system/pragma_table_info.cpp, src/function/table/system/pragma_storage_info.cpp, '
             'src/function/table/system/pragma_metadata_info.cpp, src/function/table/system/pragma_database_size.cpp, '
             'src/function/table/system/pragma_table_sample.cpp. Loup: source/function/table/system/. '
             'pragma_table_info and pragma_show (cid, name, type, notnull, dflt_value, pk), pragma_storage_info '
             '(row group, column, segment, compression, stats text, block ids and offsets as v1.5.6 lays out '
             'storage), pragma_metadata_info, pragma_database_size (block sizes and WAL size), '
             'duckdb_table_sample. Depends on: E13, E14. Tests: test/sql/pragma/test_table_info.test, '
             'test/sql/pragma/test_table_info_many_columns.test_slow, test/sql/pragma/test_storage_info.test, '
             'test/sql/pragma/test_metadata_info.test, test/sql/pragma/test_pragma_database_size.test, '
             'test/sql/pragma/pragma_database_size_readonly.test. Done when: those pass unchanged.'),
            ('E20.14', 'pragma_version, pragma_platform, pragma_collations and pragma_user_agent', F, 'p2',
             'Upstream: src/function/table/version/pragma_version.cpp, src/function/table/system/pragma_collations.cpp, '
             'src/function/table/system/pragma_user_agent.cpp. Loup: source/function/table/version/, '
             'source/function/table/system/. library_version v1.5.6, source_id 069cc9f9b5be and the codename as '
             'the reference prints them, the platform string (linux_amd64 on the host; the Helios value is a '
             'decision for E34), the collation list (built-in, plus ICU from E31), and the duckdb/v1.5.6 user '
             'agent with custom_user_agent appended. Depends on: E24. Tests: test/sql/pragma/test_pragma_version.test, '
             'test/sql/settings/user_agent.test. Done when: those pass unchanged.'),
            ('E20.15', 'PRAGMA statements and pragma functions', F, 'p1',
             'Upstream: src/function/pragma/pragma_functions.cpp, src/function/pragma/pragma_queries.cpp, '
             'src/function/scalar/pragma_functions.cpp, src/function/pragma_function.cpp, '
             'src/include/duckdb/function/pragma_function.hpp, src/include/duckdb/function/pragma/pragma_functions.hpp. '
             'Loup: source/function/pragma/, source/function/pragma_function.loup. PragmaFunction (statement, '
             'call and assignment forms); the statement pragmas (enable/disable_profiling, '
             'enable/disable_verification, verify_external, verify_serializer, verify_parallelism, '
             'enable/disable_object_cache, enable/disable_optimizer, force_checkpoint, progress-bar and '
             'checkpoint-on-shutdown switches) and the query pragmas that rewrite to SQL (table_info, '
             'storage_info, metadata_info, show_tables, show_tables_expanded, show_databases, database_list, '
             'collations, show, version, extension_versions, platform, database_size, functions, '
             'import_database, copy_database, all_profiling_output, user_agent), with the input quoting that '
             'test_pragma_sanitized_inputs checks. Depends on: E05, E07, E24. Tests: '
             'test/sql/pragma/test_various_pragmas.test, test/sql/pragma/test_pragma_parsing.test, '
             'test/sql/pragma/test_pragma_functions.test, test/sql/pragma/test_pragma_database_list.test, '
             'test/sql/pragma/test_pragma_sanitized_inputs.test, test/sql/pragma/test_show_tables.test, '
             'test/sql/pragma/test_show_tables_from.test, test/sql/pragma/test_show_tables_temp_views.test, '
             'test/sql/pragma/test_query_log.test, test/sql/pragma/test_db_invalidation_after_load.test. Done '
             'when: those pass unchanged.'),
        ]},
        {"key": 'E20.s5', "title": 'Tests, sweep and checks', "items": [
            ('E20.16', 'Unit tests for system views and pragmas', T, 'p2',
             'Loup: tests/unit/function/table/. The column names and types of every duckdb_*, pragma_* and '
             'utility table function against a dump from the reference build (including views SQL cannot '
             'easily reach, such as duckdb_external_file_cache and duckdb_log_contexts), range boundary '
             'arithmetic near INT64 limits, and the PRAGMA-to-SQL rewrites as strings. Depends on: E20.2. Done '
             'when: `loup test tests/unit/function/table` passes in CI.'),
            ('E20.17', 'Table function, PRAGMA and SHOW suite sweep', T, 'p1',
             'Tests: test/sql/table_function, test/sql/pragma, test/sql/show_select, test/sql/variables. Done '
             'when: test/sql/table_function (43 files; icu_range_timestamptz.test with E31), test/sql/pragma (49; '
             'the profiling/ subdirectory and the profiling, compression and memory-limit files with E24, E14 '
             'and E01), test/sql/show_select (10) and test/sql/variables (1) pass unchanged.'),
            ('E20.18', 'System view performance and native leak check', T, 'p2',
             'Run duckdb_columns(), duckdb_functions() and pragma_storage_info over a 10,000-table, 100-column '
             'catalog and a 10 GB database, and range(10^9) aggregated, against the reference with tools/bench '
             '(E35); run test/sql/table_function and test/sql/pragma natively under tools/leakcheck (E35). '
             'Depends on: E35. Done when: each timing is within 2x of the reference DuckDB v1.5.6 build, and '
             'zero leaks are reported.'),
        ]},
    ],
}
