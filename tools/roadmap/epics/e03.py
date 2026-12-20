"""E03 Core types and vectors, as views over Loup runtime tables where layouts agree (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E03', "title": 'E03 Core types and vectors',
    "start": '2027-01-11', "end": '2027-05-14',
    "segments": [
        {"key": 'E03.s1', "title": 'Design: vectors and chunks over runtime tables (ask A1)', "items": [
            ('E03.1', 'Design: Vector, DataChunk and vector buffers over runtime tables', T, 'p1',
             'Upstream: src/include/duckdb/common/types/vector.hpp, '
             'src/include/duckdb/common/types/vector_buffer.hpp, '
             'src/include/duckdb/common/types/data_chunk.hpp, '
             'src/include/duckdb/common/types/arrow_string_view_type.hpp, '
             'src/include/duckdb/common/types/arrow_aux_data.hpp. Loup: docs/design/vectors.md. Map each '
             'DuckDB vector form onto the A1 table layout (specs/loup-runtime.md): flat fixed-width = '
             'primitive array, validity words = Arrow bitmap, string_t = Utf8View/BinaryView except that a '
             'long string holds a pointer where Arrow holds buffer index and offset (decide: keep pointers '
             'internally and convert at the boundary, or adopt index+offset and adapt StringVector, FSST and '
             'the row layout of E04), list_entry_t = LargeListView, struct = child arrays, dictionary = '
             'selection vector over a child, constant and sequence vectors stay DuckDB-only. Also: who owns a '
             'buffer (VectorBuffer reference counting vs runtime column ownership), zero-copy slicing, '
             'mutation of a shared buffer, the 2,048-row chunk and capacity growth, and what crosses to E27 '
             'without copies. Depends on ask A1. Depends on: E27 (owns the shared files). Done when: the note '
             "is reviewed with the Loup answer to A1 and with E04's and E13's needs."),
            ('E03.2', 'Design: physical values and typed buffer access in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/types.hpp, src/include/duckdb/common/types/datetime.hpp, '
             'src/include/duckdb/common/types/string_type.hpp, src/include/duckdb/common/hugeint.hpp, '
             'src/include/duckdb/common/uhugeint.hpp. Loup: docs/design/values.md. How int8 to int64, unsigned '
             'types, hugeint/uhugeint (two 64-bit halves), float32/float64, date_t, dtime_t, timestamp_t, '
             'interval_t and the 16-byte string_t live in Loup; reading and writing them in raw buffers by '
             'offset (typed views, little-endian, unaligned), with Loup\'s checked int arithmetic and the '
             'float32 widening pitfall; how hot loops avoid per-value objects. Measured on a 2,048-row typed '
             'read/write loop. Done when: reviewed and the micro-benchmark is recorded.'),
            ('E03.3', 'Columnar adapter in source/lib (pre-A1)', F, 'p1',
             'Loup: source/lib/columnar/. The small interface the vector code is written against while A1 is '
             'open (CLAUDE.md: runtime first, adapter meanwhile): typed fixed-width buffers, validity bitmaps, '
             'string-view buffers with an overflow heap, list-view offsets and sizes, child arrays, slicing and '
             'reference counting, with a pure-Loup implementation in the Arrow layout. Depends on: E03.1, E03.2. '
             'Done when: unit tests pass natively and interpreted, and E03.s5 builds on it.'),
            ('E03.4', 'Switch the adapter to Loup runtime tables', F, 'p2',
             'Loup: source/lib/columnar/. When A1 lands, back the adapter with the runtime table type: a runtime '
             'column becomes a flat, string or list vector without copying where the layouts agree, and a '
             'DataChunk becomes a runtime table batch; conversion only where the design (E03.1) says so (long '
             'strings, constant and dictionary vectors). Depends on ask A1. Done when: the E03 unit tests and the '
             'types sweeps pass on the runtime backend with no copies on the agreed paths (checked by '
             'allocation counters).'),
            ('E03.5', 'If ask A6 is declined: own Arrow-layout column buffers', F, 'p3',
             'Loup: source/lib/columnar/. Keep the pure-Loup adapter implementation as the permanent one, with '
             'the Arrow-compatible layout from specs/loup-runtime.md, so E27 can still convert to Arrow cheaply. '
             'Done when: the E03 sweeps pass without the runtime table type and the adapter has no TODOs left.'),
        ]},
        {"key": 'E03.s2', "title": 'Logical types', "items": [
            ('E03.6', 'LogicalType core', F, 'p1',
             'Upstream: src/common/types.cpp, src/include/duckdb/common/types.hpp. Loup: source/common/types.loup. '
             'Lines 1-830 of the file: LogicalTypeId and PhysicalType with the mapping between them, '
             'GetTypeIdSize, ToString of every type (DECIMAL(18,3), STRUCT("a" INTEGER), INTEGER[3], MAP(...), '
             'UNION, ENUM, aliases, type modifiers), type hashing and equality, IsNumeric/IsIntegral/IsSigned/'
             'IsValid/IsTemplated, decimal properties, TransformStringToLogicalType. Tests: test/sql/types/type, '
             'test/sql/types/alias. Done when: these pass and typeof() of every type equals the reference.'),
            ('E03.7', 'Type combination and implicit-cast targets', F, 'p1',
             'Upstream: src/common/types.cpp. Loup: source/common/types.loup. Lines 830-1420 of the file: '
             'MaxLogicalType and ForceMaxLogicalType (UNION ALL, CASE, IN lists, list literals), combining numeric, '
             'decimal, string-literal and integer-literal types, nested combination, the type scores, ApproxEqual, '
             'and LogicalType serialization. Depends on: E03.6. Tests: test/sql/types/test_typeof.test, '
             'test/sql/types/nested/list/list_aggregates.test. Done when: unit tests over every type pair match '
             'the reference\'s result types.'),
            ('E03.8', 'Extra type info and nested type accessors', F, 'p1',
             'Upstream: src/common/types.cpp, src/common/extra_type_info.cpp, '
             'src/include/duckdb/common/extra_type_info.hpp, src/include/duckdb/common/extra_type_info/, '
             'src/common/types/type_manager.cpp. Loup: source/common/extra_type_info.loup. Lines 1420-2078 of '
             'types.cpp: DECIMAL, string collation, LIST, STRUCT, MAP, UNION, ARRAY, ENUM (dictionary of 8, 16 '
             'or 32-bit codes), aggregate-state, ANY, integer-literal, template, VARIANT, GEOMETRY (CRS) and '
             'unbound types; ExtraTypeInfo equality and serialization (on disk), and the type manager that binds '
             'user types. Tests: test/sql/types/enum, test/sql/types/null. Done when: these pass unchanged.'),
            ('E03.9', 'Type and value maps and small type helpers', F, 'p2',
             'Upstream: src/include/duckdb/common/types/type_map.hpp, src/include/duckdb/common/types/value_map.hpp, '
             'src/include/duckdb/common/types/null_value.hpp, src/include/duckdb/common/types/double_na_equal.hpp, '
             'src/include/duckdb/common/types/sel_cache.hpp, '
             'src/include/duckdb/common/types/constraint_conflict_info.hpp. Loup: source/common/types/. Hash maps '
             'keyed by LogicalType and Value, NULL sentinels per physical type (NullValue), NaN-equal float '
             'comparison, the selection-vector cache used when slicing dictionaries, and ConflictInfo (used by '
             'E16\'s ON CONFLICT). Done when: unit tests pass.'),
        ]},
        {"key": 'E03.s3', "title": 'Values', "items": [
            ('E03.10', 'Value construction', F, 'p1',
             'Upstream: src/common/types/value.cpp, src/include/duckdb/common/types/value.hpp. Loup: '
             'source/common/types/value.loup. Lines 1-1165 of the file: the Value class with its type and null '
             'flag, typed constructors for every type, Minimum/Maximum/Infinity values, DECIMAL with width and '
             'scale checks, STRUCT, MAP (duplicate and NULL key errors), LIST, ARRAY, UNION, BLOB, BIT, BIGNUM, '
             'GEOMETRY, TYPE and INTERVAL values, CreateValue overloads. Done when: unit tests construct every '
             'type with the reference\'s errors.'),
            ('E03.11', 'Value access, ToString, comparison and serialization', F, 'p1',
             'Upstream: src/common/types/value.cpp, src/common/value_operations/comparison_operations.cpp, '
             'src/include/duckdb/common/value_operations/value_operations.hpp. Loup: '
             'source/common/types/value.loup. Lines 1165-2444 of the file: GetValue/GetValueUnsafe per type, '
             'the typed accessors (IntegerValue::Get, StructValue::GetChildren, ...), ToString and ToSQLString '
             '(used by EXPLAIN, constraints and the catalog), equality and ordering with NULLs and NaN, '
             'DefaultCastAs/TryCastAs through the cast system (E18), and Value serialization (on disk in the '
             'catalog and WAL). Depends on: E03.10, E18. Done when: unit tests over a value corpus match the '
             'reference, including serialized bytes.'),
        ]},
        {"key": 'E03.s4', "title": 'Scalar types', "items": [
            ('E03.12', 'HUGEINT', F, 'p1',
             'Upstream: src/common/types/hugeint.cpp, src/include/duckdb/common/types/hugeint.hpp. Loup: '
             'source/common/types/hugeint.loup. 128-bit signed arithmetic with overflow detection (add, sub, '
             'mul, divmod, negate, shifts, bitwise), conversion to and from every numeric type with exact '
             'rounding to and from double, ToString, the power-of-ten tables used by DECIMAL. Tests: '
             'test/sql/types/hugeint. Done when: these pass and unit tests cover the INT128 edges.'),
            ('E03.13', 'UHUGEINT and DECIMAL', F, 'p1',
             'Upstream: src/common/types/uhugeint.cpp, src/include/duckdb/common/types/uhugeint.hpp, '
             'src/common/types/decimal.cpp, src/include/duckdb/common/types/decimal.hpp. Loup: '
             'source/common/types/uhugeint.loup, source/common/types/decimal.loup. 128-bit unsigned arithmetic '
             'and conversions; DECIMAL ToString for the four storage widths (int16, int32, int64, hugeint) with '
             'scale, the width limits (18 and 38) and their errors. Tests: test/sql/types/uhugeint, '
             'test/sql/types/decimal. Done when: these pass unchanged.'),
            ('E03.14', 'DATE and TIME', F, 'p1',
             'Upstream: src/common/types/date.cpp, src/common/types/time.cpp, '
             'src/include/duckdb/common/types/date.hpp, src/include/duckdb/common/types/time.hpp, '
             'src/include/duckdb/common/types/datetime.hpp, src/include/duckdb/common/types/date_lookup_cache.hpp. '
             'Loup: source/common/types/date.loup, source/common/types/time.loup. Days since epoch, the '
             'proleptic Gregorian conversions and their year cache, ISO parsing with BC/AD, special values '
             '(infinity, -infinity, epoch), the exact text of conversion errors, ISO week/year helpers; TIME, '
             'TIME_NS and TIME WITH TIME ZONE (dtime_tz_t packs micros and offset into 64 bits, on disk). Tests: '
             'test/sql/types/date, test/sql/types/time. Done when: these pass unchanged.'),
            ('E03.15', 'TIMESTAMP and INTERVAL', F, 'p1',
             'Upstream: src/common/types/timestamp.cpp, src/common/types/interval.cpp, '
             'src/include/duckdb/common/types/timestamp.hpp, src/include/duckdb/common/types/interval.hpp. Loup: '
             'source/common/types/timestamp.loup, source/common/types/interval.loup. TIMESTAMP in microseconds '
             'plus the _S, _MS and _NS variants with their overflow errors, parsing with optional offsets and '
             'time zone names (handed to ICU, E31), formatting, infinities, current time from the platform '
             'layer; INTERVAL parsing of every unit spelling, normalisation (30-day months, 24-hour days) for '
             'comparison and hashing, ToString, arithmetic with dates and timestamps. Depends on: E01. Tests: '
             'test/sql/types/timestamp, test/sql/types/interval. Done when: these pass unchanged.'),
            ('E03.16', 'string_t, String and the string heap', F, 'p1',
             'Upstream: src/common/types/string_type.cpp, src/common/types/string_heap.cpp, '
             'src/include/duckdb/common/types/string_type.hpp, src/include/duckdb/common/types/string.hpp, '
             'src/include/duckdb/common/types/string_heap.hpp. Loup: source/common/types/string_type.loup. The '
             '16-byte string_t (length, 4-byte prefix, 12 bytes inline, else a reference into a heap), prefix '
             'comparison, the arena-backed StringHeap, UTF-8 verification on insert, and DuckDB\'s own String '
             'class (renamed: String is a Loup built-in). Depends on: E03.1. Tests: test/sql/types/string. Done '
             'when: it passes and unit tests cover inline/out-of-line boundaries.'),
            ('E03.17', 'BLOB and UUID', F, 'p1',
             'Upstream: src/common/types/blob.cpp, src/common/types/uuid.cpp, '
             'src/include/duckdb/common/types/blob.hpp, src/include/duckdb/common/types/uuid.hpp. Loup: '
             'source/common/types/blob.loup, source/common/types/uuid.loup. BLOB text form with \\x escapes and '
             'its parser and errors, base64 to and from; UUID parse (with and without dashes, braces) and format, '
             'stored as hugeint with the top bit flipped for ordering, v4 and v7 generation. Tests: '
             'test/sql/types/blob, test/sql/types/uuid. Done when: these pass unchanged.'),
            ('E03.18', 'BIT', F, 'p2',
             'Upstream: src/common/types/bit.cpp, src/include/duckdb/common/types/bit.hpp. Loup: '
             'source/common/types/bit.loup. BITSTRING layout (padding byte then bits), parsing and printing, '
             'conversions to and from integers and blobs, bitwise and/or/xor/not/shift, bit_count, get/set bit, '
             'and the errors for mismatched lengths. Tests: test/sql/types/bit. Done when: these pass unchanged.'),
            ('E03.19', 'BIGNUM', F, 'p2',
             'Upstream: src/common/types/bignum.cpp, src/common/bignum.cpp, '
             'src/include/duckdb/common/types/bignum.hpp, src/include/duckdb/common/bignum.hpp. Loup: '
             'source/common/types/bignum.loup. The arbitrary-precision integer format (3-byte header with sign and '
             'length, big-endian magnitude bytes, inverted for negatives so bytes compare in order), to and from '
             'VARCHAR, double, hugeint and integers, addition for SUM. Tests: test/sql/types/bignum. Done when: '
             'these pass unchanged.'),
            ('E03.20', 'Text formatting helpers for numbers, decimals, dates and times', F, 'p1',
             'Upstream: src/common/types/cast_helpers.cpp, src/include/duckdb/common/types/cast_helpers.hpp. Loup: '
             'source/common/types/cast_helpers.loup. The digit-pair tables and writers behind every VARCHAR cast '
             'and result rendering: signed/unsigned integer and hugeint/uhugeint formatting, DECIMAL with scale '
             'and leading zero, DATE with BC suffix and years beyond 9999, TIME with trimmed microseconds and '
             'nanoseconds, TIME WITH TIME ZONE offsets, INTERVAL text. Shared with E04\'s cast operators. Tests: '
             'test/sql/cast. Done when: unit tests match the reference text for the edges of each type.'),
        ]},
        {"key": 'E03.s5', "title": 'Vectors and chunks', "items": [
            ('E03.21', 'ValidityMask and SelectionVector', F, 'p1',
             'Upstream: src/common/types/validity_mask.cpp, src/common/types/selection_vector.cpp, '
             'src/include/duckdb/common/types/validity_mask.hpp, '
             'src/include/duckdb/common/types/selection_vector.hpp. Loup: source/common/types/validity_mask.loup, '
             'source/common/types/selection_vector.loup. 64-bit validity words (bit set = valid, the Arrow bits), '
             'lazy allocation, Slice/Copy/Combine, entry-wise loops that skip all-valid words; selection vectors '
             'with shared buffers, Slice and the incremental vector. Depends on: E03.3. Done when: unit tests pass, '
             'including the vector_size 512 build.'),
            ('E03.22', 'Vector buffers and the vector cache', F, 'p1',
             'Upstream: src/common/types/vector_buffer.cpp, src/common/types/vector_cache.cpp, '
             'src/common/types/vector_constants.cpp, src/include/duckdb/common/types/vector_cache.hpp. Loup: '
             'source/common/types/vector_buffer.loup. Standard, dictionary, string (with heap), FSST string, '
             'struct, list (capacity and growth), array and managed (buffer-manager pinned) buffers on the '
             'columnar adapter; the per-type VectorCache that DataChunk reuses between chunks. Depends on: E03.3. '
             'Done when: unit tests pass and a reused cache allocates nothing on the second chunk.'),
            ('E03.23', 'Vector core: flat, constant, dictionary and sequence', F, 'p1',
             'Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 1-440 and '
             '955-1275 of the file: construction, Reference, Reinterpret, Slice by offset and by selection '
             '(dictionary creation and selection merging with SelCache), reusable dictionaries, Initialize and '
             'Resize, Flatten of every vector type, ToUnifiedFormat and RecursiveToUnifiedFormat, Sequence. '
             'Depends on: E03.21, E03.22. Tests: test/sql/vector_types. Done when: unit tests cover each vector '
             'type transition.'),
            ('E03.24', 'Vector GetValue, SetValue and ToString', F, 'p1',
             'Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 440-955 of the '
             'file: SetValue and GetValue for every type through every vector form (incl. nested and enums), '
             'ToString and allocation-size reporting. Depends on: E03.23, E03.11. Done when: unit tests round-trip '
             'the test_all_types() values through each vector form.'),
            ('E03.25', 'String, FSST, flat and constant vector helpers', F, 'p1',
             'Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 2003-2390 of the '
             'file: FlatVector and ConstantVector null handling and ConstantVector::Reference, the zero selection '
             'vector, StringVector AddString/AddStringOrBlob/EmptyString and heap references between vectors, '
             'FSSTVector compressed strings with the decoder from E14. Depends on: E03.23, E14. Done when: unit '
             'tests pass and FSST-compressed storage scans decompress.'),
            ('E03.26', 'Nested vectors: LIST, ARRAY, STRUCT, MAP and UNION', F, 'p1',
             'Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 2390-2905 of the '
             'file: ListVector Reserve/Append/PushBack/consecutive child lists, ArrayVector fixed-size children, '
             'StructVector entries, MapVector keys/values and CheckMapValidity (duplicate and NULL keys with '
             'their errors), UnionVector tags and members with CheckUnionValidity. Depends on: E03.23. Tests: '
             'test/sql/types/list, test/sql/types/struct, test/sql/types/map, test/sql/types/union. Done when: unit '
             'tests pass for each accessor.'),
            ('E03.27', 'Vector serialization', F, 'p1',
             'Upstream: src/common/types/vector.cpp. Loup: source/common/types/vector.loup. Lines 1275-1580 of the '
             'file: Serialize and Deserialize of a vector (validity, fixed-width data, strings, nested children, '
             'compressed serialization flag), used by the WAL, constant segments and plan serialization: bytes '
             'equal the reference\'s. Depends on: E03.23, E02.s4. Done when: WAL bytes for appends of every type '
             'equal the reference\'s (E00.s2).'),
            ('E03.28', 'Vector verification and debug vector modes', F, 'p2',
             'Upstream: src/common/types/vector.cpp, src/function/table/system/test_vector_types.cpp. Loup: '
             'source/common/types/vector.loup, source/function/table/system/test_vector_types.loup. Lines '
             '1580-2003 of the file: Vector::Verify (UTF-8, maps, unions, variants, list offsets), the debug '
             'transforms to dictionary and nested shuffling used by the verify_vector test configs, and the '
             'test_vector_types() table function that emits each type in every vector form. Tests: '
             'test/sql/vector_types. Done when: test/sql/vector_types passes and the verify_vector configs run.'),
            ('E03.29', 'DataChunk', F, 'p1',
             'Upstream: src/common/types/data_chunk.cpp. Loup: source/common/types/data_chunk.loup. Initialize '
             'from types and a cache, Reset, Reference, Move, Copy (with selection), Split and Fuse, Append, '
             'Flatten, Slice, Hash, ToUnifiedFormat, Serialize/Deserialize, Verify, ToString; capacity '
             'STANDARD_VECTOR_SIZE. Depends on: E03.23. Done when: unit tests pass and a DataChunk converts to and '
             'from a runtime table batch through the adapter.'),
            ('E03.30', 'List segments for list-building aggregates', F, 'p2',
             'Upstream: src/common/types/list_segment.cpp, src/include/duckdb/common/types/list_segment.hpp. Loup: '
             'source/common/types/list_segment.loup. Linked segments of growing capacity per type (primitive, '
             'string, list, array, struct) that the LIST() aggregate and friends append to, then BuildListVector. '
             'Depends on: E03.26, E02.s1. Tests: test/sql/aggregate/aggregates/test_list_aggregate_function.test_slow. '
             'Done when: it passes with E19\'s list aggregate.'),
        ]},
        {"key": 'E03.s6', "title": 'GEOMETRY and VARIANT', "items": [
            ('E03.31', 'GEOMETRY: WKB and WKT', F, 'p2',
             'Upstream: src/common/types/geometry.cpp, src/include/duckdb/common/types/geometry.hpp. Loup: '
             'source/common/types/geometry.loup. Lines 1-1270 of the file: the GEOMETRY value is WKB; blob '
             'readers and writers with byte-order handling, WKT parsing (incl. Z, M, ZM and EMPTY) and printing '
             'with upstream\'s number formatting, WKB validation and normalisation (FromBinary strict and lax), '
             'geometry type, vertex type and extent computation. Tests: test/sql/types/geo. Done when: WKT round '
             'trips equal the reference\'s text for the geo test corpus.'),
            ('E03.32', 'GEOMETRY: shredded (vectorized) storage form', F, 'p2',
             'Upstream: src/common/types/geometry.cpp. Loup: source/common/types/geometry.loup. Lines 1270-2374 of '
             'the file: conversion between WKB and the shredded STRUCT/LIST layouts per geometry type (points, '
             'linestrings, polygons, multi-geometries) used by storage and Parquet geometry columns. Depends on: '
             'E03.31, E03.26. Done when: shredding round-trips the corpus bit for bit.'),
            ('E03.33', 'GEOMETRY: legacy spatial-extension format', F, 'p3',
             'Upstream: src/common/types/geometry.cpp. Loup: source/common/types/geometry.loup. Lines 2374-2924 of '
             'the file: reading and writing the spatial extension\'s older in-memory geometry format (header, '
             'bounding box as floats rounded outward) for compatibility casts. Depends on: E03.31. Done when: '
             'unit tests with blobs produced by the reference pass.'),
            ('E03.34', 'GEOMETRY coordinate reference systems', F, 'p2',
             'Upstream: src/common/types/geometry_crs.cpp, src/include/duckdb/common/types/geometry_crs.hpp. Loup: '
             'source/common/types/geometry_crs.loup. WKT2:2019 parsing, PROJJSON parsing (yyjson upstream, here '
             'the runtime JSON library), AUTH:CODE, identifying a CRS, its serialization in the type info, and the '
             'CRS manager that resolves names through duckdb_coordinate_systems (E06). Depends on ask A2. Depends '
             'on: E06. Tests: test/sql/types/geo/geometry_crs.test. Done when: it passes unchanged.'),
            ('E03.35', 'VARIANT values and vectors', F, 'p2',
             'Upstream: src/common/types/variant/variant.cpp, src/common/types/variant/variant_value.cpp, '
             'src/common/types/variant/variant_value_convert.cpp, src/include/duckdb/common/types/variant.hpp, '
             'src/include/duckdb/common/types/variant_value.hpp, '
             'src/include/duckdb/common/types/variant_visitor.hpp. Loup: source/common/types/variant/. The '
             'VARIANT physical layout (keys, children, values, typed data as nested lists in a struct), the '
             'unified reader, VariantValue trees built from values and written to VARIANT vectors with key '
             'deduplication, conversion to Value and to JSON (yyjson upstream, the runtime JSON writer here). '
             'Depends on ask A2. Tests: test/sql/types/variant. Done when: unit tests round-trip values through '
             'VARIANT and the variant casts (E18) build on it.'),
        ]},
        {"key": 'E03.s7', "title": 'Tests and measurement', "items": [
            ('E03.36', 'Unit tests for types and vectors', T, 'p2',
             'Loup: tests/unit/types/. Value round trips per type, hugeint/uhugeint/decimal edges, date and '
             'timestamp conversions at the range limits, vector-form transitions, validity and selection '
             'operations, serialization byte fixtures captured from the reference. Done when: green in CI, also in '
             'the vector_size 512 build.'),
            ('E03.37', 'test_all_types() parity', T, 'p2',
             'Upstream: src/function/table/system/test_all_types.cpp. Loup: '
             'source/function/table/system/test_all_types.loup. The table function with the min, max and NULL '
             'row of every type (and the use_large_enum and use_large_bignum options); it seeds many suites. '
             'Tests: test/sql/types/test_all_types.test_slow. Done when: SELECT * FROM test_all_types() renders '
             'identically to the reference, row for row.'),
            ('E03.38', 'Numeric type suites pass unchanged', T, 'p1',
             'Tests: test/sql/types/numeric, test/sql/types/float, test/sql/types/decimal, test/sql/types/hugeint, '
             'test/sql/types/uhugeint, test/sql/types/unsigned, test/sql/overflow. 78 files plus 7 overflow files; '
             'casts and arithmetic come from E04 and E18, float printing from E32. Depends on: E04, E18, E32. Done '
             'when: all pass under the Loup runner as on the reference baseline.'),
            ('E03.39', 'Temporal type suites pass unchanged', T, 'p1',
             'Tests: test/sql/types/date, test/sql/types/time, test/sql/types/timestamp, test/sql/types/interval, '
             'test/sql/types/test_date_cast.test. 42 + 1 files. Depends on: E18, E31. Done when: all pass under the '
             'Loup runner as on the reference baseline.'),
            ('E03.40', 'String, blob, bit, UUID and bignum suites pass unchanged', T, 'p1',
             'Tests: test/sql/types/string, test/sql/types/blob, test/sql/types/bit, test/sql/types/uuid, '
             'test/sql/types/bignum. 33 files. Depends on: E18. Done when: all pass under the Loup runner as on the '
             'reference baseline.'),
            ('E03.41', 'Nested type suites pass unchanged', T, 'p1',
             'Tests: test/sql/types/list, test/sql/types/struct, test/sql/types/map, test/sql/types/union, '
             'test/sql/types/nested, test/sql/vector_types. 203 + 2 files; many also need storage (E13), '
             'unnest (E20) and list functions (E18). Depends on: E13, E18, E20. Done when: all pass under the '
             'Loup runner as on the reference baseline.'),
            ('E03.42', 'Enum, NULL, alias and type-level suites pass unchanged', T, 'p1',
             'Tests: test/sql/types/enum, test/sql/types/null, test/sql/types/alias, test/sql/types/type, '
             'test/sql/types/test_null_type.test, test/sql/types/test_typeof.test, '
             'test/sql/types/test_user_type_errors_18452.test. 36 + 3 files. Depends on: E06. Done when: all pass '
             'under the Loup runner as on the reference baseline.'),
            ('E03.43', 'GEOMETRY and VARIANT suites pass unchanged', T, 'p2',
             'Tests: test/sql/types/geo, test/sql/types/variant. 28 + 8 files; the variant_vector test config '
             'too. Depends on: E13, E18. Done when: all pass under the Loup runner as on the reference baseline, '
             'also under test/configs/variant_vector.json.'),
            ('E03.44', 'Performance: type conversions against the reference', T, 'p3',
             'Loup: tools/bench. benchmark/micro/cast/cast_int_string.benchmark, '
             'benchmark/micro/cast/cast_string_int.benchmark, benchmark/micro/cast/cast_date_string.benchmark, '
             'benchmark/micro/cast/cast_timestamp_string.benchmark, '
             'benchmark/micro/cast/cast_hugeint_string.benchmark, benchmark/micro/cast/cast_string_hugeint.benchmark, '
             'benchmark/micro/nulls/null_addition.benchmark, benchmark/micro/list/list_value.benchmark: '
             'they exercise vector access, validity and per-type conversion. Depends on: E35. Done when: each is '
             'within 2x of the reference build on the same machine and thread count.'),
            ('E03.45', 'Native leak check of vectors and chunks', T, 'p3',
             'Loup: tests/unit/types/. 10^6 chunks created, sliced, dictionary-wrapped, flattened and reset through '
             'a VectorCache, with strings and nested types, hold steady memory under tools/leakcheck. Depends on: '
             'E35. Done when: no growth is reported.'),
        ]},
    ],
}
