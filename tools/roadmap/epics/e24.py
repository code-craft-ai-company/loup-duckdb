"""E24 Client API and session: database, connection, settings, extensions (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E24', "title": 'E24 Client API and session: database, connection, settings, extensions',
    "start": '2027-04-05', "end": '2028-02-25',
    "segments": [
        {"key": 'E24.s1', "title": 'Loup design and the database instance', "items": [
            ('E24.1', 'Design: ownership and lifetimes of instance, connections and contexts', T, 'p1',
             'Upstream: src/include/duckdb/main/database.hpp, src/include/duckdb/main/connection.hpp, '
             'src/include/duckdb/main/client_context.hpp. '
             'Loup: source/main/database.loup, source/main/connection.loup, source/main/client_context.loup. '
             'A design note: upstream ties DuckDB, DatabaseInstance, Connection, ClientContext, results and prepared statements '
             'together with shared_ptr and weak_ptr (a result keeps its context alive; a closed connection '
             'invalidates its pending results; DatabaseInstance destruction waits for connections). Write down '
             'how each of these maps onto Loup ownership (owned, shared, weak handle), the destruction order '
             '(Destroy, CleanupInternal, connection manager removal) and which errors a use-after-close must '
             'raise, so later items do not each invent one. '
             'Depends on: E01, E03. '
             'Done when: the design note is reviewed and the tests/unit/main lifetime tests of E24.37 are '
             'specified from it.'),
            ('E24.2', 'Design: ClientContext threading, locking and interrupts', T, 'p1',
             'Upstream: src/include/duckdb/main/client_context_state.hpp, '
             'src/include/duckdb/main/client_properties.hpp. '
             'Loup: source/main/client_context.loup. '
             'A design note: one query is active per context under the context lock; Interrupt() comes from another thread and is '
             'polled by the executor; pending queries run tasks on the caller thread (ExecuteTask) or wait on the '
             'scheduler (E09). Map context_lock, the atomic interrupted flag and ClientContextState callbacks '
             '(QueryBegin, QueryEnd, TransactionBegin, OnTaskStart, CanRequestRebind) onto the E01 mutexes and '
             'condition variables and on the Loup threading model; decide how virtual ClientContextState '
             'subclasses registered by extensions become Loup interfaces. '
             'Depends on: E01, E09. '
             'Done when: the note is reviewed and E24.37 has a test that interrupts a long query from a second '
             'thread.'),
            ('E24.3', 'DatabaseInstance and DuckDB startup and shutdown', F, 'p1',
             'Upstream: src/main/database.cpp, src/include/duckdb/main/external_dependencies.hpp. '
             'Loup: source/main/database.loup. '
             'Initialize in upstream order: DBConfig defaults and user options, file systems (E01), buffer '
             'manager and pool, scheduler threads, system catalog, main attached database, built-in extensions '
             '(E24.s7), then extension settings that were deferred (LoadExtensionSettings). In-memory versus file '
             'databases, read-only access mode, NumberOfThreads, and the error for opening a file with a '
             'conflicting configuration must match. '
             'Depends on: E01, E06, E13, E09. '
             'Tests: test/sql/settings/access_mode.test, test/sql/attach. '
             'Done when: a database opens, runs a query and closes with no leaked threads, and the listed tests '
             'pass unchanged.'),
            ('E24.4', 'Instance cache, DatabaseManager and attached databases (session side)', F, 'p1',
             'Upstream: src/main/db_instance_cache.cpp, src/main/database_manager.cpp, '
             'src/main/attached_database.cpp, src/main/database_path_and_type.cpp, '
             'src/main/database_file_path_manager.cpp, src/include/duckdb/main/database_file_opener.hpp. '
             'Loup: source/main/db_instance_cache.loup, source/main/database_manager.loup, '
             'source/main/attached_database.loup. '
             'DBInstanceCache returns the same instance for the same path and config and raises the '
             "reference's error for a different config; DatabaseManager owns the default database, USE, the "
             'search path fallback and the guard against attaching one file twice. Storage-side attach and '
             'detach are E13 work; this item is the catalog of attached databases seen by the client. '
             'Depends on: E13, E06. '
             'Tests: test/sql/attach. '
             'Done when: test/sql/attach passes unchanged together with E13.'),
            ('E24.5', 'Connection, ConnectionManager and TableDescription', F, 'p1',
             'Upstream: src/main/connection.cpp, src/main/connection_manager.cpp, '
             'src/main/client_context_wrapper.cpp, src/include/duckdb/main/table_description.hpp, '
             'src/include/duckdb/main/query_parameters.hpp. '
             'Loup: source/main/connection.loup, source/main/connection_manager.loup. '
             'Query, SendQuery, Prepare, PendingQuery, ExtractStatements, BeginTransaction/Commit/Rollback, '
             'SetAutoCommit, TableInfo and GetTableNames; connection ids are assigned in order and are visible '
             'through duckdb_connection_count() and current_connection_id(). '
             'Depends on: E24.s1. '
             'Tests: test/sql/transactions. '
             'Done when: the Loup sqllogictest runner (E00) drives the engine through Connection only.'),
            ('E24.6', 'ClientContext query lifecycle', F, 'p1',
             'Upstream: src/main/client_context.cpp. '
             'Loup: source/main/client_context.loup. '
             'ParseStatements, PreprocessStatements, ExtractPlan, PrepareInternal, PendingQuery and '
             'PendingStatementOrPreparedStatement, auto-commit transactions, ErrorInvalidatesTransaction, '
             'RunFunctionInTransaction, TableInfo/Append for the appender, TryBindRelation for relations, and '
             'the query log (log_query_path). The single file is 1,517 lines and is not split further. '
             'Depends on: E05, E07, E08, E09, E15. '
             'Tests: test/sql/transactions, test/sql/error. '
             'Done when: every statement kind reaches execution through it and test/sql/transactions passes '
             'unchanged.'),
            ('E24.7', 'Client data, client config and file opener', F, 'p1',
             'Upstream: src/main/client_data.cpp, src/main/client_config.cpp, '
             'src/main/client_context_file_opener.cpp. '
             'Loup: source/main/client_data.loup, source/main/client_config.loup. '
             'Per-connection state: temporary catalog, prepared statement map, random engine, file opener, '
             'HTTP state, query profiler, ClientConfig (session settings, user variables of SET VARIABLE). '
             'The file opener gives file systems access to settings and secrets for the current context. '
             'Depends on: E24.s1, E01. '
             'Tests: test/sql/variables, test/sql/settings/connection_local_settings.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.8', 'Error manager, database validity and verification hooks', F, 'p2',
             'Upstream: src/main/error_manager.cpp, src/main/valid_checker.cpp, src/main/client_verify.cpp. '
             'Loup: source/main/error_manager.loup, source/main/valid_checker.loup, '
             'source/main/client_verify.loup. '
             'ErrorManager message templates (overridable), ValidChecker invalidating a database after a fatal '
             'error ("FATAL Error: Failed: database has been invalidated"), the '
             'current_transaction_invalidation_policy and disable_database_invalidation settings, and '
             'VerifyQuery, which re-runs a statement through the E35 verifiers (copy, deserialize, unoptimized, '
             'prepared) when query_verification is on. '
             'Depends on: E35, E02. '
             'Tests: test/sql/error. '
             'Done when: test/sql/error passes unchanged and the verifier runs from PRAGMA enable_verification.'),
        ]},
        {"key": 'E24.s2', "title": 'Results and prepared statements', "items": [
            ('E24.9', 'QueryResult and MaterializedQueryResult', F, 'p1',
             'Upstream: src/main/query_result.cpp, src/main/materialized_query_result.cpp, '
             'src/main/chunk_scan_state.cpp, src/main/chunk_scan_state/query_result.cpp, '
             'src/main/chunk_scan_state/batched_data_collection.cpp. '
             'Loup: source/main/query_result.loup, source/main/materialized_query_result.loup. '
             'Results over a ColumnDataCollection (E04); error results carry ErrorData; ToString and Print '
             'formats, GetValue, Fetch and the chunk scan state used by Arrow export (E27). Results are '
             'exposed as Loup runtime tables where ask A1 allows (D6). '
             'Depends on: E04, E03. '
             'Done when: the result tests of E24.37 pass and the runner reads every value through this API.'),
            ('E24.10', 'Streaming and pending results, buffered data, result set manager', F, 'p1',
             'Upstream: src/main/stream_query_result.cpp, src/main/pending_query_result.cpp, '
             'src/main/buffered_data/buffered_data.cpp, src/main/buffered_data/simple_buffered_data.cpp, '
             'src/main/buffered_data/batched_buffered_data.cpp, src/main/result_set_manager.cpp. '
             'Loup: source/main/stream_query_result.loup, source/main/pending_query_result.loup, '
             'source/main/buffered_data/. '
             'Pending queries execute task by task (ExecuteTask, PENDING_RESULT_READY/BLOCKED/NOT_READY); '
             'streaming results buffer up to streaming_buffer_size, batched buffered data keeps insertion order '
             'across batch indexes, and a new query on the context closes the open stream. '
             'Depends on: E09, E24.s1. '
             'Done when: the streaming and pending tests of E24.37 (test/api/test_pending_query.cpp, '
             'test/api/test_results.cpp equivalents) pass.'),
            ('E24.11', 'Prepared statements', F, 'p1',
             'Upstream: src/main/prepared_statement.cpp, src/main/prepared_statement_data.cpp. '
             'Loup: source/main/prepared_statement.loup, source/main/prepared_statement_data.loup. '
             'Positional ($1, ?) and named parameters, parameter type inference, rebind when the catalog '
             'version or a setting changes (RequireRebind), the reference errors for missing or extra '
             'parameters, and PREPARE/EXECUTE/DEALLOCATE through ClientData. '
             'Depends on: E07, E24.6. '
             'Tests: test/sql/prepared. '
             'Done when: test/sql/prepared (36) passes unchanged.'),
        ]},
        {"key": 'E24.s3', "title": 'Configuration and settings', "items": [
            ('E24.12', 'Generated settings table and declarations (generated)', T, 'p1',
             'Upstream: src/main/settings/autogenerated_settings.cpp, src/main/settings/settings.cpp, '
             'src/include/duckdb/main/setting_info.hpp, src/common/settings.json. Loup: '
             'source/main/settings/settings.loup, source/main/settings/autogenerated_settings.loup. Generated '
             'by the E00 generator from src/common/settings.json (146 settings: name, type, scope, '
             'description, aliases, custom_implementation flags) the way scripts/generate_settings.py emits '
             'settings.hpp and autogenerated_settings.cpp; the generator must keep the option order, which '
             'duckdb_settings() exposes. Depends on: E00. Done when: the generated Loup matches the 146 '
             'entries of settings.json and duckdb_settings() lists the same names, types, scopes and '
             'descriptions as the reference.'),
            ('E24.13', 'DBConfig, option registry and user settings', F, 'p1',
             'Upstream: src/main/config.cpp, src/main/user_settings.cpp. '
             'Loup: source/main/config.loup, source/main/user_settings.loup. '
             'Option lookup by name and alias, SetOption/ResetOption for GLOBAL and SESSION/LOCAL scope, '
             'extension options, memory limit parsing (percentages, units, SLURM and cgroup limits through '
             'E01), default temp directory, CanAccessFile with allowed paths and directories, '
             'SerializationOptions from storage versions, and the user agent string. '
             'Depends on: E24.12, E01. '
             'Tests: test/sql/settings/setting_alias.test, test/sql/settings/setting_exhaustive.test, '
             'test/sql/settings/reset. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.14', 'Settings group: memory, threads, temp files and storage', F, 'p1',
             'Upstream: src/main/settings/custom_settings.cpp. '
             'Loup: source/main/settings/custom_settings.loup. '
             'The custom implementations for max_memory, threads, external_threads, allocator_* thresholds, '
             'block_allocator_memory, temp_directory, max_temp_directory_size, temp_file_encryption, '
             'default_block_size, checkpoint_threshold, storage_compatibility_version, '
             'disabled_compression_methods, force_compression, streaming_buffer_size, '
             'write_buffer_row_group_memory_limit, force_variant_shredding and the variant encoding flag. '
             'custom_settings.cpp is one 1,736-line file split by setting across E24.14-E24.17; the size tool '
             'counts it whole for one of them. '
             'Depends on: E24.13, E13, E01. '
             'Tests: test/sql/settings/setting_threads.test, test/sql/settings/block_allocator_memory.test. '
             'Done when: the listed tests pass unchanged and SET/RESET of each setting in the group gives the '
             "reference's value and errors."),
            ('E24.15', 'Settings group: security, access and paths', F, 'p1',
             'Upstream: src/main/settings/custom_settings.cpp. '
             'Loup: source/main/settings/custom_settings.loup. '
             'access_mode, enable_external_access, allowed_configs, allowed_directories, allowed_paths, '
             'disabled_filesystems, lock_configuration, home_directory, extension_directory and '
             'extension_directories, allow_unsigned_extensions, allow_community_extensions, '
             'allow_persistent_secrets, allow_unredacted_secrets, default_secret_storage, secret_directory, '
             'force_mbedtls_unsafe, disable_database_invalidation and current_transaction_invalidation_policy; '
             'settings that may only be changed before startup or while external access is on raise the '
             "reference's errors. "
             'Depends on: E24.13, E01. '
             'Tests: test/sql/settings/allowed_configs.test, test/sql/settings/allowed_configs_extensions.test, '
             'test/sql/settings/allowed_directories.test, test/sql/settings/allowed_paths.test, '
             'test/sql/settings/lock_configuration_schema.test, test/sql/settings/test_lock_configuration.test, '
             'test/sql/settings/test_disabled_file_systems.test, '
             'test/sql/settings/test_disabled_local_filesystem_metadata.test, '
             'test/sql/settings/test_disabled_local_filesystem_secrets.test, '
             'test/sql/settings/test_external_access_metadata.test, '
             'test/sql/settings/test_external_access_secrets.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.16', 'Settings group: profiling, progress bar and logging', F, 'p1',
             'Upstream: src/main/settings/custom_settings.cpp. '
             'Loup: source/main/settings/custom_settings.loup. '
             'enable_profiling, profiling_mode, profiling_coverage, profile_output, custom_profiling_settings '
             '(JSON metric selection), enable_progress_bar, enable_progress_bar_print, progress_bar_time, '
             'enable_logging, logging_mode, logging_level, logging_storage, enabled_log_types, '
             'disabled_log_types, enable_http_logging, http_logging_output, log_query_path and '
             'warnings_as_errors; logging settings reconfigure the LogManager (E24.21) live. '
             'Depends on: E24.13, E24.s5. '
             'Tests: test/sql/settings/setting_profiling_mode.test, test/sql/pragma/profiling. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.17', 'Settings group: query behaviour and session', F, 'p1',
             'Upstream: src/main/settings/custom_settings.cpp. '
             'Loup: source/main/settings/custom_settings.loup. '
             'schema and search_path (validated against the catalog), default_collation, default_order, '
             'default_null_order, disabled_optimizers, ordered_aggregate_threshold, perfect_ht_threshold, '
             'index_scan_percentage, custom_user_agent, duckdb_api, http_proxy, vacuum_rebuild_indexes and '
             'enable_external_file_cache; the generated (non-custom) settings of E24.12 are checked here for '
             'their value ranges and enum spellings. '
             'Depends on: E24.13, E06, E08. '
             'Tests: test/sql/settings/setting_order.test, test/sql/settings/setting_null_order.test, '
             'test/sql/settings/default_null_order_extended.test, test/sql/settings/setting_collation.test, '
             'test/sql/settings/set_schema_temp_main.test, test/sql/settings/drop_set_schema.test, '
             'test/sql/settings/setting_disabled_optimizer.test, test/sql/settings/user_agent.test, '
             'test/sql/settings/enable_caching_operators.test_slow, '
             'test/sql/settings/integer_division_setting.test, test/sql/settings/errors_as_json.test, '
             'test/sql/settings/setting_preserve_identifier_case.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.18', 'test/sql/settings passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'Sweep of all 32 files (several are measured by other epics: optimizer, ICU, collations, '
             'identifier case); every setting of duckdb_settings() has the reference default and description. '
             'Depends on: E24.s3, E31. '
             'Tests: test/sql/settings. '
             'Done when: test/sql/settings (32) passes unchanged.'),
        ]},
        {"key": 'E24.s4', "title": 'Profiler', "items": [
            ('E24.19', 'Query profiler and EXPLAIN ANALYZE rendering', F, 'p2',
             'Upstream: src/main/query_profiler.cpp, src/include/duckdb/main/profiling_node.hpp. '
             'Loup: source/main/query_profiler.loup. '
             'Operator timing and cardinality per pipeline thread (merged at the end), phase timings of the '
             'optimizer, the profiling tree, output as query_tree, json, html and graphviz through the tree '
             'renderers (E02), writing to profile_output, and EXPLAIN ANALYZE output identical apart from timings. '
             'Depends on: E09, E02. '
             'Tests: test/sql/explain, test/sql/pragma/profiling. '
             'Done when: the listed tests pass unchanged and JSON output parses with the same keys as the '
             'reference.'),
            ('E24.20', 'Profiling metrics, info and enable_profiling functions', F, 'p2',
             'Upstream: src/main/profiling_info.cpp, src/main/profiling_utils.cpp, '
             'src/function/table/system/enable_profiling.cpp. Loup: source/main/profiling_info.loup, '
             'source/main/profiling_utils.loup. MetricType enum and groups generated by E00 from '
             'metric_type.json; default, all and custom metric sets, metric aggregation from operators to the '
             'root, and the enable_profiling/disable_profiling table functions with their options. Depends on: '
             'E00, E24.19, E02. Tests: test/sql/detailed_profiler, test/sql/pragma/test_enable_profile.test. '
             'Done when: test/sql/detailed_profiler (3) passes unchanged.'),
        ]},
        {"key": 'E24.s5', "title": 'Logging', "items": [
            ('E24.21', 'Logger, log manager and log types', F, 'p2',
             'Upstream: src/logging/logger.cpp, src/logging/logging.cpp, src/logging/log_manager.cpp, '
             'src/logging/log_types.cpp, src/include/duckdb/logging/log_type.hpp, '
             'src/include/duckdb/logging/file_system_logger.hpp. '
             'Loup: source/logging/logger.loup, source/logging/log_manager.loup, source/logging/log_types.loup. '
             'Global, database, connection and thread-local loggers with contexts; log levels; the structured '
             'log types (QueryLog, FileSystem, HTTP, PhysicalOperator, Metrics, Checkpoint) with their STRUCT '
             'schemas; the disabled path must cost almost nothing (one flag check). '
             'Depends on: E24.s1, E03. '
             'Tests: test/sql/logging/logging_types.test, test/sql/logging/logging_context_ids.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.22', 'Log storages and logging table functions', F, 'p2',
             'Upstream: src/logging/log_storage.cpp, src/function/table/system/logging_utils.cpp. '
             'Loup: source/logging/log_storage.loup. '
             'In-memory, stdout, file and CSV storages with buffering and buffer size, truncation, scan state '
             'for duckdb_logs and duckdb_log_contexts (E20), and the CSV storage which writes and reads through '
             'the E21 CSV writer and reader options. '
             'Depends on: E24.21, E21, E20. '
             'Tests: test/sql/logging/logging_csv.test, test/sql/logging/logging_buffer_size.test, '
             'test/sql/logging/logging_file_persistence.test, test/sql/logging/enable_logging_file_no_path.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.23', 'test/sql/logging passes unchanged', T, 'p2',
             'Loup: tests/harness. '
             'Sweep of all 15 files, including file system logging during ATTACH and the deadlock regression; '
             'http_log_timing skips like the reference without httpfs. '
             'Depends on: E24.s5, E24.s6. '
             'Tests: test/sql/logging, test/logging/warnings_as_errors.test. '
             'Done when: test/sql/logging (15) and test/logging/warnings_as_errors.test pass unchanged.'),
            ('E24.24', 'Logging overhead within the reference', T, 'p3',
             'Loup: tools/bench. '
             'Run the logger micro-benchmarks against the reference build. '
             'Depends on: E35, E24.s5. '
             'Tests: benchmark/micro/logger. '
             'Done when: every benchmark in benchmark/micro/logger is within 2x of reference DuckDB v1.5.6, and '
             'logging_disabled_* within 1.1x of logging_disabled_reference.'),
        ]},
        {"key": 'E24.s6', "title": 'Secrets and HTTP', "items": [
            ('E24.25', 'Secrets, secret types and secret storages', F, 'p2',
             'Upstream: src/main/secret/secret.cpp, src/main/secret/secret_storage.cpp, '
             'src/main/secret/default_secrets.cpp. '
             'Loup: source/main/secret/secret.loup, source/main/secret/secret_storage.loup, '
             'source/main/secret/default_secrets.loup. '
             'KeyValueSecret with redaction, scope matching (longest prefix wins, tie by storage order), '
             'temporary and local_file storages; persistent secrets are .duckdb_secret files written with the '
             'BinarySerializer (E02) and must be byte-compatible with the reference in both directions, with '
             'the same file permissions. '
             'Depends on: E02, E01. '
             'Tests: test/sql/secrets/create_secret_persistence_no_client_context.test. '
             'Done when: a secret persisted by the reference loads here and the reverse.'),
            ('E24.26', 'SecretManager and CREATE/DROP SECRET', F, 'p2',
             'Upstream: src/main/secret/secret_manager.cpp, '
             'src/execution/operator/helper/physical_create_secret.cpp. '
             'Loup: source/main/secret/secret_manager.loup. '
             'Secret type and provider registration, CREATE [PERSISTENT] SECRET with expression options, '
             'DROP SECRET, which_secret() lookup, persistent-secret settings that lock after first use, and '
             'autoload errors for types of out-of-scope extensions (s3, http, hf), which must read like the '
             "reference's when the extension is unavailable. "
             'Depends on: E24.25, E24.s7, E07. '
             'Tests: test/sql/secrets. '
             'Done when: test/sql/secrets (6) passes unchanged, with the reference skips for httpfs.'),
            ('E24.27', 'HTTP util interface; httplib dropped', F, 'p3',
             'Upstream: src/main/http/http_util.cpp, third_party/httplib. '
             'Loup: source/main/http/http_util.loup. '
             'Port HTTPUtil, HTTPHeaders, HTTPParams, request info types, proxy parsing, retry policy and the '
             'HTTP log type hook as an interface. third_party/httplib is dropped: there is no HTTP client in '
             'scope (D1, D2), so the default HTTPUtil raises the error the reference gives for http(s) paths '
             'without httpfs; a Loup runtime HTTP client can be plugged in later behind the interface. '
             'Depends on: E24.s5. '
             'Tests: test/sql/settings/user_agent.test, test/sql/logging/http_log_timing.test. '
             'Done when: the listed tests pass or skip exactly as in the reference build without httpfs.'),
        ]},
        {"key": 'E24.s7', "title": 'Statically linked extensions', "items": [
            ('E24.28', 'Extension entries and static loader (generated data tables)', T, 'p1',
             'Upstream: src/include/duckdb/main/extension_entries.hpp, '
             'src/include/duckdb/main/extension/generated_extension_loader.hpp, '
             'extension/loader/dummy_static_extension_loader.cpp. Loup: '
             'source/main/extension/extension_entries.loup, source/main/extension/static_loader.loup. '
             'extension_entries.hpp is a 1,323-line generated table (function, setting, secret type, copy '
             'function and file prefix to extension name); convert it with a small E00-style generator rather '
             'than by hand, and keep entries for out-of-scope extensions so autoload errors name them. The '
             'static loader lists the seven built-in extensions (D1, D7). Depends on: E00. Done when: the '
             'generated table has the same entries as the header and the static loader registers exactly '
             'core_functions, json, parquet, icu, tpch, tpcds and autocomplete.'),
            ('E24.29', 'Extension manager, loader and callbacks', F, 'p1',
             'Upstream: src/main/extension_manager.cpp, src/main/extension.cpp, '
             'src/main/extension/extension_loader.cpp, src/main/extension/extension_alias.cpp, '
             'src/main/extension_callback_manager.cpp, src/main/extension_install_info.cpp, '
             'src/include/duckdb/main/extension_util.hpp. '
             'Loup: source/main/extension_manager.loup, source/main/extension/extension_loader.loup. '
             'ExtensionLoader registers functions, types, casts, settings and secret types into the system '
             'catalog; the loaded-extension list with install info feeds duckdb_extensions(); aliases '
             '(postgres for postgres_scanner, etc.); callbacks for loaded extensions and new connections. '
             'Depends on: E06, E24.28. '
             'Tests: test/extension/duckdb_extensions.test, test/extension/load_test_alias.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.30', 'Autoloading and extension hints', F, 'p1',
             'Upstream: src/main/extension/extension_helper.cpp. '
             'Loup: source/main/extension/extension_helper.loup. '
             'autoload_known_extensions and autoinstall_known_extensions: a missing function, type, setting, '
             'copy format or file prefix triggers the static load of a built-in, and for an out-of-scope '
             'extension yields the reference error with its install hint ("Please try installing and loading '
             'the X extension"). Default extension list and UpdateExtensions results. '
             'Depends on: E24.28, E24.29. '
             'Tests: test/extension/autoloading_copy_function.test, '
             'test/extension/autoloading_copy_function_target.test, test/extension/autoloading_encodings.test, '
             'test/extension/autoloading_types.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E24.31', 'LOAD, INSTALL and UPDATE EXTENSIONS without a loader (D7)', F, 'p1',
             'Upstream: src/main/extension/extension_load.cpp, src/main/extension/extension_install.cpp, '
             'src/execution/operator/helper/physical_update_extensions.cpp, third_party/snowball. '
             'Loup: source/main/extension/extension_load.loup, source/main/extension/extension_install.loup. '
             'LOAD and INSTALL of a built-in succeed as no-ops, as in a static reference build; LOAD of a path '
             'or unknown name and INSTALL from a repository fail with the reference messages (extension '
             'directory paths, version tags and metadata parsing are kept, the dlopen and download are not). '
             'Signature checking needs RSA (E33) only once a loader exists. third_party/snowball is dropped: '
             'only the out-of-scope fts extension uses it. '
             'Depends on: E24.29, E01. '
             'Tests: test/extension/load_extension.test, test/extension/load_error.test, '
             'test/extension/install_extension.test, test/extension/update_extensions.test, '
             'test/extension/wrong_function_type.test. '
             'Done when: the listed tests pass or skip exactly as in a static reference build.'),
            ('E24.40', 'Reference extension in Loup: how to extend loup-duckdb', F, 'p2',
             'Upstream: test/extension/loadable_extension_demo.cpp, '
             'test/extension/loadable_extension_optimizer_demo.cpp, extension/demo_capi, extension/README.md. '
             'Loup: examples/extension-demo/ (its own Loup package that imports loup-duckdb), '
             'docs/extending.md. '
             'New: the worked example for anyone extending loup-duckdb, as upstream\'s demo extensions and '
             'extension template are for DuckDB in C++, written only in Loup (D12) and linked statically (D7). '
             'It ports what the upstream demos show, through E24.29\'s ExtensionLoader: a scalar function '
             '(add_point, the point type and its alias), a table function, a type with modifiers and its cast '
             '(BoundedType), an extension setting, a parser extension and parser override (QUACK), an optimizer '
             'extension, and the add_numbers function of demo_capi; plus the entry point, how a host program '
             'links it in, and how to test it with sqllogictest files and `require`. The guide walks through '
             'it step by step. '
             'Depends on: E24.29, E24.36, E05 (parser extensions), E08 (optimizer extensions). '
             'Tests: test/extension/test_alias_point.test, test/extension/test_custom_type_modifier.test_slow, '
             'test/extension/test_custom_type_modifier_cast.test, test/extension/loadable_parser_override.test, '
             'test/extension/test_loadable_optimizer.test, test/extension/consistent_semicolon_extension_parse.test, '
             'test/extension/reset_global_extension_option.test, test/extension/test_tags.test. '
             'Done when: the example builds with the pinned toolchain, the listed tests pass with the demo linked '
             'in (their LOAD of a .duckdb_extension path replaced by the static link, in copies under '
             'examples/extension-demo/test), and the guide has been followed from scratch by someone who did not '
             'write it.'),
            ('E24.41', 'Embedding examples in Loup', F, 'p2',
             'Upstream: examples/embedded-c, examples/embedded-c++, examples/standalone-window. '
             'Loup: examples/embedded/, examples/standalone-window/. '
             'New: the Loup counterparts of upstream\'s examples: open a database, connect, create, insert and '
             'query (embedded-c and embedded-c++ are one Loup example), and a standalone program that uses '
             'window functions; each a few dozen lines on the E24.36 API, built with `loup build` alone. '
             'Depends on: E24.36. '
             'Done when: both build natively and print the same output as the upstream examples built against '
             'the reference.'),
            ('E24.32', 'test/sql/extensions and test/extension pass unchanged', T, 'p2',
             'Loup: tests/harness. '
             'Sweep; files that need sqlite_scanner or httpfs skip as in the reference runner; files that LOAD '
             'the demo extensions by path cannot load a .duckdb_extension (D7) and are run instead on the Loup '
             'demo (E24.40). '
             'Depends on: E24.s7. '
             'Tests: test/sql/extensions, test/extension. '
             'Done when: test/sql/extensions (7) and every .test in test/extension pass or skip as in the '
             'reference.'),
        ]},
        {"key": 'E24.s8', "title": 'Appender, Relation API and the Loup API', "items": [
            ('E24.33', 'Appender', F, 'p1',
             'Upstream: src/main/appender.cpp. '
             'Loup: source/main/appender.loup. '
             'BaseAppender, Appender (direct table append through ClientContext::Append), InternalAppender and '
             'QueryAppender (appends into a temporary table then runs a query); typed Append for every '
             'physical type with implicit casts, AppendDefault with default expressions, AddColumn/ClearColumns '
             'for column subsets, flush at chunk capacity and at flush_count, and the exact error texts. '
             'Depends on: E24.6, E16. '
             'Tests: test/appender, test/sql/append. '
             'Done when: the test/appender cases are ported into tests/unit/main (E24.37) and pass.'),
            ('E24.34', 'Relation API: base, sources and query relations', F, 'p2',
             'Upstream: src/main/relation.cpp, src/main/relation/query_relation.cpp, '
             'src/main/relation/table_relation.cpp, src/main/relation/view_relation.cpp, '
             'src/main/relation/value_relation.cpp, src/main/relation/materialized_relation.cpp, '
             'src/main/relation/table_function_relation.cpp, src/main/relation/subquery_relation.cpp, '
             'src/main/relation/delim_get_relation.cpp, src/main/relation/read_csv_relation.cpp, '
             'src/main/relation/read_json_relation.cpp. '
             'Loup: source/main/relation.loup, source/main/relation/. '
             'Relations build a QueryNode or TableRef lazily, bind through ClientContext::TryBindRelation, and '
             'print with ToString; read_csv relations sniff at construction like the reference. '
             'Depends on: E07, E24.6, E21. '
             'Done when: the relation tests from test/api/test_relation_api.cpp ported in E24.37 pass for these '
             'kinds.'),
            ('E24.35', 'Relation API: operators, DML and writers', F, 'p2',
             'Upstream: src/main/relation/projection_relation.cpp, src/main/relation/filter_relation.cpp, '
             'src/main/relation/aggregate_relation.cpp, src/main/relation/join_relation.cpp, '
             'src/main/relation/cross_product_relation.cpp, src/main/relation/setop_relation.cpp, '
             'src/main/relation/order_relation.cpp, src/main/relation/limit_relation.cpp, '
             'src/main/relation/distinct_relation.cpp, src/main/relation/explain_relation.cpp, '
             'src/main/relation/create_table_relation.cpp, src/main/relation/create_view_relation.cpp, '
             'src/main/relation/insert_relation.cpp, src/main/relation/update_relation.cpp, '
             'src/main/relation/delete_relation.cpp, src/main/relation/write_csv_relation.cpp, '
             'src/main/relation/write_parquet_relation.cpp. '
             'Loup: source/main/relation/. '
             'Each relation kind with its alias rules and the query it generates. '
             'Depends on: E24.34, E21, E23. '
             'Done when: test/api/test_relation_api.cpp and test/api/test_tpch_with_relations.cpp, ported in '
             'E24.37, pass.'),
            ('E24.36', 'Loup embedding API and scalar UDFs', F, 'p1',
             'Upstream: src/function/udf_function.cpp. '
             'Loup: source/main/api.loup. '
             'New: an idiomatic Loup API (open database with a config, connect, query, prepared statements with '
             'typed binding, streaming and materialized results as runtime tables (ask A1), appender, '
             'relations, scalar and aggregate UDFs written in Loup) over E24.s1-E24.s2. Used by the runner, '
             'the shell (E25) and E27. '
             'Depends on: E24.s1, E24.s2. '
             'Tests: test/sql/udf_function, test/api/udf_function. '
             'Done when: documented with examples that run in CI and the test/api/udf_function cases ported to '
             'tests/unit/main pass.'),
        ]},
        {"key": 'E24.s9', "title": 'Unit tests, performance and leaks', "items": [
            ('E24.37', 'tests/unit/main: C++ API tests ported to Loup', T, 'p1',
             'Loup: tests/unit/main. '
             'Port the test/api C++ tests (34 top-level files: connection, results, pending query, prepared '
             'API, config, instance cache, threads, interrupts, read-only, relation API, object cache, '
             'progress bar, table info, lifecycle hooks), test/appender (6), test/logging/test_logging.cpp and '
             'test/secrets (2) onto the Loup API of E24.36, plus the lifetime and interrupt tests specified in '
             'E24.1 and E24.2. C API and ADBC tests stay with E27. '
             'Depends on: E24.36, E35. '
             'Tests: test/api/test_api.cpp, test/api/test_results.cpp, test/api/test_pending_query.cpp, '
             'test/api/test_prepared_api.cpp, test/api/test_config.cpp, test/api/test_instance_cache.cpp, '
             'test/api/test_threads.cpp, test/api/test_relation_api.cpp, test/appender, '
             'test/logging/test_logging.cpp, test/secrets. '
             'Done when: every ported case passes under the Loup test runner, and each case not ported is '
             'listed with the reason (C++-only API).'),
            ('E24.38', 'Appender and prepared insert performance', T, 'p2',
             'Loup: tools/bench. '
             'Port the append micro-benchmarks (INSERT, prepared INSERT, Appender, with and without primary '
             'key, in memory and on disk) and the result-collection benchmarks. '
             'Depends on: E35, E24.33, E24.11. '
             'Tests: benchmark/micro/append.cpp, benchmark/micro/append_mix.cpp, benchmark/micro/result_collection. '
             'Done when: each is within 2x of reference DuckDB v1.5.6 on the same machine and thread count.'),
            ('E24.39', 'Native leak check of long-running sessions', T, 'p2',
             'Loup: tools/leakcheck. '
             'Under tools/leakcheck (E35): open and close 10,000 connections, prepare and drop statements, '
             'abandon streaming results mid-way, interrupt queries, append 10M rows through the appender, and '
             'reopen a database 1,000 times from the instance cache. '
             'Depends on: E35, E24.s8. '
             'Done when: zero leaked bytes and no growth of resident memory across iterations.'),
        ]},
    ],
}
