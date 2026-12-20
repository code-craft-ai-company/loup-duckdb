"""E14 Compression and statistics: byte-compatible column segments (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T


def rt(versions):
    """The Done-when of a format item: byte compatibility for the named storage versions, both ways."""
    return ('Done when: byte compatibility with the reference DuckDB v1.5.6 for ' + versions + ', checked by '
            'round-tripping files both ways (written by the reference and read by loup-duckdb, written by loup-duckdb '
            'and read by the reference) and identical segment bytes under tools/storage-diff (E13), and the named tests '
            'pass unchanged.')


ALL = rt('storage versions 64-68 (serialization versions 1-7)')

EPIC = {
    "key": 'E14', "title": 'E14 Compression and statistics: byte-compatible column segments',
    "start": '2027-07-05', "end": '2028-02-25',
    "segments": [
        {"key": 'E14.s1', "title": 'Framework and uncompressed segments', "items": [
            ('E14.1', 'Design: compression functions and bit-level kernels in Loup', T, 'p1',
             'Upstream: src/include/duckdb/function/compression/compression.hpp, '
             'src/include/duckdb/storage/compression/bitpacking.hpp. Loup: source/storage/compression/. CompressionFunction '
             'is a record of eleven function pointers (init/analyze/final analyze, init/compress/finalize, init scan/scan/'
             'scan partial/fetch row/skip, plus select, filter and serialize-state hooks) instantiated per physical type '
             'from C++ templates. Decide how Loup generics or code generation produce the per-type instances, how analyze '
             'and compression states are owned, and how unaligned little-endian bit packing and 128-bit integers are written '
             'without SIMD intrinsics and still fast. Depends on: E13.s1, E03. Done when: the design is reviewed and an '
             'RLE prototype for int32 compresses and scans through it in tests/unit/compression.'),
            ('E14.2', 'Compression framework, method registry and selection settings', F, 'p1',
             'Upstream: src/function/compression_config.cpp, src/include/duckdb/function/compression_function.hpp. Loup: '
             'source/function/compression_config.loup. The CompressionFunctionSet of 19 physical-type slots, the method order '
             '(constant, uncompressed, RLE, bitpacking, dictionary, Chimp, Patas, ALP, ALPRD, FSST, ZSTD, roaring, empty, '
             'DICT_FSST) that decides ties, which methods are offered as candidates, force_compression, '
             'disabled_compression_methods and their errors, and the CompressionType values stored on disk. Depends on: '
             'E14.1, E24. Tests: test/sql/storage/compression/compression_selection.test, '
             'test/sql/storage/compression/simple_compression.test, test/sql/storage/compression/test_using_compression.test, '
             'test/sql/pragma/test_force_compression.test, test/sql/pragma/test_disabled_compression.test. Done when: for the '
             'same data the analysis picks the same method as the reference, and the tests pass unchanged.'),
            ('E14.3', 'Uncompressed fixed-size segments', F, 'p1',
             'Upstream: src/storage/compression/uncompressed.cpp, src/storage/compression/fixed_size_uncompressed.cpp, '
             'src/include/duckdb/storage/segment/uncompressed.hpp. Loup: source/storage/compression/fixed_size_uncompressed.loup. '
             'Plain little-endian values for every fixed-width physical type including INT128/UINT128 and INTERVAL, '
             'appends that fill a block, scans, partial scans and fetch. Depends on: E14.2. Tests: '
             'test/sql/storage/compression/compression_null.test_slow. ' + ALL),
            ('E14.4', 'Uncompressed string segments with overflow blocks', F, 'p1',
             'Upstream: src/storage/compression/string_uncompressed.cpp, src/include/duckdb/storage/string_uncompressed.hpp. '
             'Loup: source/storage/compression/string_uncompressed.loup. Segment header with the dictionary end, i32 '
             'offsets growing forward and string bytes growing backward from the end of the block, big strings as a marker '
             'plus overflow block id and offset (written by E13), in-memory string heaps for transient segments. Depends '
             'on: E14.2, E13.s4. Tests: test/sql/storage/compression/string, test/sql/storage/null_byte_storage.test. ' + ALL),
            ('E14.5', 'Uncompressed validity segments', F, 'p1',
             'Upstream: src/storage/compression/validity_uncompressed.cpp. Loup: '
             'source/storage/compression/validity_uncompressed.loup. Validity bitmaps in 64-bit words, appends at arbitrary '
             'bit offsets with the shift masks, scans into validity masks at unaligned offsets, and the fast paths for '
             'all-valid words. Depends on: E14.2. Tests: test/sql/storage/compression/compression_null.test_slow, '
             'test/sql/storage/test_unaligned_scan.test. ' + ALL),
            ('E14.6', 'Constant segments and empty validity', F, 'p1',
             'Upstream: src/storage/compression/numeric_constant.cpp, src/storage/compression/empty_validity.cpp, '
             'src/include/duckdb/storage/compression/empty_validity.hpp. Loup: source/storage/compression/numeric_constant.loup. '
             'Constant segments store no data (the value comes from the segment statistics, also for constant validity), '
             'and the EMPTY method writes no validity segment when a column has no NULLs. Depends on: E14.2, E14.10. Tests: '
             'test/sql/storage/compression/constant. ' + ALL),
        ]},
        {"key": 'E14.s2', "title": 'Integer codecs', "items": [
            ('E14.7', 'RLE', F, 'p1',
             'Upstream: src/storage/compression/rle.cpp. Loup: source/storage/compression/rle.loup. Values then u16 run '
             'lengths with the offset of the counts in the segment header, runs split at the u16 limit, NULLs folded into '
             'the run of the previous value, and RLE selection/filter pushdown during scans. Depends on: E14.2. Tests: '
             'test/sql/storage/compression/rle. ' + ALL),
            ('E14.8', 'Bit-packing kernels (generated, replaces third_party/fastpforlib)', F, 'p1',
             'Upstream: third_party/fastpforlib/, src/include/duckdb/common/bitpacking.hpp. Loup: source/lib/fastpforlib/. '
             'Pack and unpack of 32-value groups at every width 0-64 for 8/16/32/64-bit and 128-bit integers, generated by '
             'a script into unrolled Loup code as fastpforlib is (its 1,284-line bitpacking.cpp is generated), plus '
             'BitpackingPrimitives (width search, FOR and delta helpers, sign handling). Depends on: E14.1. Tests: '
             'test/sql/storage/compression/bitpacking. Done when: unit tests in tests/unit/compression round-trip every '
             'width and type, and packed bytes equal fastpforlib\'s for the same input.'),
            ('E14.9', 'Bitpacking compression', F, 'p1',
             'Upstream: src/storage/compression/bitpacking.cpp. Loup: source/storage/compression/bitpacking.loup. Groups of '
             '2048 values compressed as CONSTANT, CONSTANT_DELTA, DELTA_FOR or FOR, the mode chosen per group with the '
             'reference rules, metadata entries (mode in the top byte, offset below) growing backward from the end of the '
             'segment, force_bitpacking_mode, and skip/fetch inside a group. Depends on: E14.8. Tests: '
             'test/sql/storage/compression/bitpacking, test/sql/storage/compact_block_size/ensure_bitpacking.test, '
             'test/sql/storage/compact_block_size/ensure_no_bitpacking.test. ' + ALL),
            ('E14.10', 'Bitpacking for HUGEINT and UHUGEINT', F, 'p2',
             'Upstream: src/storage/compression/bitpacking_hugeint.cpp. Loup: source/storage/compression/bitpacking_hugeint.loup. '
             'The 128-bit pack and unpack paths that bitpacking uses for INT128/UINT128 and DECIMAL(38). Depends on: E14.9. '
             'Tests: test/sql/storage/compression/bitpacking, test/sql/storage/types/test_hugeint_storage.test. ' + ALL),
        ]},
        {"key": 'E14.s3', "title": 'String codecs', "items": [
            ('E14.11', 'Dictionary compression (serialization versions below 5)', F, 'p1',
             'Upstream: src/storage/compression/dictionary_compression.cpp, src/storage/compression/dictionary/. Loup: '
             'source/storage/compression/dictionary/. Bit-packed selection indexes into a per-segment dictionary with '
             'offsets, analysis by distinct count, dictionary vectors emitted on scan. From serialization version 5 the '
             'method is read-only and DICT_FSST is written instead. Depends on: E14.8, E14.4. Tests: '
             'test/sql/storage/compression/dictionary. ' + rt('storage version 64 at serialization versions 1-4 (write) and '
                                                              'all versions (read)')),
            ('E14.12', 'FSST library port (replaces third_party/fsst)', F, 'p1',
             'Upstream: third_party/fsst/, src/common/fsst.cpp, src/include/duckdb/common/fsst.hpp. Loup: source/lib/fsst/. '
             'Symbol table construction from the deterministic sample (FSST_HASH-based line selection), the five '
             'build rounds and gain heuristics, symbol table export/import format, and bulk compress/decompress. The '
             'symbol table must be bit-identical to libfsst\'s for the same input, since it is stored in segments. Depends '
             'on: E14.1. Tests: test/sql/storage/compression/fsst. Done when: for a corpus of string columns the exported '
             'symbol tables and compressed bytes equal libfsst\'s, checked by unit tests in tests/unit/compression.'),
            ('E14.13', 'FSST segment compression (serialization versions below 5)', F, 'p1',
             'Upstream: src/storage/compression/fsst.cpp. Loup: source/storage/compression/fsst.loup. Segment header with '
             'the symbol table, bit-packed compressed lengths in groups, compressed strings growing from the end, '
             'late decompression into FSST vectors (E03) and fetch. From serialization version 5 it is read-only. '
             'Depends on: E14.12, E14.8. Tests: test/sql/storage/compression/fsst. '
             + rt('storage version 64 at serialization versions 1-4 (write) and all versions (read)')),
            ('E14.14', 'DICT_FSST analysis and compression', F, 'p1',
             'Upstream: src/storage/compression/dict_fsst/compression.cpp, src/storage/compression/dict_fsst/analyze.cpp. '
             'Loup: source/storage/compression/dict_fsst/. The combined method of serialization version 5 and later: a '
             'dictionary of distinct strings, optionally FSST-encoded, with bit-packed indexes and lengths, the mode '
             'switches (dictionary only, FSST only, both) decided while appending, and segment layout. Depends on: E14.12, '
             'E14.8. Tests: test/sql/storage/compression/dict_fsst, test/sql/storage/compression/compression_selection_dict_fsst.test. '
             + rt('serialization versions 5-7 (storage versions 66-68)')),
            ('E14.15', 'DICT_FSST scan and decompression', F, 'p1',
             'Upstream: src/storage/compression/dict_fsst.cpp, src/storage/compression/dict_fsst/decompression.cpp. Loup: '
             'source/storage/compression/dict_fsst/. Function registration, scans that emit dictionary vectors (or FSST '
             'vectors for late decompression), fetch row, skip, and the select/filter hooks. Depends on: E14.14. Tests: '
             'test/sql/storage/compression/dict_fsst, test/sql/storage/update/dictionary_update_null.test. '
             + rt('serialization versions 5-7 (storage versions 66-68)')),
            ('E14.16', 'ZSTD segment compression', F, 'p2',
             'Upstream: src/storage/compression/zstd.cpp, src/include/duckdb/storage/compression/zstd/zstd.hpp. Loup: '
             'source/storage/compression/zstd.loup. Strings compressed per vector (2048 rows) with streaming zstd at '
             'the library default level (ZSTD_defaultCLevel, 3), string lengths before the compressed stream, page-spanning output across segment '
             'and overflow blocks, and analysis that only picks it for long strings. Offered from serialization version 4. '
             'Depends on ask A3 (zstd, which must produce frames byte-identical to libzstd 1.5.6 at level 3 through '
             'the streaming API). Depends on: E14.4, E29. Tests: test/sql/storage/compression/zstd, '
             'test/sql/storage/memory/in_memory_disabled_zstd.test. ' + rt('serialization versions 4-7 (storage versions 65-68)')),
            ('E14.17', 'If ask A8 is declined: zstd in source/lib/zstd', F, 'p3',
             'Upstream: third_party/zstd/. Loup: source/lib/zstd/. A Loup Zstandard port (frame format, streaming '
             'compression at the levels DuckDB uses including negative levels for temporary files, decompression with '
             'checksums), byte-compatible with libzstd 1.5.6. Shared with E13 (temporary files), E23 and E29. Depends on: '
             'E14.1. Tests: test/sql/storage/compression/zstd. Done when: E14.16 passes on the Loup port and its frames '
             'equal libzstd\'s for the same input and level.'),
        ]},
        {"key": 'E14.s4', "title": 'Floating-point codecs', "items": [
            ('E14.18', 'ALP', F, 'p1',
             'Upstream: src/storage/compression/alp/, src/include/duckdb/storage/compression/alp/. Loup: '
             'source/storage/compression/alp/. Adaptive lossless floating point: sampling to choose the (exponent, '
             'factor) combinations per row group, per-vector encoding with frame-of-reference bit packing, exceptions '
             'with positions, and the exact double arithmetic (fast rounding, the magic-number trick) that makes the choice '
             'and the bytes reproducible. Depends on: E14.8. Tests: test/sql/storage/compression/alp. ' + ALL),
            ('E14.19', 'ALPRD', F, 'p1',
             'Upstream: src/storage/compression/alprd.cpp, src/include/duckdb/storage/compression/alprd/. Loup: '
             'source/storage/compression/alprd/. ALP for real doubles: splitting values into left and right parts at the '
             'best bit position, a left-part dictionary of up to 8 entries with exceptions, and bit-packed right parts. '
             'Depends on: E14.8. Tests: test/sql/storage/compression/alprd. ' + ALL),
            ('E14.20', 'Chimp scan (deprecated, read-only)', F, 'p2',
             'Upstream: src/storage/compression/chimp/, src/include/duckdb/storage/compression/chimp/. Loup: '
             'source/storage/compression/chimp/. v1.5.6 can no longer write Chimp (analyze returns nothing and compress '
             'throws "Chimp has been deprecated"), but files from v0.9-v1.1 with Chimp segments must scan: the bit reader, '
             'leading-zero and flag buffers, packed data and the Chimp128 ring-buffer decoder. Depends on: E14.2. Tests: '
             'test/sql/storage/compression/chimp. Done when: the chimp.db file in that directory reads with the reference\'s '
             'results and chimp_read.test_slow passes unchanged.'),
            ('E14.21', 'Patas scan (deprecated, read-only)', F, 'p2',
             'Upstream: src/storage/compression/patas.cpp, src/include/duckdb/storage/compression/patas/. Loup: '
             'source/storage/compression/patas/. Read-only like Chimp: byte-aligned XOR decoding with the packed '
             'trailing-zero/byte-count/index triples, and the corrupted-file error. Depends on: E14.20. Tests: '
             'test/sql/storage/compression/patas. Done when: patas.db reads with the reference\'s results and the '
             'corrupted-file test fails with the same error.'),
        ]},
        {"key": 'E14.s5', "title": 'Roaring validity compression', "items": [
            ('E14.22', 'Roaring containers, metadata and common code', F, 'p1',
             'Upstream: src/include/duckdb/storage/compression/roaring/roaring.hpp, src/storage/compression/roaring/common.cpp, '
             'src/storage/compression/roaring/metadata.cpp. Loup: source/storage/compression/roaring/. Containers of 2048 '
             'rows as run, array (valid or invalid positions) or bitset, chosen by size with the reference thresholds, the '
             'container metadata (type bits, run and array counts, bit-packed), and the function registration. Offered '
             'from serialization version 4, and for BOOL from 7. Depends on: E14.8. Tests: '
             'test/sql/storage/compression/roaring. ' + rt('serialization versions 4-7 (storage versions 65-68)')),
            ('E14.23', 'Roaring analysis and compression', F, 'p1',
             'Upstream: src/storage/compression/roaring/analyze.cpp, src/storage/compression/roaring/compress.cpp, '
             'src/include/duckdb/storage/compression/roaring/appender.hpp. Loup: source/storage/compression/roaring/. The '
             'analyze state that sizes every container type, the appender that walks validity masks, and segment '
             'writing with metadata at the end. Depends on: E14.22. Tests: test/sql/storage/compression/roaring. '
             + rt('serialization versions 4-7 (storage versions 65-68)')),
            ('E14.24', 'Roaring scan, fetch and skip', F, 'p1',
             'Upstream: src/storage/compression/roaring/scan.cpp. Loup: source/storage/compression/roaring/. Container '
             'scan states for each container type into validity masks and booleans, partial scans and FetchRow. '
             'Depends on: E14.22. Tests: test/sql/storage/compression/roaring. '
             + rt('serialization versions 4-7 (storage versions 65-68)')),
        ]},
        {"key": 'E14.s6', "title": 'Statistics, zonemaps and HyperLogLog', "items": [
            ('E14.25', 'BaseStatistics and numeric statistics, zonemap checks', F, 'p1',
             'Upstream: src/storage/statistics/base_statistics.cpp, src/storage/statistics/numeric_stats.cpp, '
             'src/include/duckdb/storage/statistics/numeric_stats_union.hpp, src/storage/statistics/segment_statistics.cpp, '
             'src/include/duckdb/storage/statistics/node_statistics.hpp. Loup: source/storage/statistics/. has_null, '
             'has_no_null, distinct count, typed min/max per physical type, merge and copy, serialization (field ids and '
             'defaults as on disk), CheckZonemap against table filters with FilterPropagateResult, and stats_to_string '
             'output. Depends on: E02, E03. Tests: test/sql/function/generic/test_stats.test, '
             'test/sql/pragma/test_storage_info.test. ' + ALL),
            ('E14.26', 'String, list, struct, array, column and distinct statistics', F, 'p1',
             'Upstream: src/storage/statistics/string_stats.cpp, src/storage/statistics/list_stats.cpp, '
             'src/storage/statistics/struct_stats.cpp, src/storage/statistics/array_stats.cpp, '
             'src/storage/statistics/column_statistics.cpp, src/storage/statistics/distinct_statistics.cpp. Loup: '
             'source/storage/statistics/. String statistics with 8-byte min/max prefixes, max string length and the '
             'unicode flag, child statistics for nested types, ColumnStatistics pairing BaseStatistics with distinct '
             'statistics, and the sampling rate of DistinctStatistics. Depends on: E14.25, E14.28. Tests: '
             'test/sql/storage/distinct_statistics_storage.test, test/sql/storage/compression/string/filter_pushdown.test. ' + ALL),
            ('E14.27', 'GEOMETRY and VARIANT statistics', F, 'p2',
             'Upstream: src/storage/statistics/geometry_stats.cpp, src/storage/statistics/variant_stats.cpp. Loup: '
             'source/storage/statistics/. Geometry bounding boxes and geometry-type sets (written only from serialization '
             'version 7), variant shredding statistics that drive E13 shredding, and their zonemap checks. Depends on: '
             'E14.25, E03. Tests: test/sql/types/geo/geometry_stats.test, test/sql/types/geo/geometry_stats_prune.test, '
             'test/sql/storage/types/variant/variant_extract_stats.test. ' + rt('serialization versions 1-7 (GEOMETRY layout '
                                                                                 'from 7)')),
            ('E14.28', 'HyperLogLog, bit-exact in both stored formats (replaces third_party/hyperloglog for storage)', F, 'p1',
             'Upstream: src/common/types/hyperloglog.cpp, src/include/duckdb/common/types/hyperloglog.hpp, '
             'third_party/hyperloglog/. Loup: source/common/types/hyperloglog.loup, source/lib/hyperloglog/. DuckDB\'s own '
             '64-register HLL is HLL_V2 (serialization version 3 and later). Below 3, which is the default, statistics are '
             'written as HLL_V1: the Redis dense HLL from third_party/hyperloglog, filled by HLLV1::FromNew with its '
             'five-round search that calls hll_count, so the Redis estimator (tau/sigma, doubles) must be ported bit-exact; '
             'the sparse encoding and sds strings are not needed. Shared with E19 (approx_count_distinct). Depends on: E02. '
             'Tests: test/sql/storage/distinct_statistics_storage.test, test/common/test_hyperlog.cpp. '
             + rt('serialization versions 1-2 (HLL_V1) and 3-7 (HLL_V2)')),
        ]},
        {"key": 'E14.s7', "title": 'Verification, sweep and performance', "items": [
            ('E14.29', 'Unit tests for codecs and statistics', T, 'p1',
             'Upstream: src/include/duckdb/function/compression/compression.hpp. Loup: tests/unit/compression/. Per codec: '
             'round trips at the edges (empty, single row, all NULL, exactly one vector, a full block at 16 KiB and '
             '256 KiB block sizes, maximum widths, NaN and -0.0 for ALP/ALPRD, 4 GiB strings for ZSTD), golden segment bytes '
             'captured from the reference, and ports of test/common/test_hyperlog.cpp and the codec parts of '
             'test/common/test_storage_fuzz.cpp. Depends on: E14.s1, E00. Tests: test/common/test_hyperlog.cpp, '
             'test/common/test_storage_fuzz.cpp. Done when: every case passes natively on the libOS lane.'),
            ('E14.30', 'Compression byte-compatibility sweep across storage versions', T, 'p1',
             'Loup: tools/storage-diff/. Every method over the E13 corpus at every serialization version 1-7 and both block '
             'sizes (16 KiB and 256 KiB), forced with force_compression and chosen automatically, written by each side and '
             'read by the other. Depends on: E13.s9, E14.s2, E14.s3, E14.s4, E14.s5, E14.s6. Tests: '
             'test/configs/latest_storage.json, test/configs/block_size_16kB.json. Done when: segment bytes are identical '
             'and each side reads the other\'s files with identical results.'),
            ('E14.31', 'Sweep: test/sql/storage/compression (186 files) passes unchanged', T, 'p1',
             'Loup: tests/harness. alp (25), alprd (22), bitpacking (22), roaring (31), rle (17), dict_fsst (17), string '
             '(14), zstd (12), fsst (7), dictionary (6), constant (5), patas (3), chimp (2) and the top-level files, also '
             'under test/configs/block_size_16kB.json and test/configs/latest_storage.json. Depends on: E14.30. Tests: '
             'test/sql/storage/compression. Done when: every file the reference passes also passes, under each config.'),
            ('E14.32', 'Performance: compression and scan benchmarks against the reference', T, 'p2',
             'Loup: tools/bench. Run benchmark/micro/compression (alp, alprd, bitpacking, bitpacking_hugeint, dictionary, '
             'fsst, rle, roaring, string, zstd and store_tpch_sf1.benchmark) and benchmark/micro/zonemaps, and run '
             'store_tpch_sf1 under the E35 leak checker. Depends on: E14.31, E35. Tests: '
             'test/sql/storage/compression/compression_selection.test. Done when: each benchmark is within 2x of reference '
             'DuckDB v1.5.6 (proposed factor) on the same machine and thread count, and no leaks are reported.'),
        ]},
    ],
}
