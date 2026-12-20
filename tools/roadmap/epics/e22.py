"""E22 JSON extension on the runtime's JSON library (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

J = 'extension/json/'
JF = 'extension/json/json_functions/'
JI = 'extension/json/include/'
TJ = 'test/sql/json/'

EPIC = {
    "key": 'E22', "title": "E22 JSON extension on the runtime's JSON library",
    "start": '2027-10-04', "end": '2028-03-31',
    "segments": [
        {"key": 'E22.s1', "title": 'JSON library adapter, common code, type and registration', "items": [
            ('E22.1', 'Loup design: the yyjson API over the runtime JSON document', T, 'p1',
             'Upstream: ' + JI + 'json_common.hpp. '
             'Loup: docs/design/json.md. '
             'Map what DuckDB uses of yyjson onto the runtime library of ask A2: read-only documents whose values '
             'are read in place (arrays of value handles per chunk, not Loup objects per value), mutable documents '
             'for output, the per-chunk arena allocator (JSONAllocator) whose strings end up in string_t '
             'vectors, tags and subtypes (NOESC strings, SINT/UINT/REAL, RAW bignums), and read/write flags. '
             'yyjson is also used outside the extension (src/main/query_profiler.cpp, '
             'src/common/tree_renderer/json_tree_renderer.cpp, src/function/cast/variant/to_json.cpp, '
             'src/common/types/geometry_crs.cpp, src/common/arrow/arrow_type_extension.cpp, '
             'src/common/string_util.cpp, Parquet variant and geometry), so the adapter is a core library. '
             'Depends on ask A2. '
             'Depends on: E03, E00. '
             'Done when: the note is reviewed with the A2 owner, and the owners of E02, E18, E23 and E24 agree to '
             'use the adapter of E22.2.'),
            ('E22.2', 'JSON adapter in source/lib/yyjson over the runtime library (replaces third_party/yyjson)', F, 'p1',
             'Upstream: third_party/yyjson. '
             'Loup: source/lib/yyjson/. '
             'Replaces the 9.5k-line yyjson by a thin adapter over the runtime JSON library (ask A2): read flags '
             'ALLOW_INF_AND_NAN, ALLOW_TRAILING_COMMAS, BIGNUM_AS_RAW, STOP_WHEN_DONE and INSITU, write flags '
             'ALLOW_INF_AND_NAN and PRETTY (two-space indent as yyjson prints it), read error codes and byte '
             'positions (UNEXPECTED_END, UNEXPECTED_CHARACTER, UNEXPECTED_CONTENT), object iteration in '
             'document order with duplicate keys kept, and the yyjson number printing (shortest round trip, '
             'integers exact). Depends on ask A2. '
             'Depends on: E22.1, E32. '
             'Tests: ' + TJ + 'test_json_bool.test, ' + TJ + 'test_json_empty_object.test. '
             'Done when: unit tests in tests/unit/json/ give the same documents, errors and printed text as '
             'yyjson for the corpus in data/json and the JSONTestSuite cases, and the named files pass.'),
            ('E22.3', 'JSON common code: paths, value printing and parse errors', F, 'p1',
             'Upstream: ' + J + 'json_common.cpp, ' + JI + 'json_common.hpp, ' + J + 'json_enums.cpp, ' + JI + 'json_enums.hpp. '
             'Loup: source/extension/json/json_common.loup. '
             'The JSONPath dialect ($.key, $."quoted key", [n], [#-n], wildcards .* and [*], recursive **) and '
             'JSON Pointer (/a/0), path validation at bind time with the reference error texts and caret '
             'positions, wildcard expansion order, value-to-string with truncation, parse error formatting '
             'with byte positions, and JSONAllocator. '
             'Depends on: E22.2. '
             'Tests: ' + TJ + 'scalar/test_json_path.test, ' + TJ + 'scalar/test_json_dot_syntax.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.4', 'JSON type, casts, macros, executors and extension registration', F, 'p1',
             'Upstream: ' + J + 'json_extension.cpp, ' + JI + 'json_extension.hpp, ' + J + 'json_functions.cpp, '
             + JI + 'json_functions.hpp, ' + JI + 'json_executors.hpp. '
             'Loup: source/extension/json/json_extension.loup, source/extension/json/json_functions.loup. '
             'The JSON logical type (VARCHAR alias), VARCHAR to JSON validation casts and JSON[] list casts, the '
             'macros json_group_array/json_group_object/json_group_structure/json, the read_json replacement '
             'scan, copy functions json/ndjson/jsonl, and the unary/binary/many-path executors that every scalar '
             'function uses (constant paths parsed once at bind, list-of-paths variants). LOAD json is a no-op '
             'for the built-in (D7). '
             'Depends on: E22.3, E18, E24. '
             'Tests: ' + TJ + 'test_json_cast.test, ' + TJ + 'test_json_macros.test, ' + TJ + 'scalar/json_nested_casts.test, '
             + TJ + 'test_json_persistence.test, ' + TJ + 'test_json_sqlite.test. '
             'Done when: the named files pass unchanged.'),
        ]},
        {"key": 'E22.s2', "title": 'Scalar and table-in-out functions', "items": [
            ('E22.5', 'Extraction: json_extract, json_extract_string, ->, ->>, json_value, json_exists', F, 'p1',
             'Upstream: ' + JF + 'json_extract.cpp, ' + JF + 'json_value.cpp, ' + JF + 'json_exists.cpp. '
             'Loup: source/extension/json/json_functions/. '
             'Aliases json_extract_path and json_extract_path_text, integer arguments as array indexes, list of '
             'paths returning lists, wildcard paths, json_value returning NULL for objects and arrays. '
             'Depends on: E22.4. '
             'Tests: ' + TJ + 'scalar/test_json_extract.test, ' + TJ + 'scalar/test_json_arrow_expr.test, '
             + TJ + 'scalar/test_json_value.test, ' + TJ + 'scalar/test_json_exists.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.6', 'Inspection: json_type, json_keys, json_array_length, json_valid, json_contains', F, 'p1',
             'Upstream: ' + JF + 'json_type.cpp, ' + JF + 'json_keys.cpp, ' + JF + 'json_array_length.cpp, '
             + JF + 'json_valid.cpp, ' + JF + 'json_contains.cpp. '
             'Loup: source/extension/json/json_functions/. '
             'Type names (BIGINT, UBIGINT, DOUBLE, VARCHAR, OBJECT, ARRAY, BOOLEAN, NULL), json_contains with '
             'its recursive object/array containment rules, path variants of each. '
             'Depends on: E22.4. '
             'Tests: ' + TJ + 'scalar/test_json_type.test, ' + TJ + 'scalar/test_json_keys.test, '
             + TJ + 'scalar/test_json_array_length.test, ' + TJ + 'scalar/test_json_valid.test, ' + TJ + 'scalar/test_json_contains.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.7', 'Creation: json_object, json_array, to_json, array_to_json, row_to_json and casts to JSON', F, 'p1',
             'Upstream: ' + JF + 'json_create.cpp. '
             'Loup: source/extension/json/json_functions/json_create.loup. '
             'Values of every logical type into JSON (decimals and hugeints as numbers, doubles shortest, '
             'NaN/Infinity, blobs and bits as strings, UNION as its member, MAP with non-VARCHAR keys, nested '
             'LIST/ARRAY/STRUCT, JSON inputs embedded raw), the ANY to JSON cast, and the output text '
             'identical to the reference byte for byte. '
             'Depends on: E22.4, E32. '
             'Tests: ' + TJ + 'scalar/test_json_create.test, ' + TJ + 'test_json_export.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.8', 'json_merge_patch and json_pretty', F, 'p2',
             'Upstream: ' + JF + 'json_merge_patch.cpp, ' + JF + 'json_pretty.cpp. '
             'Loup: source/extension/json/json_functions/. '
             'RFC 7396 merge patch over any number of arguments (NULL handling as the reference), pretty '
             'printing with the yyjson indent. '
             'Depends on: E22.4. '
             'Tests: ' + TJ + 'scalar/test_json_merge_patch.test, ' + TJ + 'scalar/test_json_pretty.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.9', 'json_structure and the structure-to-type inference', F, 'p1',
             'Upstream: ' + JF + 'json_structure.cpp, ' + JI + 'json_structure.hpp. '
             'Loup: source/extension/json/json_functions/json_structure.loup. '
             'Structure nodes with per-type descriptions and counts, merging nodes, candidate types for strings '
             '(dates and timestamps from format lists, numbers when convert_strings_to_integers), and '
             'StructureToType: maximum_depth, map inference (map_inference_threshold, '
             'field_appearance_threshold, struct/map similarity), duplicate-key handling, inconsistent '
             'structures to JSON. Inferred types must equal the reference. '
             'Depends on: E22.4, E18. '
             'Tests: ' + TJ + 'scalar/test_json_structure.test, ' + TJ + 'issues/map_inference_threshold_internal_exception.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.10', 'json_transform, from_json and the JSON to any cast', F, 'p1',
             'Upstream: ' + JF + 'json_transform.cpp, ' + JI + 'json_transform.hpp. '
             'Loup: source/extension/json/json_functions/json_transform.loup. '
             'Transforming JSON values into any type (numbers with strict and lenient casts, decimals, strings '
             'with date/timestamp formats, objects to STRUCT and MAP, arrays to LIST and ARRAY, UNION by '
             'member, raw JSON), error_duplicate_key/error_missing_key/error_unknown_key with the reference '
             'messages, and the cast used by JSON::type casts and by read_json. '
             'Depends on: E22.9. '
             'Tests: ' + TJ + 'scalar/test_json_transform.test, ' + TJ + 'scalar/test_json_icu.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.11', 'json_each and json_tree', F, 'p2',
             'Upstream: ' + JF + 'json_table_in_out.cpp. '
             'Loup: source/extension/json/json_functions/json_table_in_out.loup. '
             'Table in-out functions with the SQLite column set (key, value, type, atom, id, parent, fullkey, '
             'path) and the virtual columns json and root, optional path argument, recursion order and ids '
             'as SQLite numbers them. '
             'Depends on: E22.4, E20. '
             'Tests: ' + TJ + 'table/test_json_table_in_out.test_slow. '
             'Done when: the named file passes unchanged.'),
        ]},
        {"key": 'E22.s3', "title": 'read_json and COPY', "items": [
            ('E22.12', 'JSON reader: buffers, format detection and NDJSON/array parsing', F, 'p1',
             'Upstream: ' + J + 'json_reader.cpp, ' + JI + 'json_reader.hpp. '
             'Loup: source/extension/json/json_reader.loup. '
             'Buffered reading with a remainder carried to the next buffer, seek and no-seek paths (pipes and '
             'compressed files), detection of format (newline_delimited, array, unstructured) and records from '
             'the first buffer, splitting objects across buffers, maximum_object_size, per-line parse errors '
             'with line numbers, ignore_errors, progress. Depends on ask A2 (streaming parse). '
             'Depends on: E22.2, E21.s6, E01. '
             'Tests: ' + TJ + 'table/read_json_objects.test, ' + TJ + 'table/json_empty_array.test, '
             + TJ + 'issues/large_quoted_string_constant.test, ' + TJ + 'issues/read_json_memory_usage.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.13', 'read_json options, scan state and the JSON multi-file interface', F, 'p1',
             'Upstream: ' + J + 'json_multi_file_info.cpp, ' + JI + 'json_multi_file_info.hpp, ' + JI + 'json_reader_options.hpp, '
             + J + 'json_scan.cpp, ' + JI + 'json_scan.hpp. '
             'Loup: source/extension/json/json_multi_file_info.loup, source/extension/json/json_scan.loup. '
             'Every read_json option (format, records, columns, sample_size, maximum_depth, dateformat, '
             'timestampformat, convert_strings_to_integers, map_inference_threshold, field_appearance_threshold, '
             'maximum_object_size, ignore_errors, compression), COPY FROM json options, the global and local '
             'scan states, projection pushdown into nested structs, max threads per file, cardinality. '
             'Depends on: E22.12, E21.s6. '
             'Tests: ' + TJ + 'table/json_multi_file_reader.test, ' + TJ + 'table/multi_file_hang.test, '
             + TJ + 'table/auto_glob_directory.test, ' + TJ + 'table/test_json_nested_struct_projection_pushdown.test, '
             + TJ + 'test_json_struct_projection_pushdown.test_slow. '
             'Done when: the named files pass unchanged.'),
            ('E22.14', 'read_json, read_ndjson, read_json_auto, read_json_objects and schema auto-detection', F, 'p1',
             'Upstream: ' + JF + 'read_json.cpp, ' + JF + 'read_json_objects.cpp. '
             'Loup: source/extension/json/json_functions/read_json.loup. '
             'Sampling sample_size records across files (stopping per file as the reference does), merging '
             'structures and removing duplicate struct keys, union_by_name, the auto variants, the '
             'read_json_objects family that returns raw JSON. Inferred schemas equal to the reference. '
             'Depends on: E22.13, E22.9, E22.10. '
             'Tests: ' + TJ + 'table/read_json.test, ' + TJ + 'table/read_json_auto.test_slow, ' + TJ + 'table/read_json_dates.test, '
             + TJ + 'table/read_json_union.test, ' + TJ + 'table/read_json_many_files.test_slow, '
             + TJ + 'table/read_json_unnest_heterogeneous_struct.test. '
             'Done when: the named files pass unchanged.'),
            ('E22.15', 'COPY TO and FROM JSON', F, 'p1',
             'Upstream: ' + JF + 'copy_json.cpp. '
             'Loup: source/extension/json/json_functions/copy_json.loup. '
             'COPY TO rewrites the query into a to_json projection (with strftime for dateformat and '
             'timestampformat) written by the CSV writer of E21 with quoting off; ARRAY true sets the prefix, '
             'suffix and separator; unsupported options fail with the reference message. Output byte-identical '
             'to the reference. COPY FROM json goes through read_json. '
             'Depends on: E22.7, E22.14, E21.s7. '
             'Tests: ' + TJ + 'test_json_copy.test_slow, ' + TJ + 'test_json_copy_tpch.test_slow, ' + TJ + 'tpch_round_trip.test_slow. '
             'Done when: the named files pass unchanged and a COPY TO json of every TPC-H SF0.1 table is '
             'byte-identical to the reference output.'),
        ]},
        {"key": 'E22.s4', "title": 'Plan and SQL serialization', "items": [
            ('E22.16', 'JSON serializer and deserializer', F, 'p2',
             'Upstream: ' + J + 'json_serializer.cpp, ' + JI + 'json_serializer.hpp, ' + J + 'json_deserializer.cpp, '
             + JI + 'json_deserializer.hpp, ' + J + 'serialize_json.cpp. '
             'Loup: source/extension/json/json_serializer.loup, source/extension/json/json_deserializer.loup. '
             'The Serializer/Deserializer implementation that writes the generated serialization of E05/E02 as '
             'JSON (skip_if_null, skip_if_empty, nested lists and pairs), with the field order of the reference. '
             'Depends on: E22.2, E02, E05. '
             'Tests: ' + TJ + 'test_json_serialize_sql.test. '
             'Done when: serializing the parsed statements of test/sql/json/test_json_serialize_sql.test gives '
             'the reference JSON text.'),
            ('E22.17', 'json_serialize_sql, json_deserialize_sql, json_execute_serialized_sql, json_serialize_plan', F, 'p2',
             'Upstream: ' + JF + 'json_serialize_sql.cpp, ' + JF + 'json_serialize_plan.cpp. '
             'Loup: source/extension/json/json_functions/. '
             'SQL to JSON AST and back (format options skip_null, skip_empty, skip_default, format), the '
             'pragma and table function that execute serialized SQL, and logical plan serialization with the '
             'optimizer option, with the reference error objects for parse and bind failures. '
             'Depends on: E22.16, E07, E08. '
             'Tests: ' + TJ + 'test_json_serialize_sql.test, ' + TJ + 'test_json_serialize_plan.test. '
             'Done when: the named files pass unchanged.'),
        ]},
        {"key": 'E22.s5', "title": 'Tests, sweeps and measurement', "items": [
            ('E22.18', 'Number and string fidelity against the reference', T, 'p1',
             'Loup: tests/unit/json/fidelity.loup. '
             'Integers beyond 64 bits and decimals keep their source text where the reference does (BIGNUM_AS_RAW), '
             'doubles parse and print exactly as yyjson (shortest round trip, exponent format), string escaping '
             'and \\u handling identical, invalid UTF-8 rejected with the same error. A corpus generated by the '
             'reference build (tools/) is compared byte for byte. Depends on ask A2 (exact numbers). '
             'Depends on: E22.2, E32. '
             'Done when: the corpus comparison has no differences.'),
            ('E22.19', 'Unit tests for the JSON adapter and extension', T, 'p1',
             'Loup: tests/unit/json/. '
             'Where sqllogictest cannot reach: adapter read and write flags, error positions, the path parser, '
             'buffer splitting of NDJSON and arrays at every offset, arena allocator reuse across chunks. '
             'Depends on: E22.2, E22.12, E00. '
             'Done when: `loup test --strict tests/unit/json` passes in CI.'),
            ('E22.20', 'test/sql/json passes unchanged', T, 'p1',
             'All 85 files: test/sql/json/scalar (18), table (13), issues (39) and the 15 at the top, including '
             'the TPC-H round trips (E26). Files elsewhere that require json (test/sql/pragma/profiling, '
             'test/sql/types/variant, test/sql/copy/csv) are swept by their owners. '
             'Depends on: E22.s1, E22.s2, E22.s3, E22.s4, E26. '
             'Tests: ' + TJ + ', ' + TJ + 'issues/, ' + TJ + 'test_json_tpch_sf001.test_slow, ' + TJ + 'test_json_tpch_sf01.test_slow. '
             'Done when: the scoreboard (E35) shows 85 of 85.'),
            ('E22.21', 'JSON performance against the reference', T, 'p2',
             'Run benchmark/micro/json/inconsistent_schema.benchmark and a read_json/COPY TO json of TPC-H SF1 '
             'lineitem (NDJSON, added under tools/bench) against reference DuckDB v1.5.6 on the same machine '
             'and threads; profile the adapter and the transform path. '
             'Depends on: E22.20, E35. '
             'Done when: each runs within 2x of the reference.'),
            ('E22.22', 'Native leak check of long JSON runs', T, 'p2',
             'Under tools/leakcheck (E35): read_json over many NDJSON files with ignore_errors, json_transform '
             'and to_json over TPC-H SF1 in a loop for 30 minutes; arena allocators must release per chunk. '
             'Depends on: E35, E22.20. '
             'Done when: no leaks are reported and resident memory stays flat after warm-up.'),
            ('E22.23', 'If ask A7 is declined: JSON reader in source/lib/json', F, 'p3',
             'Loup: source/lib/json/reader.loup. '
             'A one-pass parser into a compact read-only tree with values read in place, the yyjson flags of '
             'E22.2, exact numbers (raw bignums), duplicate keys kept in order, and errors with byte offsets. '
             'Depends on: E32. '
             'Done when: E22.2 passes over it instead of the runtime library.'),
            ('E22.24', 'If ask A7 is declined: mutable document and writer in source/lib/json', F, 'p3',
             'Loup: source/lib/json/writer.loup. '
             'Mutable documents built value by value, compact and pretty writing with escaping as yyjson, '
             'shortest-round-trip doubles and NaN/Infinity. '
             'Depends on: E22.23, E32. '
             'Done when: E22.7 and E22.18 pass over it.'),
            ('E22.25', 'If ask A7 is declined: incremental NDJSON and split-array parsing in source/lib/json', F, 'p3',
             'Loup: source/lib/json/stream.loup. '
             'Stop-when-done parsing of one value from a buffer and resumable parsing of top-level arrays '
             'split across buffers, as read_json needs. '
             'Depends on: E22.23. '
             'Done when: E22.12 passes over it.'),
        ]},
    ],
}
