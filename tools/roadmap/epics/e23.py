"""E23 Parquet extension: Thrift codec, reader, writer (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E23', "title": 'E23 Parquet extension: Thrift codec, reader, writer',
    "start": '2027-10-04', "end": '2028-05-26',
    "segments": [
        {"key": 'E23.s1', "title": 'Design, Thrift codec and Parquet format types', "items": [
            ('E23.1', 'Loup design: Parquet reader and writer architecture', T, 'p1',
             'Upstream: extension/parquet/include/column_reader.hpp, extension/parquet/include/column_writer.hpp, '
             'extension/parquet/include/parquet_reader.hpp, extension/parquet/include/parquet_writer.hpp. '
             'Loup: source/extension/parquet/. '
             'Decide how the C++ template families (TemplatedColumnReader<VALUE, CONVERSION>, '
             'CallbackColumnReader<PARQUET, DUCKDB, FUNC>, StandardColumnWriter<SRC, TGT, OP>, '
             'NumericStatisticsState<SRC, T, OP>) become Loup generics that still lower to tight per-type loops, and '
             'how the virtual ColumnReader and ColumnWriter trees become Loup interfaces. Fix the ownership of page '
             'and dictionary buffers (strings longer than 12 bytes point into them), bounds-checked ByteBuffer reads '
             'without a check per value in hot loops, how readers fill E03 vectors over runtime tables (ask A1), '
             'and the threading model of the scan (row groups as parallel scan units, one file handle per reader). '
             'Depends on: E03, E09, E21. '
             'Done when: the design note is reviewed and a prototype INTEGER/VARCHAR reader built on it reads '
             'data/parquet-testing/lineitem-top10000.gzip.parquet with results equal to the reference.'),
            ('E23.2', 'Thrift compact protocol codec in Loup (replaces third_party/thrift)', F, 'p1',
             'Upstream: third_party/thrift/. '
             'Loup: source/lib/thrift/compact_protocol.loup. '
             'Replaces the Thrift C++ library: only the compact protocol over an in-memory or file transport, no '
             'binary protocol and no RPC. Zigzag varints, short and long field headers (field-id deltas), booleans '
             'folded into the field type nibble, list/set/map headers, skip() of unknown fields and nested structs, '
             'string and container size limits and the recursion limit of 64, with TProtocolException messages '
             'that reach DuckDB errors unchanged. '
             'Depends on: E02. '
             'Tests: test/parquet/invalid_parquet.test, test/parquet/parquet_fuzzer_issues.test, '
             'test/sql/copy/parquet/afl.test. '
             'Done when: tests/unit/parquet/thrift encodes and decodes every compact-protocol type against byte '
             'vectors produced by the reference build, and the named tests pass unchanged.'),
            ('E23.3', 'Parquet format types generated from parquet.thrift (generated)', F, 'p1',
             'Upstream: third_party/parquet/. '
             'Loup: source/extension/parquet/format/parquet_types.loup. '
             'Generated, not hand-ported: a generator (tools/gen/thrift_to_loup.py) reads '
             'third_party/parquet/parquet.thrift (1,326 lines) and emits Loup structs, unions and enums with isset '
             'flags, read and write over E23.2, and printTo strings identical to the Thrift-generated code '
             '(parquet_metadata() and error messages print them). This replaces parquet_types.cpp and '
             'parquet_types.h (13.4k generated lines). Fields are written in field-id order as the Thrift '
             'generator does; unknown fields are skipped on read. '
             'Depends on: E00, E23.2. '
             'Done when: FileMetaData, PageHeader, BloomFilterHeader and FileCryptoMetaData of every file in '
             'data/parquet-testing decode, and re-encoding a footer written by the reference yields identical bytes.'),
            ('E23.4', 'Thrift file transport, read-ahead buffers and prefetching', F, 'p1',
             'Upstream: extension/parquet/include/thrift_tools.hpp, extension/parquet/include/resizable_buffer.hpp. '
             'Loup: source/extension/parquet/thrift_tools.loup, source/extension/parquet/resizable_buffer.loup. '
             'ThriftFileTransport over the caching file handle: ReadHead registration and merging of nearby ranges, '
             'prefetch of whole column chunks of a row group, the settings disable_parquet_prefetching and '
             'prefetch_all_parquet_files; ByteBuffer and ResizeableBuffer with checked reads that raise the '
             'reference\'s "Out of buffer" errors on truncated data. '
             'Depends on: E01, E02. '
             'Tests: test/parquet/prefetching.test. '
             'Done when: prefetching.test passes and, with file-handle logging on, reading lineitem from Parquet '
             'issues the same number of read requests as the reference.'),
        ]},
        {"key": 'E23.s2', "title": 'Decoding: levels, encodings and the column reader core', "items": [
            ('E23.5', 'RLE/bit-packing hybrid and bit unpacking', F, 'p1',
             'Upstream: extension/parquet/include/decode_utils.hpp, extension/parquet/include/parquet_rle_bp_decoder.hpp, '
             'extension/parquet/include/parquet_rle_bp_encoder.hpp, extension/parquet/decoder/rle_decoder.cpp. '
             'Loup: source/extension/parquet/decode_utils.loup, source/extension/parquet/rle_bp.loup, '
             'source/extension/parquet/decoder/rle_decoder.loup. '
             'Bit unpacking for widths 0 to 64 (aligned groups through the E14 bitpacking primitives, the tail one '
             'value at a time), ULEB128 and zigzag varints, the hybrid run decoder used for definition and repetition '
             'levels, dictionary indices and RLE boolean pages, and the encoder producing the same run boundaries as '
             'upstream (byte compatibility). Widths above the maximum raise the reference\'s error text. '
             'Depends on: E14. '
             'Tests: test/parquet/corrupted_bitwidth.test, test/sql/copy/parquet/rle_bool.test. '
             'Done when: unit tests in tests/unit/parquet/rle round-trip against reference byte vectors and the '
             'named tests pass unchanged.'),
            ('E23.6', 'Dictionary decoder and filtering on the dictionary', F, 'p1',
             'Upstream: extension/parquet/decoder/dictionary_decoder.cpp. '
             'Loup: source/extension/parquet/decoder/dictionary_decoder.loup. '
             'PLAIN_DICTIONARY and RLE_DICTIONARY pages: the dictionary page becomes a reusable DuckDB dictionary '
             'vector so pages emit dictionary vectors without copying; table filters are evaluated once on the '
             'dictionary and rows whose index fails are skipped; out-of-range indices raise the reference error. '
             'Depends on: E03, E23.5. '
             'Tests: test/sql/copy/parquet/alltypes-dictionaries.test, '
             'test/sql/copy/parquet/parquet_fixed_length_blob_dict.test, '
             'test/parquet/constant_dictionary_vector_parquet.test, '
             'test/parquet/constant_dictionary_vector_parquet.test_slow. '
             'Done when: the named tests pass unchanged.'),
            ('E23.7', 'Delta and byte-stream-split decoders', F, 'p1',
             'Upstream: extension/parquet/decoder/delta_binary_packed_decoder.cpp, '
             'extension/parquet/decoder/delta_length_byte_array_decoder.cpp, '
             'extension/parquet/decoder/delta_byte_array_decoder.cpp, extension/parquet/include/parquet_dbp_decoder.hpp, '
             'extension/parquet/decoder/byte_stream_split_decoder.cpp, extension/parquet/include/parquet_bss_decoder.hpp. '
             'Loup: source/extension/parquet/decoder/. '
             'DELTA_BINARY_PACKED (blocks, miniblocks, per-miniblock bit widths, int32 wrap-around), '
             'DELTA_LENGTH_BYTE_ARRAY, DELTA_BYTE_ARRAY (prefix plus suffix, also for FIXED_LEN_BYTE_ARRAY and UUID), '
             'BYTE_STREAM_SPLIT for FLOAT, DOUBLE and fixed-width types; skipping inside each encoding. '
             'Depends on: E23.5. '
             'Tests: test/parquet/delta_encoding, test/sql/copy/parquet/delta_byte_array.test, '
             'test/sql/copy/parquet/byte_stream_split.test, test/parquet/dbp_small_decimal.test, '
             'test/sql/copy/parquet/parquet_encoding_skip.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.8', 'ColumnReader core: pages, levels, decompression and skipping', F, 'p1',
             'Upstream: extension/parquet/column_reader.cpp. '
             'Loup: source/extension/parquet/column_reader.loup. '
             'The page loop: page headers, dictionary pages, DATA_PAGE and DATA_PAGE_V2 (levels stored uncompressed, '
             'is_compressed flag), definition and repetition levels, pending skips, page skipping from page '
             'statistics, encrypted page reads (E23.36) and the CreateReader dispatch per logical type. Page '
             'decompression through the runtime codecs: GZIP, SNAPPY, ZSTD, LZ4_RAW and BROTLI only; any other codec '
             '(including legacy LZ4) raises "Unsupported compression codec ... Supported options are uncompressed, '
             'brotli, gzip, lz4_raw, snappy or zstd" with the Thrift enum name. '
             'Depends on: E29, ask A3, E23.3, E23.4, E23.5. '
             'Tests: test/parquet/test_parquet_reader_compression.test, test/parquet/concatenated_gzip_members.test, '
             'test/parquet/parquet_null_compressed_materialization.test_slow, '
             'test/sql/copy/parquet/test_parquet_gzip.test, test/sql/copy/parquet/parquet_zstd.test. '
             'Done when: the named tests pass unchanged.'),
        ]},
        {"key": 'E23.s3', "title": 'Column readers per type', "items": [
            ('E23.9', 'Numeric, boolean and null column readers', F, 'p1',
             'Upstream: extension/parquet/include/reader/templated_column_reader.hpp, '
             'extension/parquet/include/reader/callback_column_reader.hpp, '
             'extension/parquet/include/reader/boolean_column_reader.hpp, '
             'extension/parquet/include/reader/null_column_reader.hpp. '
             'Loup: source/extension/parquet/reader/. '
             'PLAIN decoding of INT32, INT64, FLOAT and DOUBLE into every DuckDB integer width (signed and unsigned '
             'from converted and logical types), the callback reader that converts each value, bit-packed PLAIN '
             'booleans and RLE booleans, and all-NULL columns; plain skip for each. '
             'Depends on: E23.8. '
             'Tests: test/sql/copy/parquet/parquet_nan.test, test/sql/copy/parquet/test_parquet_null.test, '
             'test/sql/copy/parquet/test_parquet_scan.test, test/sql/copy/parquet/parquet2.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.10', 'Temporal and FLOAT16 conversions', F, 'p1',
             'Upstream: extension/parquet/parquet_timestamp.cpp, extension/parquet/parquet_float16.cpp. '
             'Loup: source/extension/parquet/parquet_timestamp.loup, source/extension/parquet/parquet_float16.loup. '
             'INT96 Impala timestamps (Julian day plus nanoseconds), TIMESTAMP in millis, micros and nanos with '
             'isAdjustedToUTC selecting TIMESTAMP WITH TIME ZONE, TIME, TIME_NS and TIMETZ in each unit, DATE, and '
             'FLOAT16 to FLOAT including subnormals, infinities and NaN; out-of-range values fail as in the reference. '
             'Depends on: E03, E23.9. '
             'Tests: test/parquet/timens_parquet.test, test/parquet/timetz_parquet.test, '
             'test/sql/copy/parquet/timetz_parquet.test, test/sql/copy/parquet/timestamp_s.test, '
             'test/sql/copy/parquet/timezone.test, test/sql/copy/parquet/parquet_arrow_timestamp.test, '
             'test/sql/copy/parquet/parquet_pandas_date.test, test/sql/copy/parquet/float16.test, '
             'test/sql/copy/parquet/hive_timestamps.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.11', 'Decimal, interval and UUID readers', F, 'p1',
             'Upstream: extension/parquet/reader/decimal_column_reader.cpp, '
             'extension/parquet/include/parquet_decimal_utils.hpp, '
             'extension/parquet/include/reader/interval_column_reader.hpp, '
             'extension/parquet/include/reader/uuid_column_reader.hpp. '
             'Loup: source/extension/parquet/reader/. '
             'DECIMAL from INT32, INT64, FIXED_LEN_BYTE_ARRAY and BYTE_ARRAY (big-endian two\'s complement of any '
             'length) into int16 to hugeint, and into DOUBLE when the precision exceeds 38; the 12-byte INTERVAL '
             '(months, days, milliseconds); 16-byte UUID. '
             'Depends on: E03, E23.9. '
             'Tests: test/sql/copy/parquet/test_parquet_decimal.test, test/sql/copy/parquet/bigdecimal.test, '
             'test/sql/copy/parquet/decimal_filter.test, test/sql/copy/parquet/fixed.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.12', 'String and blob reader', F, 'p1',
             'Upstream: extension/parquet/reader/string_column_reader.cpp. '
             'Loup: source/extension/parquet/reader/string_column_reader.loup. '
             'BYTE_ARRAY and FIXED_LEN_BYTE_ARRAY into VARCHAR or BLOB: UTF-8 verification with the reference error '
             'text, binary_as_string, strings that reference the page buffer instead of copying (the buffer stays '
             'alive with the vector), embedded NUL bytes. '
             'Depends on: E03, E23.8. '
             'Tests: test/sql/copy/parquet/parquet_blob.test, test/sql/copy/parquet/parquet_blob_string.test, '
             'test/sql/copy/parquet/parquet2strings.test, test/sql/copy/parquet/parquet_nullbyte.test, '
             'test/parquet/parquet_long_string_stats.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.13', 'List and struct readers', F, 'p1',
             'Upstream: extension/parquet/reader/list_column_reader.cpp, '
             'extension/parquet/reader/struct_column_reader.cpp. '
             'Loup: source/extension/parquet/reader/list_column_reader.loup, '
             'source/extension/parquet/reader/struct_column_reader.loup. '
             'Lists assembled from repetition levels (three-level, legacy two-level and repeated-field layouts, '
             'MAP as a list of key/value structs), NULL versus empty lists, struct children kept aligned, struct '
             'skipping and projection pushdown into struct fields. '
             'Depends on: E23.8. '
             'Tests: test/sql/copy/parquet/parquet_list.test, test/sql/copy/parquet/test_parquet_nested.test, '
             'test/sql/copy/parquet/struct_column_reader_skip.test, '
             'test/sql/copy/parquet/struct_skip_pushdown_null.test, '
             'test/sql/copy/parquet/parquet_1618_struct_strings.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.14', 'Column schema, expression and virtual-column readers', F, 'p1',
             'Upstream: extension/parquet/parquet_column_schema.cpp, extension/parquet/reader/expression_column_reader.cpp, '
             'extension/parquet/reader/row_number_column_reader.cpp. '
             'Loup: source/extension/parquet/parquet_column_schema.loup, source/extension/parquet/reader/. '
             'The ParquetColumnSchema tree (max define and repeat levels, type info, field ids), the expression '
             'reader that applies casts while reading (schema evolution and the schema parameter), and the '
             'file_row_number virtual column. '
             'Depends on: E23.8. '
             'Tests: test/sql/copy/parquet/parquet_row_number.test, test/sql/copy/parquet/parquet_virtual_columns.test, '
             'test/sql/copy/parquet/parquet_virtual_file_row_number.test, '
             'test/sql/copy/parquet/parquet_schema_evolution.test. '
             'Done when: the named tests pass unchanged.'),
        ]},
        {"key": 'E23.s4', "title": 'File reader, read_parquet, statistics and metadata', "items": [
            ('E23.15', 'ParquetReader: footer, schema derivation and type mapping (single file of 1,618 lines)', F, 'p1',
             'Upstream: extension/parquet/parquet_reader.cpp. '
             'Loup: source/extension/parquet/parquet_reader.loup. '
             'One upstream file; its scan half is E23.16. Here: footer parsing (PAR1 and PARE magic, footer length '
             'checks, with the reference error for each corrupt layout in test/sql/copy/parquet/broken), and the '
             'Parquet schema tree to DuckDB types: converted and logical types, legacy list and map layouts, INT96, '
             'decimals, unsigned, UUID, JSON, ENUM, GEOMETRY and VARIANT detection, duplicate and case-insensitive '
             'names, field ids. '
             'Depends on: E23.3, E23.14. '
             'Tests: test/sql/copy/parquet/broken_parquet.test, test/sql/copy/parquet/test_parquet_duplicate_columns.test, '
             'test/sql/copy/parquet/parquet_13053_duplicate_column_names.test, '
             'test/sql/copy/parquet/enum_converted_type.test, test/sql/copy/parquet/incorrect_converted_type.test, '
             'test/parquet/test_parquet_schema.test, test/sql/copy/parquet/parquet_schema_num_children_fix.test, '
             'test/parquet/test_legacy_empty_pandas_parquet.test. '
             'Done when: the named tests pass unchanged and DESCRIBE of every file in data/parquet-testing equals '
             'the reference.'),
            ('E23.16', 'ParquetReader scan: row groups, filter pushdown, prefetch and metadata cache', F, 'p1',
             'Upstream: extension/parquet/parquet_file_metadata_cache.cpp, extension/parquet/include/parquet_reader.hpp. '
             'Loup: source/extension/parquet/parquet_reader.loup, source/extension/parquet/parquet_file_metadata_cache.loup. '
             'The scan half of parquet_reader.cpp (its lines are counted in E23.15): row-group selection and pruning '
             'by statistics and bloom filters, adaptive filter order, late materialisation, the per-chunk Scan loop, '
             'partition statistics, string and float filter checks; the metadata cache (parquet_metadata_cache, '
             'invalidated when the file changes). '
             'Depends on: E23.15, E23.17, E09. '
             'Tests: test/sql/copy/parquet/test_parquet_filter_pushdown.test, '
             'test/sql/copy/parquet/parquet_expression_filter.test, '
             'test/sql/copy/parquet/parquet_late_materialization.test, test/sql/copy/parquet/parquet_metadata_cache.test, '
             'test/sql/copy/parquet/parquet_glob_cache.test, test/sql/copy/parquet/parquet_filter_bug1391.test, '
             'test/sql/copy/parquet/test_parallel_many_row_groups.test, test/sql/copy/parquet/parquet_count_star.test, '
             'test/sql/copy/parquet/parquet_parallel_limit.test_slow. '
             'Done when: the named tests pass unchanged.'),
            ('E23.17', 'Statistics: Parquet min/max to DuckDB statistics', F, 'p1',
             'Upstream: extension/parquet/parquet_statistics.cpp. '
             'Loup: source/extension/parquet/parquet_statistics.loup. '
             'Statistics (min_value/max_value and the legacy min/max with their sort order, null_count) per type into '
             'DuckDB statistics; stats that the reference distrusts are dropped (legacy signed-order strings, NaN in '
             'float stats, invalid UTF-8); shredded VARIANT statistics. The bloom-filter half of this file is E23.18. '
             'Depends on: E14, E23.15. '
             'Tests: test/sql/copy/parquet/test_parquet_stats.test, test/sql/copy/parquet/parquet_stats.test, '
             'test/sql/copy/parquet/corrupt_stats.test, test/sql/copy/parquet/parquet_corrupt_stats.test, '
             'test/sql/copy/parquet/parquet_no_stats.test, test/sql/copy/parquet/invalid_utf8_stats.test, '
             'test/sql/copy/parquet/timestamp_ms_stats.test, test/sql/copy/parquet/copy_ninf_stats.test, '
             'test/sql/copy/parquet/shredded_variant_stats.test, test/parquet/parquet_stats_function.test, '
             'test/parquet/min_max_long_varchar_22515.test, test/sql/copy/parquet/multi_file. '
             'Done when: the named tests pass unchanged.'),
            ('E23.18', 'Bloom filters: split-block filters, XXH64, probing and writing', F, 'p1',
             'Upstream: extension/parquet/include/parquet_statistics.hpp. '
             'Loup: source/extension/parquet/parquet_bloom_filter.loup, source/lib/xxhash/xxh64.loup. '
             'ParquetBloomFilter (split-block, 8 salts, 32-byte blocks): reading BloomFilterHeader and bitset, '
             'probing equality and IN filters with XXH64 of the PLAIN encoding of the constant, sizing from '
             'bloom_filter_false_positive_ratio, writing (write_bloom_filter; never for encrypted files), and '
             'parquet_bloom_probe. Upstream takes XXH64 from the bundled zstd; here it comes from the runtime\'s '
             'zstd if A3 exposes it, otherwise a small Loup port in source/lib/xxhash. '
             'Depends on: E23.17, E23.28. '
             'Tests: test/sql/copy/parquet/bloom_filters.test. '
             'Done when: bloom_filters.test passes unchanged and bloom filters written by Loup are bit-identical '
             'to the reference\'s for the same data.'),
            ('E23.19', 'read_parquet: multi-file integration, options and serialization', F, 'p1',
             'Upstream: extension/parquet/parquet_multi_file_info.cpp, extension/parquet/serialize_parquet.cpp. '
             'Loup: source/extension/parquet/parquet_multi_file_info.loup, source/extension/parquet/serialize_parquet.loup. '
             'read_parquet and parquet_scan over the E21 multi-file reader: the options binary_as_string, '
             'file_row_number, schema, encryption_config, can_have_nan, explicit_cardinality, union_by_name, '
             'hive_partitioning and filename; schema unification across files, virtual and row-id columns, '
             'partition statistics, cardinality and progress. serialize_parquet.cpp is generated upstream by '
             'scripts/generate_serialization.py; here by the E00 generator. '
             'Depends on: E21, E00, E23.16. '
             'Tests: test/sql/copy/parquet/read_parquet_parameter.test, test/sql/copy/parquet/parquet_union_by_name.test, '
             'test/sql/copy/parquet/parquet_hive.test, test/sql/copy/parquet/parquet_hive2.test, '
             'test/sql/copy/parquet/parquet_hive_empty.test, test/sql/copy/parquet/parquet_hive_null.test, '
             'test/sql/copy/parquet/parquet_filename.test, test/sql/copy/parquet/parquet_filename_filter.test, '
             'test/parquet/test_filename_column.test, test/sql/copy/parquet/parquet_glob.test_slow, '
             'test/sql/copy/parquet/union_by_name_hive_partitioning.test, '
             'test/sql/copy/parquet/recursive_parquet_union_by_name.test, '
             'test/sql/copy/parquet/multi_file_conversion_error.test, test/sql/copy/parquet/attach_parquet.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.20', 'Parquet metadata table functions', F, 'p1',
             'Upstream: extension/parquet/parquet_metadata.cpp. '
             'Loup: source/extension/parquet/parquet_metadata.loup. '
             'parquet_metadata, parquet_schema, parquet_kv_metadata, parquet_file_metadata, parquet_bloom_probe and '
             'parquet_full_metadata: the same columns, column order and string renderings (Thrift printTo of '
             'enums, logical types and statistics, geospatial bbox and types). '
             'Depends on: E23.15, E23.18, E20. '
             'Tests: test/sql/copy/parquet/parquet_metadata.test, test/sql/copy/parquet/file_metadata.test, '
             'test/sql/copy/parquet/metadata_full.test, test/sql/copy/parquet/kv_metadata.test, '
             'test/sql/copy/parquet/parquet_metadata_blob.test, test/sql/copy/parquet/describe_parquet.test, '
             'test/sql/copy/parquet/parquet_metadata_glob.test_slow. '
             'Done when: the named tests pass unchanged.'),
        ]},
        {"key": 'E23.s5', "title": 'Writer', "items": [
            ('E23.21', 'ColumnWriter core: levels, writer dispatch and page compression', F, 'p1',
             'Upstream: extension/parquet/column_writer.cpp. '
             'Loup: source/extension/parquet/column_writer.loup. '
             'Creation of the writer tree per DuckDB type, definition and repetition levels for nested data, NULL '
             'handling, NaN-equal float wrappers for dictionary hashing, and page compression with the runtime codecs '
             '(SNAPPY default, GZIP, ZSTD with compression_level, LZ4_RAW, BROTLI) producing the same bytes as the '
             'reference\'s bundled libraries at the same settings. '
             'Depends on: E29, ask A3, E23.3, E23.5. '
             'Tests: test/sql/copy/parquet/parquet_write_codecs.test, '
             'test/sql/copy/parquet/writer/parquet_write_compression_level.test, '
             'test/sql/copy/parquet/writer/parquet_zstd_sequence.test_slow. '
             'Done when: the named tests pass unchanged and every codec\'s output is byte-identical to the reference.'),
            ('E23.22', 'Encoders: delta binary packed, delta length byte array, byte stream split', F, 'p1',
             'Upstream: extension/parquet/include/parquet_dbp_encoder.hpp, extension/parquet/include/parquet_dlba_encoder.hpp, '
             'extension/parquet/include/parquet_bss_encoder.hpp. '
             'Loup: source/extension/parquet/encoder/. '
             'DELTA_BINARY_PACKED (the reference\'s block and miniblock sizes, min-delta and per-miniblock bit-width '
             'selection), DELTA_LENGTH_BYTE_ARRAY and BYTE_STREAM_SPLIT, byte-identical to the reference. '
             'Depends on: E23.5. '
             'Tests: test/parquet/bss_roundtrip.test_slow, test/parquet/dbp_small_decimal.test. '
             'Done when: unit tests in tests/unit/parquet/encoders match reference bytes and the named tests pass.'),
            ('E23.23', 'Primitive column writer: pages, dictionary pages, data page v1 and v2', F, 'p1',
             'Upstream: extension/parquet/writer/primitive_column_writer.cpp. '
             'Loup: source/extension/parquet/writer/primitive_column_writer.loup. '
             'Page splitting at the reference\'s page size limit, page headers with CRC absent as upstream, '
             'dictionary page flush, DATA_PAGE versus DATA_PAGE_V2 (parquet_version V1/V2), column chunk metadata '
             '(offsets, sizes, encodings list and encoding stats). '
             'Depends on: E23.21. '
             'Tests: test/parquet/parquet_version.test, test/sql/copy/parquet/writer/row_group_size_bytes.test, '
             'test/sql/copy/parquet/writer/parquet_large_blobs.test_slow. '
             'Done when: the named tests pass unchanged.'),
            ('E23.24', 'Typed column writer: per-type write operators and encoding choice', F, 'p1',
             'Upstream: extension/parquet/include/writer/templated_column_writer.hpp, '
             'extension/parquet/include/writer/parquet_write_operators.hpp. '
             'Loup: source/extension/parquet/writer/templated_column_writer.loup, '
             'source/extension/parquet/writer/parquet_write_operators.loup. '
             'StandardColumnWriter: dictionary building bounded by dictionary_size_limit, '
             'string_dictionary_page_size_limit and dictionary_compression_ratio_threshold, then the fallback '
             'encoding per type and Parquet version (PLAIN, DELTA_BINARY_PACKED, DELTA_LENGTH_BYTE_ARRAY, '
             'BYTE_STREAM_SPLIT); operators for integers, hugeint and uhugeint, floats, timestamps (s, ms, ns), '
             'TIMETZ, INTERVAL, UUID, strings, blobs and geometry WKB. '
             'Depends on: E23.22, E23.23. '
             'Tests: test/sql/copy/parquet/dictionary_compression_ratio_threshold.test, '
             'test/sql/copy/parquet/writer/parquet_write_hugeint.test, test/sql/copy/parquet/writer/parquet_write_uhugeint.test, '
             'test/sql/copy/parquet/writer/parquet_write_interval.test, test/sql/copy/parquet/writer/parquet_write_uuid.test, '
             'test/sql/copy/parquet/writer/parquet_write_timestamp.test, test/sql/copy/parquet/writer/parquet_write_date.test, '
             'test/sql/copy/parquet/writer/parquet_write_signed.test, test/sql/copy/parquet/writer/parquet_write_unsigned.test, '
             'test/sql/copy/parquet/writer/parquet_write_strings.test, test/sql/copy/parquet/writer/parquet_write_strings_v1.test, '
             'test/sql/copy/parquet/writer/parquet_write_string_distinct.test, '
             'test/sql/copy/parquet/writer/parquet_timetz_roundtrip.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.25', 'Boolean, decimal and enum writers', F, 'p1',
             'Upstream: extension/parquet/writer/boolean_column_writer.cpp, extension/parquet/writer/decimal_column_writer.cpp, '
             'extension/parquet/writer/enum_column_writer.cpp. '
             'Loup: source/extension/parquet/writer/. '
             'Bit-packed booleans, DECIMAL as INT32/INT64 or FIXED_LEN_BYTE_ARRAY by width, ENUM as a dictionary of '
             'the enum strings. '
             'Depends on: E23.23. '
             'Tests: test/sql/copy/parquet/writer/parquet_write_booleans.test, '
             'test/sql/copy/parquet/writer/parquet_write_decimals.test, test/sql/copy/parquet/writer/parquet_write_enums.test, '
             'test/sql/copy/parquet/parquet_enum_test.test, test/sql/copy/parquet/writer/list_of_bools.test_slow. '
             'Done when: the named tests pass unchanged.'),
            ('E23.26', 'List, array and struct writers', F, 'p1',
             'Upstream: extension/parquet/writer/list_column_writer.cpp, extension/parquet/writer/array_column_writer.cpp, '
             'extension/parquet/writer/struct_column_writer.cpp. '
             'Loup: source/extension/parquet/writer/. '
             'Three-level list layout, MAP as key_value, fixed-size ARRAY written as a list, NULL and empty lists, '
             'struct children. '
             'Depends on: E23.21. '
             'Tests: test/sql/copy/parquet/writer/write_list.test, test/sql/copy/parquet/writer/write_map.test, '
             'test/sql/copy/parquet/writer/write_struct.test, test/sql/copy/parquet/writer/write_complex_nested.test, '
             'test/sql/copy/parquet/writer/test_parquet_write_complex.test, test/sql/copy/parquet/writer/write_big_list.test_slow, '
             'test/sql/copy/parquet/parquet_write_repeated_lists.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.27', 'Write statistics per type', F, 'p1',
             'Upstream: extension/parquet/include/writer/parquet_write_stats.hpp. '
             'Loup: source/extension/parquet/writer/parquet_write_stats.loup. '
             'min and max in Parquet byte order per type, truncation of long string min/max (with the '
             'is_min_value_exact and is_max_value_exact flags), NaN handling (can_have_nan), null_count, UUID '
             'statistics and geospatial statistics (bbox, geometry types). '
             'Depends on: E23.24. '
             'Tests: test/sql/copy/parquet/writer/write_stats_big_string.test, '
             'test/sql/copy/parquet/writer/write_stats_min_max.test_slow, '
             'test/sql/copy/parquet/writer/write_stats_null_count.test. '
             'Done when: the named tests pass unchanged and column statistics in footers equal the reference\'s.'),
            ('E23.28', 'ParquetWriter: schema, row groups, footer and written statistics', F, 'p1',
             'Upstream: extension/parquet/parquet_writer.cpp. '
             'Loup: source/extension/parquet/parquet_writer.loup. '
             'DuckDB to Parquet type mapping, schema elements with field ids, preprocessing transforms, row-group '
             'flush with offset validation, the footer (created_by "DuckDB version v1.5.6 (build 069cc9f9b5)" so '
             'files are byte-identical, kv_metadata, GeoParquet metadata), bloom-filter buffering, and the '
             'statistics unifiers behind RETURN_STATS. Encrypted files cap row groups at 32767. '
             'Depends on: E23.21, E23.27. '
             'Tests: test/sql/copy/parquet/writer/test_parquet_write.test, test/sql/copy/parquet/writer/parquet_test_all_types.test, '
             'test/sql/copy/parquet/writer/skip_empty_write.test, test/sql/copy/parquet/writer/writer_round_trip.test_slow, '
             'test/sql/copy/return_stats.test. '
             'Done when: the named tests pass unchanged and, for the same data and options, files are byte-identical '
             'to the reference (E23.39).'),
            ('E23.29', 'COPY TO parquet, extension registration and settings', F, 'p1',
             'Upstream: extension/parquet/parquet_extension.cpp, extension/parquet/parquet_field_id.cpp. '
             'Loup: source/extension/parquet/parquet_extension.loup, source/extension/parquet/parquet_field_id.loup. '
             'The parquet copy function: bind of every option (row_group_size, row_group_size_bytes, '
             'row_groups_per_file, compression/codec, compression_level, field_ids, kv_metadata, encryption_config, '
             'dictionary and bloom options, parquet_version, geoparquet_version, shredding), the select step that '
             'casts unsupported or lossy types, sink/combine/finalize, batch prepare and flush, file rotation, '
             'serialize and deserialize; FIELD_IDS parsing; the replacement scan for .parquet paths; PRAGMA '
             'add_parquet_key; the extension settings binary_as_string, disable_parquet_prefetching, '
             'prefetch_all_parquet_files, parquet_metadata_cache and enable_geoparquet_conversion. LOAD parquet is a '
             'no-op for the built-in (D7). '
             'Depends on: E21, E24, E23.28. '
             'Tests: test/sql/copy/parquet/writer/parquet_write_field_id.test, test/sql/copy/parquet/copy_option_suggestion.test, '
             'test/sql/copy/parquet/copy_option_non_foldable.test, test/sql/copy/parquet/copy_option_prepared.test, '
             'test/sql/copy/parquet/infer_copy_format.test, test/sql/copy/parquet/case_insensitive_replacement.test, '
             'test/sql/copy/parquet/replacement_scan_custom_extension.test, test/sql/copy/parquet/partition_by_bind_issues.test, '
             'test/sql/copy/parquet/parquet_copy_type_mismatch.test, test/sql/copy/parquet/parquet_copy_failure_cleans_up.test, '
             'test/sql/copy/parquet/copy_preserve_order.test_slow, test/sql/copy/row_groups_per_file.test, '
             'test/sql/copy/file_size_bytes.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.30', 'ZSTD file system for .zst files', F, 'p2',
             'Upstream: extension/parquet/zstd_file_system.cpp. '
             'Loup: source/extension/parquet/zstd_file_system.loup. '
             'Upstream registers the zstd compressed file system from the Parquet extension: streaming read and '
             'write of .zst files (CSV, JSON) through the runtime zstd streaming API, with the library\'s minimum, '
             'maximum and default levels. '
             'Depends on: E02, E29, ask A3. '
             'Tests: test/sql/copy/csv/zstd_fs.test, test/sql/copy/csv/zstd_crash.test, '
             'test/sql/copy/csv/csv_write_zstd.test_slow. '
             'Done when: the named tests pass unchanged.'),
        ]},
        {"key": 'E23.s6', "title": 'GeoParquet, VARIANT and encryption', "items": [
            ('E23.31', 'GeoParquet metadata and GEOMETRY columns', F, 'p2',
             'Upstream: extension/parquet/parquet_geometry.cpp. '
             'Loup: source/extension/parquet/parquet_geometry.loup. '
             'The "geo" key-value metadata, read and written as JSON (upstream uses yyjson; here the runtime JSON '
             'library), for geoparquet_version NONE, V1, V2 and BOTH: bbox, geometry_types, CRS conversion; WKB '
             'into GEOMETRY, the native Parquet GEOMETRY and GEOGRAPHY logical types, enable_geoparquet_conversion. '
             'Depends on: E03, ask A2, E23.28. '
             'Tests: test/geoparquet. '
             'Done when: test/geoparquet passes unchanged and the "geo" metadata written equals the reference\'s '
             'byte for byte.'),
            ('E23.32', 'VARIANT reader: binary decoding', F, 'p2',
             'Upstream: extension/parquet/reader/variant_column_reader.cpp, extension/parquet/reader/variant/variant_binary_decoder.cpp. '
             'Loup: source/extension/parquet/reader/variant/. '
             'The Parquet VARIANT binary format: metadata dictionary, primitive headers, short strings, objects with '
             'variable field-id and offset widths, arrays, decimals and timestamps of every unit, the legacy '
             'encoding, and bounds checks that reject malicious input with the reference errors. Upstream keeps a '
             'yyjson document handle in the decoder; no JSON is needed here. '
             'Depends on: E03, E23.13. '
             'Tests: test/parquet/variant/variant_basic.test, test/parquet/variant/variant_legacy_encoding.test, '
             'test/parquet/variant/variant_malicious.test, test/parquet/variant/variant_invalid_type.test, '
             'test/parquet/variant/variant_small_decimal.test, test/parquet/variant/variant_nanos_tz.test, '
             'test/parquet/variant/variant_snowflake_test.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.33', 'VARIANT reader: shredded values', F, 'p2',
             'Upstream: extension/parquet/reader/variant/variant_shredded_conversion.cpp. '
             'Loup: source/extension/parquet/reader/variant/variant_shredded_conversion.loup. '
             'Merging typed_value and value columns for fully and partially shredded primitives, objects and '
             'arrays, and the bytes_to_variant scalar function. '
             'Depends on: E23.32. '
             'Tests: test/parquet/variant/variant_shredded.test, test/parquet/variant/variant_partially_shredded.test, '
             'test/parquet/variant/variant_shredded_nested.test, test/parquet/variant/variant_all_types_shredded.test, '
             'test/parquet/variant/variant_list_shredding.test, test/parquet/variant/variant_list_of_struct_shredding.test, '
             'test/parquet/variant/variant_list_of_struct_partial_shredding.test, '
             'test/parquet/variant/variant_bytes_to_variant.test, test/parquet/variant/variant_filtering.test, '
             'test/parquet/variant/variant_stats_propagation.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.34', 'VARIANT writer: shredding analysis and the SHREDDING option', F, 'p2',
             'Upstream: extension/parquet/include/writer/variant_column_writer.hpp, '
             'extension/parquet/writer/variant/analyze_variant.cpp, extension/parquet/parquet_shredding.cpp. '
             'Loup: source/extension/parquet/writer/variant/, source/extension/parquet/parquet_shredding.loup. '
             'Analysis of the values of a VARIANT column to choose a shredded type (or the type given by the '
             'SHREDDING copy option), the writer tree for metadata, value and typed_value groups, required-field '
             'marking. '
             'Depends on: E23.26. '
             'Tests: test/parquet/variant/variant_basic_shredded_writing.test, '
             'test/parquet/variant/variant_write_partially_shredded.test, '
             'test/parquet/variant/variant_shredding_reanalysis_bug.test, '
             'test/parquet/variant/variant_shredding_required_fields.test, '
             'test/parquet/variant/variant_shred_unsigned_types.test. '
             'Done when: the named tests pass unchanged.'),
            ('E23.35', 'VARIANT writer: conversion to the Parquet variant binary', F, 'p2',
             'Upstream: extension/parquet/writer/variant/convert_variant.cpp. '
             'Loup: source/extension/parquet/writer/variant/convert_variant.loup. '
             'DuckDB VARIANT to Parquet variant metadata and value bytes (header byte widths, primitive encodings, '
             'objects sorted by key, arrays), writing shredded typed_value columns and missing fields, and the '
             'variant_to_parquet_variant function. '
             'Depends on: E23.34. '
             'Tests: test/parquet/variant/variant_basic_writing.test, test/parquet/variant/variant_to_parquet_variant.test, '
             'test/parquet/variant/variant_roundtrip.test_slow, test/parquet/variant/variant_blob_roundtrip.test, '
             'test/parquet/variant/variant_json_copy.test, test/parquet/variant/variant_comparison.test. '
             'Done when: the named tests pass unchanged and written variant bytes equal the reference\'s.'),
            ('E23.36', 'Parquet modular encryption (AES-GCM)', F, 'p2',
             'Upstream: extension/parquet/parquet_crypto.cpp. '
             'Loup: source/extension/parquet/parquet_crypto.loup. '
             'AES_GCM_V1 encrypted footer and column modules: module types and page ordinals in the AAD, nonce and '
             'length framing, encryption_config with footer_key, PRAGMA add_parquet_key with 16-, 24- or 32-byte '
             'and base64 keys, PARE files, Arrow-compatible files. Without httpfs the reference reads with its '
             'built-in AES but refuses to write ("DuckDB currently has a read-only crypto module loaded...") unless '
             'force_mbedtls_unsafe is set: keep that behaviour so the error tests match. Only AES_GCM_V1 is '
             'supported in v1.5.6: files using AES_GCM_CTR_V1 are rejected ("File \'%s\' is encrypted with '
             'AES_GCM_CTR_V1, but only AES_GCM_V1 is supported"), so no AES-CTR is needed here. Depends on ask A4 '
             '(AES-GCM from the runtime). '
             'Depends on: ask A4, E33, E02, E23.8, E23.28. '
             'Tests: test/parquet/encrypted_parquet.test, test/sql/copy/parquet/encryption, '
             'test/sql/copy/parquet/parquet_encryption.test, test/sql/copy/parquet/parquet_encryption_tpch.test_slow, '
             'test/sql/copy/parquet/parquet_debug_use_openssl.test. '
             'Done when: the named tests pass unchanged (those that require httpfs are skipped as upstream does) and '
             'files written with force_mbedtls_unsafe decrypt in the reference and the reverse.'),
            ('E23.37', 'Drop the unused header parquet_support.hpp', T, 'p4',
             'Upstream: extension/parquet/include/parquet_support.hpp. '
             'Loup: none. '
             'A leftover (Velox dwio StripeStreams) that no file includes and that does not compile; nothing to '
             'port. Listed so coverage is complete. '
             'Done when: confirmed unused in v1.5.6 (no include anywhere upstream).'),
        ]},
        {"key": 'E23.s7', "title": 'Tests, conformance and performance', "items": [
            ('E23.38', 'Unit tests for the Parquet codecs and encodings', T, 'p1',
             'Loup: tests/unit/parquet/. '
             'Unit tests where sqllogictest cannot see the bytes: Thrift compact protocol, RLE/bit-packing, delta '
             'and byte-stream-split encoders and decoders, bloom filter and XXH64, decimal byte arrays, VARIANT '
             'binary, encryption module framing; golden vectors produced by the reference build (E00). '
             'Depends on: E00. '
             'Done when: the unit tests run in CI and cover every encoding, codec and Thrift type the extension uses.'),
            ('E23.39', 'Byte-compatibility harness for Parquet files', T, 'p1',
             'Loup: tests/compat/parquet/. '
             'Write the same data with Loup and the reference over a matrix of options (each codec, parquet_version '
             'V1/V2, row group sizes, dictionary thresholds, bloom filters, all types including nested, GEOMETRY '
             'and VARIANT) and compare bytes; read every file in data/parquet-testing with both and compare results '
             'and parquet_metadata(). '
             'Depends on: E00. '
             'Tests: test/parquet/test_parquet_reader.test_slow. '
             'Done when: every cell of the matrix is byte-identical and every data/parquet-testing file reads '
             'identically.'),
            ('E23.40', 'test/parquet passes unchanged (54 files)', T, 'p1',
             'Tests: test/parquet. '
             'Sweep of the Parquet extension\'s own suite, including test/parquet/variant (28) and '
             'test/parquet/delta_encoding. '
             'Depends on: E23.s3, E23.s4, E23.s5, E23.s6. '
             'Done when: all 54 files pass unchanged under the Loup runner (httpfs-only files skip as upstream).'),
            ('E23.41', 'test/sql/copy/parquet reader and option files pass unchanged (145 files)', T, 'p1',
             'Tests: test/sql/copy/parquet, test/sql/copy/parquet/multi_file, test/sql/copy/parquet/encryption. '
             'The 141 top-level files plus multi_file (3) and encryption (1); aws/httpfs files skip as upstream. '
             'Depends on: E23.s4, E21. '
             'Done when: every file passes unchanged under the Loup runner.'),
            ('E23.42', 'test/sql/copy/parquet/writer and batched_write pass unchanged (52 files)', T, 'p1',
             'Tests: test/sql/copy/parquet/writer, test/sql/copy/parquet/batched_write. '
             'Writer (43) and batched write (9), including the TPC-H/TPC-DS round trips and memory-limited writes. '
             'Depends on: E23.s5, E26. '
             'Done when: every file passes unchanged under the Loup runner.'),
            ('E23.43', 'test/geoparquet passes unchanged (8 files)', T, 'p2',
             'Tests: test/geoparquet. '
             'Depends on: E23.31. '
             'Done when: all 8 files pass unchanged.'),
            ('E23.44', 'Cross-suite: files that require parquet elsewhere (152 files)', T, 'p2',
             'Tests: test/sql/export/parquet, test/sql/export/parquet_export.test, test/sql/copy/partitioned, '
             'test/sql/types, test/sql/storage. '
             'The 152 files outside test/parquet, test/sql/copy/parquet and test/geoparquet that say require '
             'parquet (storage 41, copy 36, types 11, export 10, issues 6, json, function, tpch, logging ...); '
             'they belong to other epics\' sweeps, here they are tracked for Parquet regressions. '
             'Depends on: E23.40, E23.41, E23.42. '
             'Done when: every one of them that passes on the reference passes under the Loup runner.'),
            ('E23.45', 'Performance: TPC-H SF1 on Parquet and Parquet read/write benchmarks', T, 'p2',
             'Tests: benchmark/tpch/sf1-parquet, benchmark/parquet, benchmark/tpch/parquet, benchmark/micro/copy. '
             'Run with the E35 benchmark runner on the same machine and thread count as the reference. '
             'Depends on: E35. '
             'Done when: TPC-H SF1 on Parquet (22 queries) total time within 2x of reference DuckDB v1.5.6, and '
             'dictionary_read, write_lineitem_parquet and from_parquet_*_row_groups each within 2x.'),
            ('E23.46', 'Native leak check of long-running Parquet paths', T, 'p2',
             'Loup: tests/leak/parquet/. '
             'tools/leakcheck (E35) over repeated read_parquet of every data/parquet-testing file, COPY TO parquet '
             'loops with each codec, encrypted read/write, the metadata cache on and off, and cancelled scans. '
             'Depends on: E35. '
             'Done when: no growth in native memory after warm-up over 1,000 iterations.'),
            ('E23.47', 'If ask A8 is declined: Snappy, LZ4 block and Brotli in source/lib', T, 'p3',
             'Upstream: third_party/snappy/, third_party/lz4/, third_party/brotli/. '
             'Loup: source/lib/snappy/, source/lib/lz4/, source/lib/brotli/. '
             'Parquet needs only the Snappy raw format, the LZ4 block format (LZ4_RAW) and Brotli with its static '
             'dictionary (a data table converted from third_party/brotli); encoders byte-identical to the bundled '
             'libraries at DuckDB\'s settings. gzip and zstd fall back through E29. '
             'Depends on: E29. '
             'Done when: E23.8 and E23.21 tests pass on these codecs.'),
            ('E23.48', 'If ask A7 is declined: GeoParquet metadata through source/lib/json', T, 'p3',
             'Loup: source/extension/parquet/parquet_geometry.loup. '
             'GeoParquet reads and writes its "geo" metadata with the JSON library that E22 writes under '
             'source/lib/json when A7 is declined; output byte-identical (key order, number formatting). '
             'Depends on: E22. '
             'Done when: E23.31 passes on it.'),
            ('E23.49', 'If ask A9 is declined: AES-GCM for Parquet encryption from E33', T, 'p3',
             'Loup: source/extension/parquet/parquet_crypto.loup. '
             'Use the AES-GCM (128/192/256, streaming and one-shot) that E33 writes under source/lib when A4 is '
             'declined; Parquet needs GCM only (AES_GCM_CTR_V1 files are rejected by v1.5.6, so no AES-CTR). '
             'Depends on: E33. '
             'Done when: E23.36 passes on it and files encrypt and decrypt interchangeably with the reference.'),
        ]},
    ],
}
