# Upstream's C++ tests

Where each C++ test file of DuckDB v1.5.6 (`test/**/*.cpp`) is checked here (roadmap E35.11, E35.12, E35.13). Paths on
the left are below `third_party/duckdb-1.5.6/test`, paths on the right below `tests/unit` unless they say otherwise.

The tests of the C interface and of ADBC (`api/capi`, `api/adbc`) are compiled unchanged against `libduckdb.so`
([design/c-abi.md](design/c-abi.md)). The files of `sqlite`, `unittest.cpp` and `helpers` are the test runner, which
is `tests/harness` here.

## Ported

| Upstream | Here |
|---|---|
| `api/test_api`, `test_data_table_scan_without_row_groups`, `test_get_table_names`, `test_plan_serialization`, `test_progress_bar`, `test_query_profiler`, `test_read_only`, `test_reset`, `test_results`, `test_table_info` | `main/api_test` |
| `api/test_prepared_api`, `test_pending_query`, `test_pending_with_parameters` | `main/client_api_test` |
| `api/serialized_plans/test_plan_serialization_bwc` | `main/serialized_plans_test` |
| `api/test_appender_api`, `appender/test_appender_transactions`, `test_nested_appender`, `test_appender_abort` | `main/appender_api_test` |
| `appender/test_appender`, `test_appender_query`, `memoryleak/test_appender` | `main/appender_test` |
| `api/udf_function/*`, `sql/udf_function/test_aggregate_udf` | `main/udf_test` |
| `api/test_relation_api` | `main/relation_test` |
| `api/test_tpch_with_relations`, `test_tpch_with_streaming` | `main/tpch_api_test` |
| `api/test_config`, `test_dbdir` | `main/db_config_test` |
| `api/test_instance_cache` | `main/db_instance_cache_test` |
| `api/test_lifecycle_hooks` | `main/client_context_state_test` |
| `api/test_storage_extension_alias` | `main/extension_test` |
| `api/test_bignum`, `test_uuid` | `types/uuid_bignum_test` |
| `api/test_block_allocator_tls` | `storage/block_allocator_test` |
| `api/test_buffer_pool_eviction`, `sql/storage/test_buffer_manager` | `storage/buffer_manager_test`, `object_eviction_test`, `memory_limit_test` |
| `api/test_object_cache`, `common/test_lru_cache` | `storage/object_cache_test` |
| `arrow/*` | `arrow/arrow_roundtrip_test` |
| `catalog/test_catalog_version`, `optimizer/union_alls`, `sql/filter/filter_cache`, `sql/pivot/multi_statement_parsing` | `main/multi_statement_test` |
| `common/test_cast`, `test_numeric_cast` | `common/cast_test` |
| `common/test_string_util`, `test_checksum`, `sql/storage/test_checksum` | `common/string_util_test`, `storage/reopened_databases_test` |
| `common/test_strftime`, `test_utf`, `sql/index/test_art_keys` | `index/art_key_test` |
| `common/test_file_system` | `common/file_system_test`, `common/path_test` |
| `common/test_hyperlog` | `common/hyperloglog_test` |
| `common/test_parse_expression` | `parser/expression_list_test` |
| `common/test_parse_logical_type` | `main/logical_type_text_test` |
| `common/test_value_to_sql_string` | `main/sql_string_test` |
| `common/test_temporary_memory_manager` | `storage/temporary_memory_manager_test` |
| `common/test_external_file_cache`, `test_caching_file_system_wrapper` | `storage/external_file_cache_test` |
| `common/test_storage_fuzz` | `storage/storage_fuzz_test` |
| `extension/loadable_extension_demo` | `tests/harness/extensions/loadable_extension_demo.loup`, run by upstream's own `test/extension/*.test` |
| `logging/test_logging` | `logging/program_logs_test` |
| `mbedtls/test_mbedtls` | `lib/rsa_test` |
| `optimizer/filter_pushdown_alias`, `sql/function/table/*` | `function/own_table_functions_test` |
| `persistence/test_persistence`, `test_file_matches_wal`, `test_sequence_crash`, `sql/storage/*`, `sql/storage/catalog/*` | `storage/reopened_databases_test` |
| `secrets/*` | `main/secret_storage_test` |
| `serialize/serialization_test` | `common/serialization_test` |
| `sql/index/test_art_index` | `index/index_queries_test` |

## Checked another way

| Upstream | How |
|---|---|
| `sql/parallelism/interquery/concurrent_attach_detach`, `test_concurrent_prepared`, `appender/test_concurrent_append`, the first test of `api/test_threads` | A program with the same threads, statements and appenders on the C interface, with our library and with the reference's: 40 threads that attach, create, append, merge, look up, checkpoint and detach ten databases a hundred times each; afterwards every table has the rows that were put into it. In Loup these tests wait for threads that share objects (ask A14). |
| The other tests of `api/test_threads` | `tests/regress/test/settings/external_threads.test`. The number of threads at the start differs until A14. |
| `parallel_csv/test_parallel_csv` | Each of the 991 CSV files below `data/csv` up to 3 MB, plain and compressed with gzip, read by both programs with a buffer 3 to 7 bytes larger than its longest line and with the usual one: the same rows or the same error for all of them. |
| `persistence/test_locking` | Two processes on one file, reading or writing, with both programs: the same outcome and message. |
| `ossfuzz/test_ossfuzz`, `parse_fuzz_test` | `tools/fuzz` runs the files of `test/ossfuzz/cases` and changed copies of them, and compares with the reference. |
| `memoryleak/test_temporary_tables` | `tools/leakcheck`. |
| `api/test_extension_setting_autoload` | Without the folder of extensions that it needs, the settings are refused with upstream's message; `main/db_config_test` has more names. |

## Not applicable

| Upstream | Why |
|---|---|
| `encryption/test_encryption_key_wiping` | The class with the cache of keys does not exist here: who needs a key holds the object. `EncryptionKey` overwrites its bytes at its end, `deriveKey` those that it worked on. The user's text itself is a Loup string, which cannot be overwritten; it is dropped once the key is made. |
| `api/test_insertion_order_preserving_map` | A C++ container; Loup's `dict` keeps the order of insertion. |
| `api/test_custom_allocator`, `common/test_allocator_debug_info` | A program cannot replace the allocator: neither the Loup interface nor the C interface has a place for one. |
| `api/test_partial_executor` | Workers that stop in the middle of a task need A14. |
| `api/test_windows_*` | Windows is no target. |
| `extension/loadable_extension_optimizer_demo`, `test_remote_optimizer` | An optimizer of an extension sends plans to another process. An extension here can add an optimizer ([extending.md](extending.md)); that plans and chunks survive being written is in `main/serialized_plans_test` and `types/serialize_test`. |
