"""E27 Loup tables and interop: runtime tables, Arrow, C ABI (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E27', "title": 'E27 Loup tables and interop: runtime tables, Arrow, C ABI',
    "start": '2028-01-03', "end": '2028-07-28',
    "segments": [
        {"key": 'E27.s1', "title": 'Loup runtime tables (ask A1)', "items": [
            ('E27.1', 'Design: DuckDB vectors and chunks at the runtime-table boundary', T, 'p1',
             'Loup: source/main/interop/runtime_table.loup. '
             'A design note on top of the E03 vector design: which DuckDB layouts hand over to a runtime table '
             'without copying (flat fixed-width columns, validity words, hugeint and decimal storage, list and '
             'struct children, string_t if the runtime has a Utf8View-like column) and which must be converted '
             '(constant and sequence vectors, dictionary vectors without a runtime dictionary encoding, FSST '
             'vectors, interval_t micros versus nanos, enum and union types, BIGNUM, VARIANT, GEOMETRY); how long '
             'result buffers stay pinned while a runtime table refers to them; how a runtime table column that '
             'is modified while a scan runs is handled; type mapping both ways, with the error for an '
             'unsupported type. Depends on ask A1. '
             'Depends on: E03, E24. '
             'Done when: the note is reviewed and its type mapping table is the spec of E27.6.'),
            ('E27.2', 'Query Loup runtime tables in place', F, 'p1',
             'Loup: source/main/interop/runtime_table_scan.loup. '
             "Like DuckDB's pandas and Arrow scans: a replacement scan (E24) resolves a runtime table registered "
             'or passed by name, and a table function scans its chunked column buffers without copying, '
             'in parallel over chunks, with projection pushdown and filter pushdown (zone checks per chunk, '
             'E08 table filters), and cardinality for the optimizer. Depends on ask A1. '
             'Depends on: E27.1, E20, E24. '
             'Done when: SELECT with filters, joins and aggregates over a 100M-row runtime table returns the same '
             'result as over the same data in a DuckDB table, with no column copy (checked by allocation '
             'counters).'),
            ('E27.3', 'Return results as runtime tables', F, 'p1',
             'Loup: source/main/interop/runtime_table_result.loup. '
             'Fetch a materialized or streaming result (E24) as a runtime table over the result chunks (the '
             'fetchdf()/fetch_arrow_table() counterpart), chunk by chunk for streaming results, with the type '
             'mapping of E27.1. Depends on ask A1. '
             'Depends on: E27.1, E24. '
             'Done when: every type of test/sql/types round-trips through a runtime table, value for value.'),
            ('E27.4', 'Register, append and create tables from runtime tables', F, 'p2',
             'Loup: source/main/interop/runtime_table_register.loup. '
             'Register a runtime table as a view, CREATE TABLE ... AS SELECT from it, INSERT INTO from it, and '
             'append it through the Appender (E24) in chunk-sized pieces. Depends on ask A1. '
             'Depends on: E27.2. '
             'Done when: the tests of E27.6 for these paths pass.'),
            ('E27.5', 'If ask A6 is declined: copy-based conversion to the Loup table type', F, 'p3',
             'Loup: source/lib/table/. '
             'If ask A6 is declined: converters between DuckDB vectors and whatever columnar type Loup offers (or a '
             'minimal one in source/lib/table), with copies, behind the same interface as E27.2-E27.4. '
             'Depends on: E27.1. '
             'Done when: E27.2-E27.4 pass their tests, slower, with the copy cost recorded.'),
            ('E27.6', 'tests/unit/interop, scan performance and leak check', T, 'p2',
             'Loup: tests/unit/interop, tools/leakcheck. '
             'Round-trip tests per type and per vector kind (flat, constant, dictionary, sequence, nested), '
             'pinned-buffer lifetime tests, a scan benchmark of a 100M-row runtime table against the same data in '
             'a DuckDB table, and a leak check (E35) of 10,000 query-to-runtime-table round trips. '
             'Depends on: E27.2, E27.3, E27.4, E35. '
             'Done when: tests pass, the scan is within 1.2x of the native table scan, and no bytes leak.'),
        ]},
        {"key": 'E27.s2', "title": 'Arrow export', "items": [
            ('E27.7', 'Design: the Arrow C data interface in Loup', T, 'p1',
             'Upstream: src/common/arrow/arrow_wrapper.cpp, src/include/duckdb/common/arrow/arrow_wrapper.hpp, '
             'src/common/arrow/arrow_util.cpp, src/include/duckdb/common/arrow/result_arrow_wrapper.hpp, '
             'src/include/duckdb/common/arrow/arrow_buffer.hpp. '
             'Loup: source/common/arrow/arrow.loup, source/common/arrow/arrow_wrapper.loup. '
             'ArrowSchema, ArrowArray and ArrowArrayStream (src/include/duckdb/common/arrow/arrow.hpp) are C structs '
             'with release callbacks and private_data. Decide their Loup form: Loup structs with the C layout so the '
             'host C ABI (E27.s4) can hand them out, release as a Loup interface inside the engine, ownership of '
             'buffers (ArrowBuffer, the appenders\' growing buffers) and the move semantics of release; and whether '
             'runtime tables (ask A1) can wrap Arrow arrays directly. ArrowArrayWrapper, '
             'ArrowArrayStreamWrapper, ResultArrowArrayStreamWrapper and ArrowUtil::FetchChunk follow from it. '
             'Depends on: E03, E24. '
             'Done when: the note is reviewed and the wrappers are ported with unit tests.'),
            ('E27.8', 'DuckDB to Arrow schema conversion and Arrow extension types', F, 'p1',
             'Upstream: src/common/arrow/arrow_converter.cpp, src/include/duckdb/common/arrow/arrow_converter.hpp, '
             'src/common/arrow/schema_metadata.cpp, src/common/arrow/arrow_type_extension.cpp, '
             'src/include/duckdb/common/arrow/arrow_type_extension.hpp. '
             'Loup: source/common/arrow/arrow_converter.loup, source/common/arrow/arrow_type_extension.loup. '
             'ArrowConverter::ToArrowSchema with ClientProperties (arrow_lossless_conversion, '
             'produce_arrow_string_view, arrow_large_buffer_size, arrow_output_list_view, arrow_output_version), '
             'field metadata (ARROW:extension:name, duckdb metadata keys), and the arrow extension type registry '
             '(arrow.uuid, arrow.json, arrow.bool8, arrow.opaque for hugeint, bignum, bit, time_tz, geometry). '
             'Depends on: E27.7. '
             'Tests: test/arrow/arrow_roundtrip.cpp. '
             'Done when: schemas produced for every type equal those of the reference (compared field by field '
             'through the E27.14 harness).'),
            ('E27.9', 'Arrow appender', F, 'p1',
             'Upstream: src/common/arrow/arrow_appender.cpp, src/include/duckdb/common/arrow/arrow_appender.hpp, '
             'src/common/arrow/appender/, src/include/duckdb/common/arrow/appender/. '
             'Loup: source/common/arrow/arrow_appender.loup, source/common/arrow/appender/. '
             'ArrowAppender and the per-type append data templates (scalar with conversion, bool bit packing, '
             'varchar with 32/64-bit offsets or string views, list, list view, fixed-size list, map, struct, '
             'union, enum dictionary, null); C++ templates instantiated per physical type become Loup generic '
             'functions or one function per type, decided in E27.7. Buffers must be byte-identical to the '
             "reference's, including offsets and padding. "
             'Depends on: E27.8. '
             'Tests: test/arrow/arrow_output_version_buffers.cpp, test/arrow/arrow_move_children.cpp. '
             'Done when: arrays for every type equal the reference buffer for buffer.'),
            ('E27.10', 'Arrow query results and result collectors', F, 'p1',
             'Upstream: src/common/arrow/arrow_query_result.cpp, src/include/duckdb/common/arrow/arrow_query_result.hpp, '
             'src/common/arrow/physical_arrow_collector.cpp, src/include/duckdb/common/arrow/physical_arrow_collector.hpp, '
             'src/common/arrow/physical_arrow_batch_collector.cpp, '
             'src/include/duckdb/common/arrow/physical_arrow_batch_collector.hpp, src/common/arrow/arrow_merge_event.cpp, '
             'src/include/duckdb/common/arrow/arrow_merge_event.hpp. '
             'Loup: source/common/arrow/arrow_query_result.loup, source/common/arrow/physical_arrow_collector.loup. '
             'ArrowQueryResult and the physical collectors that build Arrow arrays in parallel (unordered, and '
             'batch-ordered with ArrowMergeEvent when insertion order is preserved), with the record batch size. '
             'Depends on: E27.9, E09. '
             'Done when: arrow results of TPC-H SF1 queries equal the reference batch for batch.'),
        ]},
        {"key": 'E27.s3', "title": 'Arrow scan and IPC', "items": [
            ('E27.11', 'arrow_scan table function, Arrow schema import and scan state', F, 'p1',
             'Upstream: src/function/table/arrow.cpp, src/function/table/arrow/arrow_duck_schema.cpp, '
             'src/function/table/arrow/arrow_type_info.cpp, src/function/table/arrow/arrow_array_scan_state.cpp. '
             'Loup: source/function/table/arrow.loup, source/function/table/arrow/. '
             'arrow_scan and arrow_scan_dumb (pointer arguments become handles in Loup), ArrowTableFunction bind '
             '(ArrowType from format strings and extension metadata, the errors "released schema passed"), '
             'projection and filter pushdown into the stream factory, parallel scan over the stream, cardinality. '
             'Depends on: E27.7, E20. '
             'Tests: test/arrow/arrow_filter_pushdown.cpp. '
             'Done when: the E27.14 round trips pass through arrow_scan.'),
            ('E27.12', 'Arrow to DuckDB vector conversion', F, 'p1',
             'Upstream: src/function/table/arrow_conversion.cpp. '
             'Loup: source/function/table/arrow_conversion.loup. '
             'ArrowToDuckDB for every Arrow layout: offsets with array offsets and nulls, string and binary views, '
             'list/large list/list view, fixed-size lists, run-end encoded and dictionary arrays (kept as DuckDB '
             'dictionary vectors where possible), decimals of every width, time units, intervals, unions, '
             'extension types; zero-copy where the layout already matches (ask A1 work makes more of it so). '
             'Depends on: E27.11. '
             'Tests: test/arrow/arrow_roundtrip.cpp. '
             'Done when: every array produced by the reference converts to the same vectors.'),
            ('E27.13', 'Arrow IPC streams and files', F, 'p3',
             'Loup: source/common/arrow/ipc/. '
             'New (upstream keeps IPC out of tree, in the nanoarrow community extension): read and write the '
             'Arrow IPC stream and file formats (flatbuffer schema and record batch messages, dictionary batches, '
             'body compression with LZ4 frame and zstd from the runtime, ask A3) over the E27.9 and E27.12 '
             'converters, exposed as table and copy functions. '
             'Depends on: E27.10, E27.12, E29. '
             'Done when: files written by pyarrow read back equal, and files written here read in pyarrow equal.'),
            ('E27.14', 'test/arrow C++ tests ported, Arrow performance and leak check', T, 'p2',
             'Loup: tests/unit/arrow, tools/leakcheck. '
             'Port test/arrow (5 files: round trips of every type through export and scan, filter pushdown, '
             'children moves, output-version buffers, the test helper) as Loup tests; measure arrow result '
             'collection on benchmark/micro/result_collection against the reference; leak check (E35) of 10,000 '
             'export and scan round trips. '
             'Depends on: E27.10, E27.12, E35. '
             'Tests: test/arrow/, benchmark/micro/result_collection/arrow_result.benchmark, '
             'benchmark/micro/result_collection/batched_arrow_result.benchmark. '
             'Done when: the ported tests pass, both benchmarks are within 1.5x of the reference, and no bytes '
             'leak.'),
        ]},
        {"key": 'E27.s4', "title": 'C API and ADBC on the host', "items": [
            ('E27.15', 'Design: exporting a C ABI from the Loup library on the host', T, 'p2',
             'Upstream: src/include/duckdb/main/capi/capi_internal.hpp, src/include/duckdb/main/capi/capi_internal_table.hpp. '
             'Loup: source/main/capi/. '
             'D2 forbids calling C libraries, not being called from C: host embedders want libduckdb with '
             'duckdb.h (src/include/duckdb.h, 10,300 lines of declarations). Establish whether Loup 1.36 can export '
             'functions with the C calling convention and data with C layout from a static or shared library, '
             'how opaque handles (duckdb_database, duckdb_result, ...) map to Loup objects and who frees them, how '
             'C callbacks (scalar functions, replacement scans, table functions) are called from Loup, and how '
             'errors cross. If Loup cannot, file a runtime ask with the lead and keep this segment at p3. Not built '
             'for Helios. '
             'Depends on: E24. '
             'Done when: the note is reviewed and a two-function C ABI prototype links into a C test program on '
             'the host.'),
            ('E27.16', 'C API: open, connect, configure, query and results', F, 'p2',
             'Upstream: src/main/capi/duckdb-c.cpp, src/main/capi/config-c.cpp, src/main/capi/config_options-c.cpp, '
             'src/main/capi/result-c.cpp, src/main/capi/stream-c.cpp, src/main/capi/error_data-c.cpp, '
             'src/main/capi/threading-c.cpp. '
             'Loup: source/main/capi/duckdb_c.loup, source/main/capi/result_c.loup. '
             'duckdb_open_ext with config, connect, duckdb_query, the deprecated column-materialized result access '
             'and the chunk API, streaming results, error data, task execution entry points. '
             'Depends on: E27.15, E24. '
             'Tests: test/api/capi/test_capi.cpp, test/api/capi/test_capi_streaming.cpp, '
             'test/api/capi/test_capi_website.cpp, test/api/capi/test_starting_database.cpp, '
             'test/api/capi/capi_config_options.cpp. '
             'Done when: the listed C API tests, compiled on the host against the Loup library, pass.'),
            ('E27.17', 'C API: prepared statements, pending results, appender, data chunks, table description', F, 'p2',
             'Upstream: src/main/capi/prepared-c.cpp, src/main/capi/pending-c.cpp, src/main/capi/appender-c.cpp, '
             'src/main/capi/data_chunk-c.cpp, src/main/capi/table_description-c.cpp. '
             'Loup: source/main/capi/prepared_c.loup, source/main/capi/appender_c.loup, '
             'source/main/capi/data_chunk_c.loup. '
             'Parameter binding by index and name, extract statements, pending execution with polling, the C '
             'appender (row and chunk), vector and validity access on data chunks. '
             'Depends on: E27.16. '
             'Tests: test/api/capi/test_capi_prepared.cpp, test/api/capi/test_capi_pending.cpp, '
             'test/api/capi/test_capi_appender.cpp, test/api/capi/test_capi_append_data_chunk.cpp, '
             'test/api/capi/test_capi_data_chunk.cpp, test/api/capi/test_capi_vector.cpp, '
             'test/api/capi/test_capi_extract.cpp, test/api/capi/test_capi_table_description.cpp. '
             'Done when: the listed C API tests pass against the Loup library.'),
            ('E27.18', 'C API: values, dates and decimals', F, 'p2',
             'Upstream: src/main/capi/value-c.cpp, src/main/capi/duckdb_value-c.cpp, src/main/capi/hugeint-c.cpp, '
             'src/main/capi/datetime-c.cpp, src/main/capi/cast/from_decimal-c.cpp, '
             'src/include/duckdb/main/capi/cast/from_decimal.hpp, src/include/duckdb/main/capi/cast/to_decimal.hpp. '
             'Loup: source/main/capi/value_c.loup. '
             'duckdb_value constructors and getters for every type, the typed value fetch with casts '
             '(duckdb_value_int32 etc. from result columns), hugeint/uhugeint and decimal conversions, date/time '
             'struct conversions. '
             'Depends on: E27.16. '
             'Tests: test/api/capi/test_capi_values.cpp, test/api/capi/test_capi_to_decimal.cpp, '
             'test/api/capi/test_capi_complex_types.cpp. '
             'Done when: the listed C API tests pass against the Loup library.'),
            ('E27.19', 'C API: logical types and cast helpers', F, 'p2',
             'Upstream: src/main/capi/logical_types-c.cpp, src/main/capi/helper-c.cpp, src/main/capi/cast/utils-c.cpp, '
             'src/include/duckdb/main/capi/cast/utils.hpp, src/include/duckdb/main/capi/cast/generic.hpp. '
             'Loup: source/main/capi/logical_types_c.loup, source/main/capi/helper_c.loup. '
             'Logical type construction and inspection (decimal, enum, list, array, map, struct, union, custom '
             'types), the C type to DuckDB type mapping of helper-c.cpp, and the generic fetch-and-cast templates. '
             'Depends on: E27.16. '
             'Tests: test/api/capi/test_capi_any_invalid_type.cpp, test/api/capi/capi_custom_type.cpp, '
             'test/api/capi/test_capi_geometry.cpp, test/api/capi/test_capi_variant.cpp. '
             'Done when: the listed C API tests pass against the Loup library.'),
            ('E27.20', 'C API: scalar, aggregate and cast functions', F, 'p3',
             'Upstream: src/main/capi/scalar_function-c.cpp, src/main/capi/aggregate_function-c.cpp, '
             'src/main/capi/cast_function-c.cpp. '
             'Loup: source/main/capi/function_c.loup. '
             'Registering C callbacks as scalar functions (with bind and init, varargs, volatility, special null '
             'handling), aggregates (state size, init, update, combine, finalize, destroy) and casts; Loup calls '
             'the C function pointers per E27.15. '
             'Depends on: E27.19. '
             'Tests: test/api/capi/capi_scalar_functions.cpp, test/api/capi/capi_aggregate_functions.cpp. '
             'Done when: the listed C API tests pass against the Loup library.'),
            ('E27.21', 'C API: table and copy functions', F, 'p3',
             'Upstream: src/main/capi/table_function-c.cpp, src/main/capi/copy_function-c.cpp. '
             'Loup: source/main/capi/table_function_c.loup, source/main/capi/copy_function_c.loup. '
             'C table functions (bind, init, local init, projection pushdown, cardinality) and C copy functions '
             '(COPY TO with bind, sink, finalize; COPY FROM through a table function). '
             'Depends on: E27.19. '
             'Tests: test/api/capi/capi_table_functions.cpp, test/api/capi/capi_copy_function.cpp. '
             'Done when: the listed C API tests pass against the Loup library.'),
            ('E27.22', 'C API: replacement scans, catalog, expressions, file system, logging, profiling, Arrow', F, 'p3',
             'Upstream: src/main/capi/replacement_scan-c.cpp, src/main/capi/catalog-c.cpp, src/main/capi/expression-c.cpp, '
             'src/main/capi/file_system-c.cpp, src/main/capi/logging-c.cpp, src/main/capi/profiling_info-c.cpp, '
             'src/main/capi/arrow-c.cpp. '
             'Loup: source/main/capi/misc_c.loup, source/main/capi/arrow_c.loup. '
             'The remaining C API surface; the Arrow C API hands out the E27.7 structs (duckdb_query_arrow, '
             'duckdb_arrow_scan, schema and array conversions). '
             'Depends on: E27.19, E27.10, E27.11. '
             'Tests: test/api/capi/test_capi_replacement_scan.cpp, test/api/capi/capi_catalog.cpp, '
             'test/api/capi/capi_file_system.cpp, test/api/capi/test_capi_logging.cpp, '
             'test/api/capi/test_capi_profiling.cpp, test/api/capi/test_capi_arrow.cpp, '
             'test/api/capi/test_capi_instance_cache.cpp, test/api/capi/test_without_disabled_functions.cpp. '
             'Done when: every file in test/api/capi passes against the Loup library on the host.'),
            ('E27.23', 'C extension API function table (generated)', F, 'p4',
             'Upstream: src/include/duckdb/main/capi/extension_api.hpp. '
             'Loup: source/main/capi/extension_api.loup. '
             'The duckdb_ext_api_v1 struct of function pointers that C extensions receive, generated upstream by '
             'scripts/generate_c_api.py from src/include/duckdb/main/capi/header_generation; our generator emits the '
             'Loup table from the same JSON. Only useful once loadable C extensions exist (D7), which is after '
             'this roadmap; kept so DatabaseInstance::GetExtensionAPIV1 has its data. '
             'Depends on: E27.22. '
             'Done when: the generated table lists the same functions in the same order as the reference.'),
            ('E27.24', 'ADBC driver: database, connection, options, transactions and GetInfo', F, 'p3',
             'Upstream: src/common/adbc/adbc.cpp, src/include/duckdb/common/adbc/adbc.h, src/include/duckdb/common/adbc/options.h. '
             'Loup: source/common/adbc/adbc.loup. '
             'duckdb_adbc_init and the first part of src/common/adbc/adbc.cpp: DatabaseNew/SetOption/Init/Release '
             'with typed options, ConnectionNew/Init/Release, autocommit, Commit/Rollback/Cancel, '
             'ConnectionGetInfo with the manually built info arrays, error objects. Over the C ABI of E27.15. '
             'Depends on: E27.15, E27.10. '
             'Tests: test/api/adbc/test_adbc.cpp. '
             'Done when: the database and connection cases of test_adbc.cpp pass against the Loup library.'),
            ('E27.25', 'ADBC driver: statements, binding and bulk ingestion', F, 'p3',
             'Loup: source/common/adbc/adbc_statement.loup. '
             'From src/common/adbc/adbc.cpp (charged to E27.24): StatementNew/Prepare/SetSqlQuery/Bind/BindStream, '
             'ExecuteQuery and ExecuteSchema, parameter schemas, the result stream (get_schema, get_next, '
             'release, last error), and Ingest with create, append, replace and create_append modes and temporary '
             'tables. '
             'Depends on: E27.24, E27.11. '
             'Tests: test/api/adbc/test_adbc.cpp. '
             'Done when: the statement and ingestion cases of test_adbc.cpp pass.'),
            ('E27.26', 'ADBC driver: GetObjects, GetTableSchema, table types and nanoarrow helpers', F, 'p3',
             'Upstream: src/common/adbc/nanoarrow/, src/include/duckdb/common/arrow/nanoarrow/nanoarrow.hpp, '
             'src/include/duckdb/common/adbc/adbc-init.hpp, src/include/duckdb/common/adbc/wrappers.hpp. '
             'Loup: source/common/adbc/adbc_metadata.loup, source/common/adbc/nanoarrow/. '
             'From src/common/adbc/adbc.cpp (charged to E27.24): ConnectionGetObjects at every depth with its '
             'catalog queries and filters, GetTableSchema, GetTableTypes, statistics; and the nanoarrow helpers '
             '(schema building, metadata, single-batch array stream, allocator, the nanoarrow.hpp declarations) and '
             'the wrapper types of wrappers.hpp. '
             'Depends on: E27.24. '
             'Tests: test/api/adbc/. '
             'Done when: every case of test/api/adbc/test_adbc.cpp passes through the upstream driver manager '
             '(test/api/adbc/driver_manager.cpp) against the Loup library.'),
        ]},
    ],
}
