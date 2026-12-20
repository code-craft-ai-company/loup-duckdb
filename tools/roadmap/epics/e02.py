"""E02 Common runtime: errors, strings, enums, serializer, hashing, file-system wrappers, renderers (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E02', "title": 'E02 Common runtime: errors, strings, serializer, hashing, renderers',
    "start": '2027-01-04', "end": '2027-04-16',
    "segments": [
        {"key": 'E02.s1', "title": 'Loup design for the C++ foundations, containers and bit utilities', "items": [
            ('E02.1', 'Design: memory ownership and smart pointers in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/unique_ptr.hpp, src/include/duckdb/common/shared_ptr.hpp, '
             'src/include/duckdb/common/shared_ptr_ipp.hpp, src/include/duckdb/common/weak_ptr_ipp.hpp, '
             'src/include/duckdb/common/enable_shared_from_this_ipp.hpp, '
             'src/include/duckdb/common/compatible_with_ipp.hpp, src/include/duckdb/common/optional_ptr.hpp, '
             'src/include/duckdb/common/optionally_owned_ptr.hpp, src/include/duckdb/common/array_ptr.hpp, '
             'src/include/duckdb/common/atomic_ptr.hpp, src/include/duckdb/common/memory_safety.hpp, '
             'src/include/duckdb/common/helper.hpp. Loup: docs/design/ownership.md, source/common/helper.loup. How '
             'unique_ptr, shared_ptr/buffer_ptr, weak_ptr, optional_ptr, reference<T> and raw pointers map onto '
             'Loup references and optionals; cycles (catalog entries, parent pointers) and who breaks them; '
             'make_uniq/make_shared_ptr and Cast<T>() downcasts; the native pitfalls already known (lists are '
             'values, bound casts of fields borrow, raise edges and lent fields). Done when: reviewed, with one '
             'worked example each from catalog, planner and execution.'),
            ('E02.2', 'Design: templates and virtual dispatch in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/type_util.hpp, src/include/duckdb/common/typedefs.hpp, '
             'src/include/duckdb/common/likely.hpp, src/include/duckdb/common/enum_class_hash.hpp, '
             'src/include/duckdb/common/fast_mem.hpp. '
             'Loup: docs/design/templates.md, source/common/fast_mem.loup. DuckDB '
             'instantiates templates per physical type (executors, operators, aggregates, casts) and dispatches '
             'virtually across class hierarchies. Decide per family: generated typed Loup code (tools/codegen), '
             'generic Loup functions with a type switch outside the per-row loop, or class hierarchies; and rules '
             'for hot paths (no Result/Option per row, no closures that capture objects, typed lets). '
             'fast_mem.hpp (1,221 lines of memcpy/memcmp specialised per size) becomes runtime copy calls. Done when: '
             'reviewed, with a measured micro-benchmark of the three options on a 2,048-row add loop.'),
            ('E02.3', 'Standard-library wrappers', F, 'p1',
             'Upstream: src/include/duckdb/common/algorithm.hpp, src/include/duckdb/common/array.hpp, '
             'src/include/duckdb/common/bitset.hpp, src/include/duckdb/common/deque.hpp, '
             'src/include/duckdb/common/list.hpp, src/include/duckdb/common/map.hpp, '
             'src/include/duckdb/common/pair.hpp, src/include/duckdb/common/queue.hpp, '
             'src/include/duckdb/common/set.hpp, src/include/duckdb/common/stack.hpp, '
             'src/include/duckdb/common/string.hpp, src/include/duckdb/common/swap.hpp, '
             'src/include/duckdb/common/to_string.hpp, src/include/duckdb/common/unordered_map.hpp, '
             'src/include/duckdb/common/unordered_set.hpp, src/include/duckdb/common/fstream.hpp, '
             'src/include/duckdb/original/std/, src/include/duckdb/common/shadow_forbidden_functions.hpp. Loup: '
             'source/common/. Most '
             'become Loup built-ins; what stays is '
             'behaviour that leaks to users: the bounds-checked vector and deque that raise an InternalException '
             'with upstream\'s text, and std::to_string/sort stability where output order depends on it. Done '
             'when: the mapping table is in docs/conventions.md and the checked containers have unit tests.'),
            ('E02.4', 'Specialised maps, sets and caches', F, 'p2',
             'Upstream: src/include/duckdb/common/case_insensitive_map.hpp, '
             'src/include/duckdb/common/string_map_set.hpp, src/include/duckdb/common/owning_string_map.hpp, '
             'src/include/duckdb/common/insertion_order_preserving_map.hpp, '
             'src/include/duckdb/common/fixed_size_map.hpp, src/include/duckdb/common/perfect_map_set.hpp, '
             'src/include/duckdb/common/reference_map.hpp, src/include/duckdb/common/index_map.hpp, '
             'src/include/duckdb/common/index_vector.hpp, src/include/duckdb/common/lru_cache.hpp, '
             'src/include/duckdb/common/named_parameter_map.hpp, src/include/duckdb/common/table_column.hpp, '
             'src/include/duckdb/common/column_index.hpp, src/include/duckdb/common/column_index_map.hpp. Loup: '
             'source/common/. Case-insensitive keys use ASCII folding like StringUtil::CIHash; insertion order is '
             'user-visible (options, struct fields, MAP literals); ColumnIndex carries nested child paths for '
             'struct projection pushdown; the LRU cache backs the external file cache. Done when: unit tests per '
             'container pass.'),
            ('E02.5', 'Arena containers', F, 'p2',
             'Upstream: src/include/duckdb/common/arena_linked_list.hpp, '
             'src/include/duckdb/common/arena_stl_allocator.hpp, src/include/duckdb/common/arena_containers/. '
             'Loup: source/common/arena.loup. Linked lists, vectors, maps and pointers whose memory comes from the '
             'ArenaAllocator (E13) and is released all at once; in Loup the arena decides lifetime of raw-buffer '
             'payloads only. Used by aggregate states, ART and the CSV sniffer. Depends on: E13. Done when: unit '
             'tests pass and a 10^7-element arena list holds steady memory after Reset.'),
            ('E02.6', 'Numeric limits, casts and bit utilities', F, 'p1',
             'Upstream: src/include/duckdb/common/limits.hpp, src/include/duckdb/common/numeric_utils.hpp, '
             'src/include/duckdb/common/bit_utils.hpp, src/include/duckdb/common/bswap.hpp, '
             'src/include/duckdb/common/optional_idx.hpp, src/include/duckdb/common/vector_size.hpp, '
             'src/include/duckdb/common/platform.hpp, src/common/constants.cpp. Loup: source/common/numeric.loup. '
             'NumericLimits for every physical type incl. hugeint; NumericCast and its "Information loss on '
             'integer cast" InternalException; count leading/trailing zeros; byte swaps; STANDARD_VECTOR_SIZE as '
             'a build parameter (2 to 4096, default 2048) so the vector_size test configs can be built; '
             'optional_idx. Loup int arithmetic is checked, '
             'so wrapping arithmetic is explicit. Done when: unit tests pass for every type.'),
            ('E02.7', 'Radix key encoding', F, 'p1',
             'Upstream: src/include/duckdb/common/radix.hpp. Loup: source/common/radix.loup. Byte-comparable '
             'encodings of every fixed-width type (sign-bit flip, IEEE float ordering with -0 and NaN '
             'normalisation, hugeint, interval), used by ART keys and sort keys; ART keys are persisted, so the '
             'encoding is bit-exact with the reference. Done when: unit tests compare encodings with values '
             'captured from the reference for edge cases of each type.'),
        ]},
        {"key": 'E02.s2', "title": 'Errors and strings', "items": [
            ('E02.8', 'Design: C++ exceptions as Loup errors', T, 'p1',
             'Upstream: src/include/duckdb/common/exception.hpp, src/include/duckdb/common/error_data.hpp. Loup: '
             'docs/design/errors.md. DuckDB throws typed exceptions everywhere and catches them at the client '
             'boundary into ErrorData. Decide the Loup error classes and raise points, how extra info (query '
             'position, error subtype) travels, which errors invalidate the transaction or the database (fatal, '
             'internal), where catch-and-rethrow is needed (TRY(), try_cast, statement error recovery), and the '
             'native raise-edge pitfalls. Done when: reviewed together with the binder\'s error paths (E07).'),
            ('E02.9', 'Exception classes and messages', F, 'p1',
             'Upstream: src/common/exception.cpp, src/common/exception/binder_exception.cpp, '
             'src/common/exception/catalog_exception.cpp, src/common/exception/conversion_exception.cpp, '
             'src/common/exception/parser_exception.cpp, src/include/duckdb/common/exception/. Loup: '
             'source/common/exception.loup. Every ExceptionType with its message prefix (\'Binder Error: \', '
             '\'Catalog Error: \', \'Conversion Error: \', ...), ExceptionTypeToString/StringToExceptionType, '
             'extra info maps (position, error_subtype, name, candidates), MissingEntry with did-you-mean, '
             'OutOfMemory\'s extended text, InvalidatesTransaction/InvalidatesDatabase, HTTP and transaction '
             'exception classes kept for their messages. Depends on: E02.8. Tests: test/sql/error. Done when: '
             'every exception constructor has a unit test against the reference text.'),
            ('E02.10', 'ErrorData, error positions and errors_as_json', F, 'p1',
             'Upstream: src/common/error_data.cpp, src/common/complex_json.cpp, '
             'src/include/duckdb/common/complex_json.hpp. Loup: source/common/error_data.loup. Parsing a raised '
             'error into type, raw message and extra info; the final message with LINE n: and the caret under '
             'the error position; Merge and sanitising; errors_as_json output with the same keys and key order '
             '(through E02.12\'s JSON map writer). Tests: test/sql/settings/errors_as_json.test, '
             'test/sql/error/error_position.test. Done when: these pass unchanged.'),
            ('E02.11', 'printf-style message formatting', F, 'p1',
             'Upstream: src/common/exception_format_value.cpp, src/include/duckdb/common/exception_format_value.hpp. '
             'Loup: source/common/format.loup. ExceptionFormatValue and StringUtil::Format: %s, %d, %llu, %f, '
             '%%, widths and precision with fmt\'s printf semantics (E32), values of string, integer, double, '
             'hugeint and LogicalType; the "%" escaping used in error messages. Depends on: E32. Tests: '
             'test/sql/error/escape_percent_sign.test. Done when: unit tests match the reference for each '
             'specifier.'),
            ('E02.12', 'StringUtil', F, 'p1',
             'Upstream: src/common/string_util.cpp. Loup: source/common/string_util.loup. Split (plain, with '
             'quotes, with parentheses), Join, Trim, Replace, ASCII Upper/Lower/Title, CI compare/hash/find, '
             'StartsWith/EndsWith, byte sizes to and from human-readable text (\'1.0 GiB\', KB vs KiB rules of '
             'memory_limit), URL encode/decode, file name helpers, SkipBOM, and the JSON map helpers '
             '(ParseJSONMap, ToJSONMap, ToComplexJSONMap, ValidateJSON) that upstream builds on yyjson, here on '
             'the runtime JSON library or system.json. Depends on ask A2. Tests: '
             'test/sql/settings/setting_exhaustive.test. Done when: unit tests cover every function with the '
             'reference\'s outputs.'),
            ('E02.13', 'Did-you-mean suggestions', F, 'p2',
             'Upstream: src/common/string_util.cpp. Loup: source/common/string_util.loup. TopNStrings with the '
             'score threshold, LevenshteinDistance, SimilarityScore, SimilarityRating (Jaro-Winkler, E18\'s '
             'port of third_party/jaro_winkler) and CandidatesMessage with its exact layout (\'Did you mean '
             '"x"?\', the candidate list). Depends on: E18. Tests: test/sql/catalog/did_you_mean.test, '
             'test/sql/attach/attach_did_you_mean.test. Done when: these pass unchanged.'),
            ('E02.14', 'Identifiers, printing, assertions and small helpers', F, 'p2',
             'Upstream: src/common/identifier.cpp, src/include/duckdb/common/sql_identifier.hpp, '
             'src/common/printer.cpp, src/common/assert.cpp, src/common/bind_helpers.cpp, '
             'src/include/duckdb/common/stack_checker.hpp, src/include/duckdb/common/profiler.hpp, '
             'src/include/duckdb/common/unicode_bar.hpp, src/include/duckdb/common/type_visitor.hpp, '
             'src/include/duckdb/common/extra_operator_info.hpp, '
             'src/include/duckdb/common/extension_type_info.hpp, '
             'src/include/duckdb/common/primitive_dictionary.hpp. Loup: source/common/. Identifier quoting; '
             'Printer to stdout/stderr through the platform layer with terminal detection; D_ASSERT as an '
             'InternalException with upstream\'s text; ParseColumnList and option binding helpers; the '
             'expression-depth checker (max_expression_depth error); the bar() glyphs; the type visitor; the '
             'primitive dictionary used by the Parquet writer (E23). Tests: '
             'test/sql/overflow/expression_tree_depth.test. Done when: unit tests pass and that file passes.'),
        ]},
        {"key": 'E02.s3', "title": 'Enums and their string forms', "items": [
            ('E02.15', 'Enum declarations', F, 'p1',
             'Upstream: src/include/duckdb/common/enums/. Loup: source/common/enums/. About 70 enum headers as '
             'Loup enums with upstream\'s numeric values where they reach disk or the wire (CatalogType, '
             'WALType, CompressionType, CheckpointType, ExpressionType, LogicalOperatorType, ...): the serializer '
             'writes those numbers. Done when: a generated check compares every enum value with upstream\'s.'),
            ('E02.16', 'Hand-written enum helpers: plans, expressions and statements', F, 'p1',
             'Upstream: src/common/enums/expression_type.cpp, src/common/enums/logical_operator_type.cpp, '
             'src/common/enums/physical_operator_type.cpp, src/common/enums/statement_type.cpp, '
             'src/common/enums/relation_type.cpp, src/common/enums/optimizer_type.cpp, '
             'src/common/enums/join_type.cpp. Loup: source/common/enums/. The names shown in EXPLAIN, the '
             'profiler and errors: logical and physical operator names, ExpressionType and ExpressionClass names, '
             'ExpressionType to operator text and the flip/negate of comparisons, statement types and return '
             'types with the read/write properties, relation types, optimizer names for disabled_optimizers, '
             'join type names and properties (left/right outer, inverse, build-side propagation). Tests: '
             'test/sql/settings/setting_disabled_optimizer.test. Done when: unit tests per helper pass and EXPLAIN '
             'operator names match the reference.'),
            ('E02.17', 'Hand-written enum helpers: catalog, compression, date parts and HTTP status', F, 'p2',
             'Upstream: src/common/enums/catalog_type.cpp, src/common/enums/compression_type.cpp, '
             'src/common/enums/date_part_specifier.cpp, src/common/enums/file_compression_type.cpp, '
             'src/common/enums/http_status_code.cpp. Loup: source/common/enums/. Catalog type names both ways '
             '(duckdb_* views, errors), compression names and the list accepted by force_compression and '
             'COMPRESSION options, date part specifiers with all aliases (\'yr\', \'mins\', \'epoch_ms\', ...), '
             'file compression from name and extension, HTTP status codes and messages (kept for error texts; no '
             'HTTP client in scope). Tests: test/sql/function/date/test_extract.test. Done when: unit tests '
             'against the reference strings pass.'),
            ('E02.18', 'Generated enum utilities and metric types (generated)', F, 'p1',
             'Upstream: src/common/enum_util.cpp, src/include/duckdb/common/enum_util.hpp, '
             'src/common/enums/metric_type.cpp, src/common/enums/metric_type.json. Loup: '
             'source/common/enum_util.loup, source/common/enums/metric_type.loup. Generated, not hand-ported: '
             'enum_util.cpp (5,735 lines) comes from E00.s5\'s enum generator over the enum declarations, and '
             'metric_type.cpp from metric_type.json through the metric generator. Depends on: E00.s5. Done when: '
             'every enum round-trips through ToString/FromString with upstream\'s spellings, and metric groups '
             'equal upstream\'s.'),
        ]},
        {"key": 'E02.s4', "title": 'Serialization', "items": [
            ('E02.19', 'Serializer and Deserializer front ends', F, 'p1',
             'Upstream: src/common/serializer/serializer.cpp, '
             'src/include/duckdb/common/serializer/deserializer.hpp, '
             'src/include/duckdb/common/serializer/serialization_traits.hpp. Loup: source/common/serializer/. The '
             'property-level API the generated code calls: WriteProperty/ReadProperty with defaults and '
             'default-value skipping (serialize_default_values), optional and nullable properties, lists, '
             'pairs, maps and sets, unique and shared pointers, enums written as numbers or strings, the '
             'serialization_compatibility version gate (serialization versions 1-7) and the deserializer errors '
             'on unexpected field ids. The C++ trait templates become Loup overloads or generated calls '
             '(E02.2). Done when: unit tests round-trip each property kind.'),
            ('E02.20', 'Binary format and memory streams', F, 'p1',
             'Upstream: src/common/serializer/binary_serializer.cpp, '
             'src/common/serializer/binary_deserializer.cpp, src/common/serializer/memory_stream.cpp, '
             'src/include/duckdb/common/serializer/encoding_util.hpp, '
             'src/include/duckdb/common/serializer/varint.hpp, '
             'src/include/duckdb/common/serializer/read_stream.hpp, '
             'src/include/duckdb/common/serializer/write_stream.hpp. Loup: source/common/serializer/. The on-disk '
             'encoding of catalog, WAL and plans (D4): u16 field ids, objects ended by 0xFFFF, LEB128 signed and '
             'unsigned varints, raw floats and hugeints, strings with a length, nested objects and lists with a '
             'count; growable memory streams and the read/write stream interfaces. Tests: test/sql/storage/wal. '
             'Done when: bytes equal the reference for a corpus of values and objects.'),
            ('E02.21', 'Design: polymorphic serialization in Loup and the deserialization context', T, 'p2',
             'Upstream: src/include/duckdb/common/serializer/serialization_data.hpp. Loup: '
             'docs/design/serialization.md. How Serialize/Deserialize are written for class hierarchies (a type '
             'tag then a switch to the subclass\'s Deserialize), how the generated code calls hand-written '
             'custom parts, and the SerializationData stack (ClientContext, catalog, types, bound parameters) '
             'that deserializers read. Depends on: E00.s5. Done when: reviewed and applied to ParsedExpression.'),
            ('E02.22', 'Generated serialization code (generated)', F, 'p1',
             'Upstream: src/storage/serialization/, src/include/duckdb/storage/serialization/. Loup: '
             'source/storage/serialization/. Generated from the 18 JSON specs by E00.s5\'s serialization '
             'generator, not hand-ported (4,400 upstream lines); each file lands with the module whose classes '
             'it serializes (types and constraints first, then parsed expressions, table refs, query nodes, '
             'logical operators, table filters, storage). Depends on: E00.s5, E05, E06, E07. Tests: '
             'test/sql/storage/catalog. Done when: catalog and WAL bytes equal the reference\'s for the same DDL '
             '(checked with the E00.s2 oracle).'),
            ('E02.23', 'FileBuffer and buffered file reader/writer', F, 'p1',
             'Upstream: src/common/file_buffer.cpp, src/common/serializer/buffered_file_reader.cpp, '
             'src/common/serializer/buffered_file_writer.cpp. Loup: source/common/file_buffer.loup, '
             'source/common/serializer/buffered_file_io.loup. Sector-aligned buffers with the block header '
             '(checksum and, for encrypted files, the nonce/tag area), resize and memory-tag accounting; buffered '
             'sequential reader and writer with Sync and Truncate, used by the WAL, temporary files and the query '
             'log. Depends on: E01. Done when: unit tests pass and the WAL writer (E13) runs on them.'),
        ]},
        {"key": 'E02.s5', "title": 'Hashing, checksums and random numbers', "items": [
            ('E02.24', 'Hash functions', F, 'p1',
             'Upstream: src/common/types/hash.cpp, src/include/duckdb/common/types/hash.hpp. Loup: '
             'source/common/types/hash.loup. Murmur-style 64-bit hashing of every physical type (with -0.0 and '
             'NaN normalised for floats), string hashing, CombineHash; hash() is SQL-visible and feeds '
             'partitioning, so values are bit-exact. Tests: test/sql/function/generic/hash_func.test. Done when: '
             'it passes and hashes of a value corpus equal the reference.'),
            ('E02.25', 'Block checksums', F, 'p1',
             'Upstream: src/common/checksum.cpp, src/include/duckdb/common/checksum.hpp. Loup: '
             'source/common/checksum.loup. The 64-bit checksum stored in every block header (D4): the 8-byte '
             'multiply-hash loop and the tail hashing. Done when: checksums of blocks read from reference .duckdb '
             'files verify.'),
            ('E02.26', 'Random engine (PCG)', F, 'p1',
             'Upstream: src/common/random_engine.cpp, src/include/duckdb/common/random_engine.hpp, third_party/pcg. '
             'Loup: source/common/random_engine.loup, source/lib/pcg/pcg32.loup. pcg32 ported (third_party/pcg is '
             'small and replaced by Loup code); seeding from entropy or setseed(); NextRandom, NextRandomInteger '
             'ranges; per-thread engines; random(), uuid(), gen_random_uuid() and SAMPLE ... REPEATABLE produce '
             'the reference\'s sequence for the same seed. Depends on: E01. Tests: '
             'test/sql/function/numeric/test_random.test, test/sql/function/numeric/set_seed_for_sample.test. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E02.s6', "title": 'Compressed and pipe file systems', "items": [
            ('E02.27', 'Compressed file system framework', F, 'p2',
             'Upstream: src/common/compressed_file_system.cpp, '
             'src/include/duckdb/common/compressed_file_system.hpp. Loup: '
             'source/common/compressed_file_system.loup. A stream wrapper over a FileHandle with a codec '
             'interface (read buffer, write buffer, flush), Reset-based seeking for re-reads, the file-size '
             'estimate, and the errors for seeking backwards in a pipe. Depends on: E01. Done when: unit tests '
             'with an identity codec pass.'),
            ('E02.28', 'Gzip file system', F, 'p2',
             'Upstream: src/common/gzip_file_system.cpp. Loup: source/common/gzip_file_system.loup. Gzip header '
             'parsing (FEXTRA, FNAME, FCOMMENT, FHCRC flags), multi-member streams, writing with the reference\'s '
             'header bytes, and the error texts (\'Input is not a GZIP stream\'), on the runtime DEFLATE codec '
             'instead of miniz. Depends on ask A3. Depends on: E29. Tests: test/sql/copy/csv/test_copy_gzip.test, '
             'test/sql/copy/csv/test_lineitem_gz.test, test/sql/copy/csv/test_bgzf_read.test. Done when: these '
             'pass and gzip output is byte-identical to the reference\'s.'),
            ('E02.29', 'Pipe file system', F, 'p2',
             'Upstream: src/common/pipe_file_system.cpp. Loup: source/common/pipe_file_system.loup. Reading and '
             'writing pipes and /dev/stdin, /dev/stdout (COPY ... TO \'/dev/stdout\'), no seeking, size unknown. '
             'Depends on: E01. Done when: the shell\'s stdin/stdout tests (E25) pass.'),
            ('E02.30', 'If ask A8 is declined: DEFLATE and gzip in source/lib/deflate', F, 'p3',
             'Upstream: third_party/miniz. Loup: source/lib/deflate/. Inflate and deflate with the zlib and gzip '
             'containers, CRC-32 and Adler-32, multi-member gzip, byte-compatible with miniz at the levels '
             'DuckDB uses. Done when: E02.28\'s tests pass without the runtime codec.'),
        ]},
        {"key": 'E02.s7', "title": 'Renderers, progress bar and encryption hooks', "items": [
            ('E02.31', 'Render tree and renderer selection', F, 'p1',
             'Upstream: src/common/render_tree.cpp, src/common/tree_renderer.cpp, '
             'src/common/tree_renderer/tree_renderer.cpp. Loup: source/common/render_tree.loup. Build the '
             'RenderTree from logical plans, physical plans and profiler nodes (names, extra info key/value '
             'pairs, estimated cardinality), and choose the renderer from explain_output and FORMAT. Depends on: '
             'E07, E09. Done when: unit tests over hand-built plans pass.'),
            ('E02.32', 'Text tree renderer (EXPLAIN boxes)', F, 'p1',
             'Upstream: src/common/tree_renderer/text_tree_renderer.cpp. Loup: '
             'source/common/tree_renderer/text_tree_renderer.loup. The box-drawing layout: node width 29, '
             'maximum extra lines, text splitting and truncation by display width (UTF-8 widths from E30), '
             'centring, the ─ │ ┌ ┐ └ ┘ glyphs, and the wide-tree folding. Depends on: E30. Tests: '
             'test/sql/explain. Done when: EXPLAIN output is byte-identical to the reference\'s on test/sql/explain '
             'and on TPC-H query plans.'),
            ('E02.33', 'JSON, HTML, Graphviz, YAML and Mermaid renderers', F, 'p2',
             'Upstream: src/common/tree_renderer/json_tree_renderer.cpp, '
             'src/common/tree_renderer/html_tree_renderer.cpp, '
             'src/common/tree_renderer/graphviz_tree_renderer.cpp, '
             'src/common/tree_renderer/yaml_tree_renderer.cpp, '
             'src/common/tree_renderer/mermaid_tree_renderer.cpp. Loup: source/common/tree_renderer/. EXPLAIN '
             '(FORMAT json|html|graphviz|yaml|mermaid) and the profiler outputs, with upstream\'s key order and '
             'escaping; the JSON renderer uses yyjson upstream, here the runtime JSON writer. Depends on ask A2. '
             'Tests: test/sql/explain/test_explain.test. Done when: each format is byte-identical on that file '
             'and on a TPC-H plan.'),
            ('E02.34', 'Box renderer: layout of query results', F, 'p1',
             'Upstream: src/common/box_renderer.cpp. Loup: source/common/box_renderer.loup. Lines 1-1000 and '
             '2022-2325 of the file: the duckbox layout used by the shell, Relation::Print and result ToString: '
             'column widths within max_width, truncation of rows (top and bottom halves) and columns, value '
             'truncation by display width, alignment by type, NULL rendering, thousands separators and '
             'large-number summaries (\'1.2 million\'), the footer (\'N rows (M shown)\', column counts). '
             'Depends on: E30. Done when: the shell\'s duckbox tests (E25) pass for flat types.'),
            ('E02.35', 'Box renderer: nested values, pretty printing and highlighting', F, 'p2',
             'Upstream: src/common/box_renderer.cpp. Loup: source/common/box_renderer.loup. Lines 1000-2020 of the '
             'file: the small JSON-like parser over rendered LIST/STRUCT/MAP values, multi-line pretty printing '
             'of nested values within the column width, and syntax highlighting of nested values and NULLs. '
             'Depends on: E02.34. Done when: the shell\'s nested-value rendering tests (E25) pass.'),
            ('E02.36', 'Progress bar', F, 'p2',
             'Upstream: src/common/progress_bar/progress_bar.cpp, '
             'src/common/progress_bar/terminal_progress_bar_display.cpp, '
             'src/common/progress_bar/unscented_kalman_filter.cpp, '
             'src/include/duckdb/common/progress_bar/progress_bar_display.hpp. Loup: source/common/progress_bar/. '
             'Progress from operator estimates, wait time before showing, the terminal display (percentage, bar '
             'glyphs, ETA) and the unscented Kalman filter for the ETA. Depends on: E09. Tests: '
             'test/sql/progress_bar. Done when: it passes and the shell shows the bar as the reference does.'),
            ('E02.37', 'Unit tests for the common runtime', T, 'p2',
             'Loup: tests/unit/common/. Serializer round trips and byte fixtures, StringUtil, Format, radix '
             'encodings, hash and checksum vectors and PCG sequences captured from the reference, enum string '
             'round trips, renderer fixtures. Done when: green in CI.'),
            ('E02.38', 'test/sql/error passes unchanged', T, 'p1',
             'Tests: test/sql/error. 15 files: error positions, missing types, escaping, try expressions, '
             'qualified-column errors; most also need the binder (E07). Depends on: E07, E18. Done when: all 15 '
             'pass under the Loup runner as on the reference baseline.'),
            ('E02.39', 'EXPLAIN text and progress-bar suites pass unchanged', T, 'p2',
             'Tests: test/sql/explain, test/sql/progress_bar. 6 + 1 files; the EXPLAIN plans themselves come from '
             'E07-E09, the rendering from this epic. Depends on: E08, E09. Done when: all pass under the Loup '
             'runner.'),
            ('E02.40', 'Performance: hashing and error paths against the reference', T, 'p3',
             'Loup: tools/bench. benchmark/micro/aggregate/simple_group.benchmark (hash-dominated) and '
             'benchmark/micro/optimizer/throwing_filter_pushdown.benchmark (an expression that may raise, on 5M '
             'rows) against the reference build. Depends on: E35. Done when: both are within 2x of the reference.'),
            ('E02.41', 'Native leak check of error and rendering paths', T, 'p3',
             'Loup: tests/unit/common/. A million failing statements (raise, ErrorData, message formatting) and '
             '100,000 EXPLAIN and box renders hold steady memory under tools/leakcheck. Depends on: E35. Done '
             'when: no growth is reported.'),
        ]},
    ],
}
