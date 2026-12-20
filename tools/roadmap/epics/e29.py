"""E29 Codec integration: runtime codecs into files, storage and Parquet (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E29', "title": 'E29 Codec integration: runtime codecs into files, storage and Parquet',
    "start": '2027-08-02', "end": '2028-01-28',
    "segments": [
        {"key": 'E29.s1', "title": 'Codec interface, XXH64 entry and codec tests', "items": [
            ('E29.1', 'Design: one codec interface over the runtime, pinned to the reference library versions', T, 'p1',
             'Upstream: third_party/miniz/miniz_wrapper.hpp, third_party/zstd/include/zstd.h, third_party/lz4/lz4.hpp, '
             'third_party/snappy/snappy.h, third_party/brotli/include/. '
             'Loup: source/lib/codec/codec.loup. '
             'A design note and the adapter interface every caller uses, so the switch from interim code to the codec '
             'package Loup builds (ask A8) or the source/lib fallbacks (E29.s4) is local (E29.16). It lists exactly what DuckDB calls: raw DEFLATE streaming '
             'inflate/deflate and CRC-32 (DuckDB writes and parses the gzip header and trailer itself); zstd '
             'one-shot compress/decompress, streaming CCtx/DCtx with reset_session_only and compression level, '
             'DStream/CStream with ZSTD_e_continue/ZSTD_e_end, bounds and error names; LZ4 block compress_default '
             'and decompress_safe; Snappy RawCompress, RawUncompress and GetUncompressedLength; Brotli one-shot '
             'encode at default quality, window and mode and streaming decode. Byte compatibility is against the '
             'vendored versions: miniz 10.0.3 (not zlib: gzip output from DuckDB is miniz output), zstd 1.5.6, '
             'lz4 1.9.4, the vendored snappy and brotli; the note records which outputs must be byte-identical '
             '(zstd storage segments and Parquet pages for D4 and file round trips) and which only need to '
             'decode both ways (temporary files). Depends on ask A3. '
             'Depends on: E00. '
             'Done when: the note is reviewed, the interface compiles against a stub, and its version '
             'requirements are sent to the A3 thread by the lead.'),
            ('E29.2', 'xxHash64 for Parquet bloom filters', F, 'p1',
             'Upstream: third_party/zstd/common/xxhash.cpp. '
             'Loup: source/lib/codec/xxhash.loup. '
             'Parquet bloom filters hash values with duckdb_zstd::XXH64 (seed 0) in '
             'extension/parquet/parquet_statistics.cpp and extension/parquet/include/writer/parquet_write_operators.hpp '
             '(E23). XXH64 comes from the codec package (ask A8, accepted in E36.19); until then, or if A8 is '
             'declined, it is ported here (one-shot, little-endian, with the exact handling of the 1-31 byte '
             'tails). '
             'Depends on: E29.1. '
             'Done when: the XXH64 reference test vectors pass and bloom filters written by the reference are '
             'probed correctly.'),
            ('E29.3', 'tests/unit/codec: vectors, stream boundaries and large inputs', T, 'p1',
             'Loup: tests/unit/codec. '
             'Per codec through the E29.1 interface: RFC and upstream test vectors, streaming with 1-byte input and '
             'output buffers, multi-member gzip, empty inputs, inputs over 4 GiB in streaming mode, and decoding '
             'output of the reference build (files generated once by the E00 oracle and checked in by hash). '
             'Depends on: E29.1. '
             'Done when: all pass on the host.'),
        ]},
        {"key": 'E29.s2', "title": 'Wiring into files, storage and Parquet', "items": [
            ('E29.4', 'gzip file system on the runtime DEFLATE', F, 'p1',
             'Loup: source/common/gzip_file_system.loup. '
             'The MiniZStreamWrapper of src/common/gzip_file_system.cpp (E02) on the codec interface: gzip header '
             'parsing with FEXTRA/FNAME/FCOMMENT skipping and the unsupported-flag error, raw inflate, reset at '
             'member end so concatenated members and BGZF files read through, CRC-32 and ISIZE trailer on write, '
             'IsGZIP detection, compression auto-detection by extension for CSV and JSON. Depends on ask A3. '
             'Depends on: E29.1, E02. '
             'Tests: test/sql/copy/csv/test_copy_gzip.test, test/sql/copy/csv/test_bgzf_read.test, '
             'test/sql/copy/csv/test_compression_flag.test, test/sql/copy/csv/test_lineitem_gz.test, '
             'test/sql/copy/csv/csv_write_gz.test_slow, test/sql/copy/csv/test_multiple_big_compressed_csvs.test_slow, '
             'test/parquet/concatenated_gzip_members.test. '
             'Done when: the listed tests pass unchanged and .gz files written here are byte-identical to the '
             "reference's."),
            ('E29.5', 'zstd file system for .zst files', F, 'p1',
             'Upstream: extension/parquet/include/zstd_file_system.hpp. Loup: '
             'source/extension/parquet/zstd_file_system.loup. ZStdStreamWrapper: streaming decompress and '
             'compress (ZSTD_e_continue, ZSTD_e_end on close), DStream in/out buffer sizes, default and '
             'minimum level, error names; registered by the parquet extension, which is why COPY ... '
             '(COMPRESSION zstd) needs it loaded. Depends on ask A3. Depends on: E29.1, E23. Tests: '
             'test/sql/copy/csv/zstd_fs.test, test/sql/copy/csv/zstd_crash.test, '
             'test/sql/copy/csv/csv_write_zstd.test_slow, test/sql/copy/csv/test_partition_compression.test, '
             'test/sql/json/test_json_copy.test_slow. Done when: the listed tests pass unchanged and .zst '
             'output is byte-identical to the reference.'),
            ('E29.6', 'zstd in storage segments and temporary files', F, 'p1',
             'Loup: source/storage/compression/zstd.loup, source/storage/temporary_file_manager.loup. '
             'The codec calls of src/storage/compression/zstd.cpp (E14: per-vector frames for strings through a '
             'reused CCtx with reset_session_only and no dictionary, the compression_level setting, DCtx reuse '
             'across vectors) and of src/storage/temporary_file_manager.cpp (E13: ZSTD_compress of spilled '
             'blocks at the adaptive levels -5 to 5 of TemporaryCompressionLevel, with the size prefix and the '
             'bound check before ZSTD_decompress). Storage bytes must equal zstd 1.5.6 output (D4). Depends on ask '
             'A3. '
             'Depends on: E29.1, E14, E13. '
             'Tests: test/sql/storage/compression/zstd/. '
             'Done when: test/sql/storage/compression/zstd passes unchanged and a database written with '
             "force_compression='zstd' is byte-identical to the reference's."),
            ('E29.7', 'Parquet page codecs: read and write', F, 'p1',
             'Loup: source/extension/parquet/codec.loup. '
             'The codec switch of extension/parquet/column_reader.cpp and extension/parquet/column_writer.cpp '
             '(E23): GZIP through MiniZStream with gzip framing, SNAPPY raw block with the length preamble, '
             'LZ4_RAW block, ZSTD one-shot at the COPY compression_level with the exact-size check on read, '
             'BROTLI one-shot encode and streaming decode, UNCOMPRESSED; the codec names accepted by COPY (lz4 '
             'maps to LZ4_RAW) and the reference error messages ("LZ4 decompression failure", "Brotli '
             'Decompression failure"). Depends on ask A3. '
             'Depends on: E29.1, E23. '
             'Tests: test/parquet/test_parquet_reader_compression.test, test/sql/copy/parquet/writer/, '
             'test/sql/copy/parquet/parquet_6044.test. '
             'Done when: the listed tests pass unchanged and Parquet files written with each codec are '
             "byte-identical to the reference's."),
        ]},
        {"key": 'E29.s3', "title": 'Verification, performance and leaks', "items": [
            ('E29.8', 'Byte compatibility against the reference build', T, 'p1',
             'Loup: tests/compat/codec. '
             'For the same data and settings on both builds: COPY TO csv.gz, csv.zst and Parquet with every codec '
             'and level, a database with zstd-compressed segments, and a JSON file; compare files byte for byte '
             "and decode each side's output with the other. "
             'Depends on: E29.4, E29.5, E29.6, E29.7. '
             'Done when: identical for gzip, zstd, snappy, lz4 and brotli at the default and at the extreme levels.'),
            ('E29.9', 'Corrupt and truncated compressed input', T, 'p2',
             'Loup: tests/unit/codec. '
             'Truncated and bit-flipped streams for every codec in CSV, JSON, Parquet and storage paths: errors are '
             "the reference's error class and message, never a crash or a hang. "
             'Depends on: E29.8. '
             'Tests: test/parquet/invalid_parquet.test, test/parquet/corrupted_bitwidth.test, '
             'test/parquet/parquet_fuzzer_issues.test. '
             'Done when: the listed tests pass unchanged and the corruption corpus matches the reference.'),
            ('E29.10', 'Codec performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'Reading and writing gzip CSV and Parquet with each codec against the reference; a leak check (E35) '
             'of 10,000 compressed file open/read/close cycles and of a session spilling zstd-compressed '
             'temporary files. '
             'Depends on: E29.8, E35. '
             'Tests: benchmark/csv/, benchmark/parquet/. '
             'Done when: within 1.5x of the reference (runtime codec speed included) and zero leaked bytes.'),
        ]},
        {"key": 'E29.s4', "title": 'Codecs in source/lib if ask A8 is declined, and the switch-over', "items": [
            ('E29.11', 'If ask A8 is declined: DEFLATE and CRC-32 compatible with miniz 10.0.3', F, 'p3',
             'Upstream: third_party/miniz/. '
             'Loup: source/lib/deflate/. '
             'If ask A8 is declined: inflate (all block types) and deflate with the miniz tdefl compressor\'s '
             'exact parsing and Huffman choices at the default level, so gzip output stays byte-identical, plus '
             'CRC-32. Replaces third_party/miniz. '
             'Depends on: E29.1. '
             'Done when: E29.3 and the gzip part of E29.8 pass on it.'),
            ('E29.12', 'If ask A8 is declined: zstd decompressor', F, 'p3',
             'Upstream: third_party/zstd/decompress/, third_party/zstd/common/. '
             'Loup: source/lib/zstd/decompress/. '
             'If ask A8 is declined: frame and block decoding, FSE and Huffman tables, dictionaries by id (not '
             'used by DuckDB but required by RFC 8878 frames), skippable frames, checksums, streaming. '
             'Depends on: E29.1, E29.2. '
             'Done when: every zstd stream in the E29.3 corpus decodes.'),
            ('E29.13', 'If ask A8 is declined: zstd compressor at the levels DuckDB uses', F, 'p3',
             'Upstream: third_party/zstd/compress/. '
             'Loup: source/lib/zstd/compress/. '
             'If ask A8 is declined: the zstd 1.5.6 compressor for levels -5 to 22 with its block splitter, match '
             'finders (fast, double-fast, lazy, opt) and entropy coding, producing the same bytes as the C '
             'library; multithreaded compression (zstdmt), the dictionary builder (third_party/zstd/dict/) and '
             'the deprecated zbuff API (third_party/zstd/deprecated/) are dropped. '
             'Depends on: E29.12. '
             'Done when: the zstd part of E29.8 passes on it.'),
            ('E29.14', 'If ask A8 is declined: LZ4 and Snappy block codecs', F, 'p3',
             'Upstream: third_party/lz4/, third_party/snappy/. '
             'Loup: source/lib/lz4/, source/lib/snappy/. '
             'If ask A8 is declined: LZ4 block compress_default and decompress_safe, Snappy raw format, both '
             'byte-identical to the vendored versions. '
             'Depends on: E29.1. '
             'Done when: the LZ4 and Snappy parts of E29.8 pass on them.'),
            ('E29.15', 'If ask A8 is declined: Brotli decoder and encoder', F, 'p3',
             'Upstream: third_party/brotli/. '
             'Loup: source/lib/brotli/. '
             'If ask A8 is declined: the decoder with the built-in static dictionary (data tables, generated from '
             'the vendored dictionary), and the encoder at default quality and window producing the vendored '
             "library's bytes. "
             'Depends on: E29.1. '
             'Done when: the Brotli part of E29.8 passes on it.'),
            ('E29.16', 'Codec adapter onto Loup\'s codec package', T, 'p1',
             'Loup: source/lib/codec/. Point the E29.1 interface at the codec package Loup builds (ask A8, '
             'accepted in E36.19, E36.24 and E36.31; reached through E36.2 until a Loup Lite release ships it), or '
             'at E29.11-E29.15 for any codec Loup declines. Remove the interim code: the test harness inflate '
             '(E00.24) and uncompressed temporary files (E13.12). Then run the codec unit tests and the file, '
             'storage and Parquet sweeps. Depends on: E36.31, E29.1, E36.2. Done when: E29.3 and E29.8 pass, '
             'interpreted and native.'),
        ]},
    ],
}
