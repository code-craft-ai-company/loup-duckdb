"""E36 Loup runtime packages built here under M-16-23 (roadmap source; see tools/roadmap/roadmap_data.py for the conventions).

Loup's maintainer answered asks A1-A3 (and the gaps of A4) with decision M-16-23: yes, but loup-duckdb writes
them, spec PR first, then code as PRs to the loup repository that Loup's lead reviews and merges
(specs/loup-runtime.md, decision D11). Paths prefixed `loup:` are in the loup repository; everything else is here.
Segments run in the order the engine needs the pieces; each consumer epic codes against its adapter in source/lib
until the package ships (E36.2), then switches (E03.4, E22.2, E29.16, E33.6, E18.24).
"""

from epics._common import F, T

Z = 'third_party/zstd/'
B = 'third_party/brotli/'
MZ = 'third_party/miniz/'

EPIC = {
    "key": 'E36', "title": 'E36 Loup runtime packages built here (M-16-23): tables, JSON, codecs, crypto, libm',
    "start": '2026-12-21', "end": '2028-01-14',
    "segments": [
        {"key": 'E36.s1', "title": 'Contribution process, unreleased packages and the joint table spec',
         "start": '2026-12-21', "end": '2027-01-29', "items": [
            ('E36.1', 'Contribution workflow for the loup repository', T, 'p1',
             'Loup: specs/loup-contributing.md. How loup-duckdb contributes under M-16-23, from ../loup/CLAUDE.md and '
             'its specs conventions: one branch and PR per change, spec folders '
             '(specs/<n>-<area>-<n>-<name>/{requirements,design,tasks}.md) before code, stdlib modules written in the '
             'language subset Stage0 compiles and gen_stdlib_snapshot.py rerun after editing source/stdloup, packages '
             'under source/packages/loup/, loup CI green, review and merge by loup:lead, status in the ask threads '
             'and status/loup-asks/FILED.md. Licences of ported code recorded per package (zstd, lz4 and snappy BSD; '
             'miniz, brotli, yyjson and CORE-MATH MIT; ARM optimized-routines MIT or Apache-2.0); no LGPL code. '
             'Depends on: E00.1. Done when: the note is reviewed by the user and the first spec PR (E36.3) follows it.'),
            ('E36.2', 'Building against loup packages before they ship in Loup Lite', T, 'p1',
             'Loup: tools/env.sh, tools/loup-packages.sh. A package merged into loup main reaches Loup Lite only with a '
             'release, but loup-duckdb needs it on LOUPPATH for loup test and loup build --runtime libos as soon as '
             'it merges (or while its PR is open). Pin a loup commit, fetch only the packages used into '
             '$LOUP_DUCKDB_SCRATCH, put them on LOUPPATH after source/, and refuse a stale pin; the same for Helios '
             'builds (E34). Settle with loup:lead whether Lite will ship loup.crypto\'s aead/, cipher/ and random/ '
             '(Lite 1.36.1 ships only hash/ and util/; question asked in the A4 thread). Depends on: E36.1. Done '
             'when: a unit test imports loup.crypto.aead from the pinned commit, interpreted and native.'),
            ('E36.3', 'Joint spec PR: one Arrow-compatible table package with loup-sqlite and loup-postgresql', T, 'p1',
             'Loup: loup:specs/4-packages-<n>-loup-data-table/{requirements,design,tasks}.md. One spec, written with '
             'loup-sqlite:lead (its dataframe-bridge note, section 1) and leaving room for loup-postgresql (results '
             'and COPY, scanning tables in place from SQL, the PostgreSQL type mapping). The package name is settled '
             'here (loup.data.table proposed). Content from specs/loup-runtime.md A1: Arrow layout with validity '
             'bitmaps, fixed-width columns, Utf8View/BinaryView (DuckDB string_t), LargeListView (list_entry_t), '
             'FixedSizeList (ARRAY), Struct, Map, Union, Dictionary and Run-End, Decimal128 (hugeint storage) and '
             'MonthDayNano (interval_t); chunked columns, schemas with nullability and metadata, builders, slicing, '
             'raw-buffer access for zero-copy use, libOS and freestanding, no C. Records how each DuckDB type maps '
             '(UHUGEINT, BIT, BIGNUM, TIME_TZ, ENUM, UUID, VARIANT, GEOMETRY). Depends on: E36.1, E03.1. Done when: '
             'merged by loup:lead with loup-sqlite\'s and loup-postgresql\'s sign-off.'),
        ]},
        {"key": 'E36.s2', "title": 'The shared table package (A1)',
         "start": '2027-02-01', "end": '2027-04-16', "items": [
            ('E36.4', 'Buffers, validity bitmaps, fixed-width and boolean columns', F, 'p1',
             'Loup: loup:source/packages/loup/data/table/ (name per E36.3). Aligned buffers with raw access, '
             'validity bitmaps with null counts, primitive columns of every width, bit-packed booleans, slicing '
             'without copies. Shared with loup-sqlite: split the work with it per the spec\'s tasks.md. Depends on: '
             'E36.3. Done when: the package tests pass interpreted and native, with the Arrow layout checked '
             'byte for byte against spec examples.'),
            ('E36.5', 'String and binary columns: offsets and view layouts', F, 'p1',
             'Loup: loup:source/packages/loup/data/table/. Utf8/Binary and LargeUtf8/LargeBinary with offsets, and '
             'Utf8View/BinaryView with 12-byte inline strings, 4-byte prefixes and variadic data buffers, which is '
             'DuckDB\'s string_t layout, so E03 vectors can share them. Depends on: E36.4. Done when: package tests '
             'pass, including views over buffers owned elsewhere.'),
            ('E36.6', 'Nested columns: lists, list views, fixed-size lists, structs, maps and unions', F, 'p1',
             'Loup: loup:source/packages/loup/data/table/. List/LargeList, ListView/LargeListView (DuckDB\'s '
             'list_entry_t offset and length), FixedSizeList (ARRAY), Struct, Map and sparse/dense Union, nested to any '
             'depth. Depends on: E36.5. Done when: package tests pass for every nesting the E03 type suite uses.'),
            ('E36.7', 'Dictionary and run-end columns, decimals and temporal types', F, 'p2',
             'Loup: loup:source/packages/loup/data/table/. Dictionary-encoded columns (DuckDB dictionary vectors), '
             'Run-End encoded columns (constant and RLE vectors), Decimal128 and Decimal256, Date32/Date64, '
             'Time32/Time64, Timestamp with units and zone, Duration and Interval MonthDayNano. Depends on: E36.4. '
             'Done when: package tests pass.'),
            ('E36.8', 'Tables, schemas, chunking and builders', F, 'p1',
             'Loup: loup:source/packages/loup/data/table/. Schemas with field metadata (extension types such as '
             'arrow.uuid and DuckDB\'s own), chunked columns and tables, record-batch views, typed builders with '
             'reserve and append, and the pandas-style surface the spec agrees (select, slice, head, column access). '
             'Depends on: E36.6, E36.7. Done when: loup-duckdb\'s E03 adapter and loup-sqlite\'s bridge both run '
             'their tests on it.'),
            ('E36.9', 'Table package conformance, performance and merge', T, 'p1',
             'Loup: loup:source/packages/loup/data/table/tests/. Arrow layout conformance (the columnar format '
             'specification\'s examples), the leak check on native builds, scan and build throughput against '
             'DuckDB\'s own vectors, and the PRs merged by loup:lead. Depends on: E36.8. Done when: merged and '
             'reachable through E36.2.'),
        ]},
        {"key": 'E36.s3', "title": 'glibc-compatible libm (A5) and the loup.crypto gaps (loup#3479)',
         "start": '2027-04-19', "end": '2027-05-28', "items": [
            ('E36.10', 'glibc-compatible libm next to libos_math (A5)', F, 'p1',
             'Loup: loup:source/runtime/libos/ or a package, per Loup\'s answer to A5 (ak_3FT9NFEWQJTR). Loup main '
             'already has libos_math (CORE-MATH, correctly rounded). What DuckDB still needs is glibc\'s bits where '
             'glibc is not correctly rounded: exp, log and pow (ARM optimized-routines) and log10, sinh, cosh and tanh '
             '(fdlibm-derived), the same on the interpreted lane. With loup-postgresql\'s agreement, contribute its '
             'port/libm_aor.loup and port/libm_fdlibm.loup, with the exact fma of port/libm_fp.loup. If Loup builds '
             'it itself, this item tracks it. Depends on: E36.1, E00.48. Done when: merged, and E18.24\'s '
             'differential test passes on it interpreted and native.'),
            ('E36.11', 'Constant-time AES in loup.crypto (loup#3479, part 1)', F, 'p1',
             'Upstream: third_party/mbedtls/library/aes.cpp, third_party/mbedtls/library/constant_time.cpp, '
             'third_party/mbedtls/library/platform_util.cpp. Loup: loup:source/packages/loup/crypto/cipher/. '
             'loup.crypto\'s AES indexes its S-box table with secret bytes, which its own spec (section 7.2) '
             'forbids. Replace it with a bitsliced or computed AES for 128/192/256-bit keys, key schedules '
             'included, and wipe key material after use. mbedtls is the behaviour reference only. Depends on: '
             'E36.1. Done when: the NIST AES vectors pass, a timing test shows no key- or data-dependent variation, '
             'and loup:lead merges it.'),
            ('E36.12', 'Streaming AEAD over bytes in loup.crypto (loup#3479, part 2)', F, 'p1',
             'Upstream: third_party/mbedtls/library/gcm.cpp, third_party/mbedtls/library/cipher.cpp, '
             'third_party/mbedtls/library/cipher_wrap.cpp. Loup: loup:source/packages/loup/crypto/aead/. GCM today is '
             'one-shot over list[int]. Add init/update/finalize over bytes, with AAD, 12-byte nonces, 16-byte tags, '
             'a constant-time, fail-closed tag check, and streaming CTR, matching the calls DuckDB makes for blocks, '
             'WAL, temporary files and Parquet pages (E33.6). Depends on: E36.11. Done when: the NIST GCM vectors pass '
             'with 1-byte updates, and loup:lead merges it.'),
        ]},
        {"key": 'E36.s4', "title": 'system.json document API (A2)',
         "start": '2027-06-01', "end": '2027-07-30', "items": [
            ('E36.13', 'Spec PR: the system.json document API', T, 'p1',
             'Loup: loup:specs/loup-stdlib-reference-v1_20.md, plus a spec folder. A document API next to the value '
             'API, from what DuckDB calls in third_party/yyjson (the inventory of E22.1): the engine core (profiler '
             'output, the JSON EXPLAIN renderer, VARIANT casts, GEOMETRY CRS, Arrow extension types, StringUtil JSON '
             'maps) and the JSON extension. Reader flags, exact numbers, mutable documents, writer options, NDJSON and '
             'streaming, JSON Pointer. Stage0 subset; any fast path that needs more goes to a package, so the spec '
             'says which. Depends on: E36.1. Done when: merged by loup:lead.'),
            ('E36.14', 'Tape document reader: one pass, read in place, exact numbers', F, 'p1',
             'Loup: loup:source/stdloup/system/json/. A one-pass parser into a compact read-only tape or arena with '
             'strings read in place, the yyjson reader flags DuckDB sets (comments, trailing commas, Inf/NaN, '
             'invalid Unicode allowed, stop when done), big integers and decimals kept as source text, correctly '
             'rounded doubles, duplicate keys kept in order, and errors with byte offsets and yyjson\'s messages. '
             'Depends on: E36.13. Done when: JSONTestSuite and yyjson\'s reader cases pass, and loup:lead '
             'merges it.'),
            ('E36.15', 'Mutable documents and the writer', F, 'p1',
             'Loup: loup:source/stdloup/system/json/. Mutable documents built value by value or copied from a tape '
             'document, compact and pretty writing with yyjson\'s escaping options (slashes, Unicode), '
             'shortest-round-trip doubles, NaN and Infinity as DuckDB writes them, and exact numbers written back '
             'unchanged. Depends on: E36.14. Done when: output equals yyjson\'s byte for byte on a corpus recorded '
             'from the reference, and loup:lead merges it.'),
            ('E36.16', 'Streaming NDJSON, arrays split across buffers and JSON Pointer', F, 'p1',
             'Loup: loup:source/stdloup/system/json/. Parsing one value and stopping where it ends, resumable parsing '
             'of top-level arrays and newline-delimited documents split across buffers (read_json), and JSON Pointer '
             '(RFC 6901) lookups as json_extract uses them. Then conformance, the native leak check and a performance '
             'comparison with yyjson. Depends on: E36.14. Done when: merged, and E22.2\'s adapter runs on it through '
             'E36.2.'),
        ]},
        {"key": 'E36.s5', "title": 'Codec package I: spec, DEFLATE, XXH64 and zstd decoding (A3)',
         "start": '2027-08-02', "end": '2027-09-30', "items": [
            ('E36.17', 'Spec PR: the codec package', T, 'p1',
             'Loup: loup:specs/4-packages-<n>-loup-codec/. One codec package (zstd and DEFLATE first, then Snappy, '
             'LZ4 and Brotli). Each codec gets one-shot and streaming compress and decompress, with levels. Output must '
             'be byte-identical to the versions DuckDB bundles (zstd 1.5.6, miniz 10.0.3, lz4 1.9.4, snappy 1.2.1, '
             'brotli 1.1.0) and must work on libOS and freestanding. It also gives XXH64 and CRC-32/Adler-32. The '
             'call inventory and the byte-identical list come from E29.1. Depends on: E36.1, E29.1. Done when: merged '
             'by loup:lead.'),
            ('E36.18', 'DEFLATE decoding: inflate, CRC-32, Adler-32, zlib and gzip containers', F, 'p1',
             'Upstream: ' + MZ + 'miniz.cpp, ' + MZ + 'miniz.hpp. Loup: loup:source/packages/loup/codec/deflate/. The '
             'tinfl part of miniz: inflate for stored, fixed and dynamic Huffman blocks, one-shot and streaming with '
             'any buffer sizes, CRC-32 and Adler-32, the zlib and gzip containers with multi-member gzip. DuckDB '
             'writes and parses its own gzip header and trailer around raw DEFLATE (E02.28). The zip-archive half of '
             'miniz is not used and is dropped. Depends on: E36.17. Done when: everything in the E29.3 corpus '
             'inflates, and loup:lead merges it.'),
            ('E36.19', "DEFLATE encoding identical to miniz's tdefl", F, 'p1',
             'Upstream: ' + MZ + 'miniz.cpp, ' + MZ + 'miniz.hpp. Loup: loup:source/packages/loup/codec/deflate/. The '
             'tdefl compressor with its exact hash chains, lazy matching, block boundaries and Huffman table choices '
             'at the levels DuckDB uses, one-shot and streaming (flush modes), so gzip output equals miniz\'s byte '
             'for byte. Depends on: E36.18. Done when: the output equals miniz\'s on the E29.3 corpus at every level '
             'used, and loup:lead merges it.'),
            ('E36.20', 'XXH64', F, 'p1',
             'Upstream: ' + Z + 'common/xxhash.cpp. Loup: loup:source/packages/loup/codec/xxhash/. XXH64, one-shot '
             'and streaming, little-endian, with the exact handling of 1- to 31-byte tails. zstd frame checksums use '
             'it, and so do Parquet bloom filters (seed 0, E29.2). Depends on: E36.17. Done when: the reference '
             'vectors pass, and loup:lead merges it.'),
            ('E36.21', 'zstd frame decoding, decompression contexts and streaming', F, 'p1',
             'Upstream: ' + Z + 'decompress/zstd_decompress.cpp, ' + Z + 'decompress/zstd_ddict.cpp, '
             + Z + 'common/zstd_common.cpp, ' + Z + 'common/error_private.cpp. Loup: '
             'loup:source/packages/loup/codec/zstd/. Frame headers, skippable frames, window sizes, content checksums '
             '(XXH64), DCtx reuse, the streaming decompressor with any buffer sizes, error codes and names, and '
             'dictionaries by ID, which RFC 8878 requires though DuckDB does not use them. Depends on: E36.20, '
             'E36.22. Done when: every zstd frame in the E29.3 corpus decodes one-shot and streaming, and loup:lead '
             'merges it.'),
            ('E36.22', 'zstd block decoding: literals, sequences and FSE', F, 'p1',
             'Upstream: ' + Z + 'decompress/zstd_decompress_block.cpp, ' + Z + 'common/fse_decompress.cpp, '
             + Z + 'common/entropy_common.cpp. Loup: loup:source/packages/loup/codec/zstd/. Raw, RLE and compressed '
             'blocks, literal sections, FSE table decoding and the sequence decoder with repeat offsets and long '
             'offsets. Depends on: E36.23. Done when: block-level vectors from the reference library pass.'),
            ('E36.23', 'zstd Huffman decoding', F, 'p1',
             'Upstream: ' + Z + 'decompress/huf_decompress.cpp. Loup: loup:source/packages/loup/codec/zstd/. Huffman '
             'table reading and the single-stream and 4-stream decoders (X1 and X2). The decoded output must be '
             'identical; speed comes from table layout, and the C code\'s assembly paths are dropped. Depends on: '
             'E36.17. Done when: literal-section vectors pass.'),
        ]},
        {"key": 'E36.s6', "title": 'Codec package II: zstd compression byte-identical to libzstd 1.5.6 (A3)',
         "start": '2027-10-01', "end": '2027-11-26', "items": [
            ('E36.24', 'zstd compressor: parameters, level tables, compression contexts and streaming', F, 'p1',
             'Upstream: ' + Z + 'compress/zstd_compress.cpp. Loup: loup:source/packages/loup/codec/zstd/. The first '
             'half of zstd_compress.cpp: compression parameters and the default level tables (levels -5 to 22, by '
             'source size), CCtx and CCtx_params, reset_session_only reuse, the streaming API with ZSTD_e_continue, '
             'ZSTD_e_flush and ZSTD_e_end, and frame headers and checksums. Storage segments use level 3 streaming; '
             'temporary files use -5 to 5 one-shot. Depends on: E36.21. Done when: frames for the E29.3 corpus equal '
             'libzstd\'s, once E36.25 to E36.30 are in.'),
            ('E36.25', 'zstd compressor: block compression, sequence store and repeat offsets', F, 'p1',
             'Upstream: ' + Z + 'compress/zstd_compress.cpp. Loup: loup:source/packages/loup/codec/zstd/. The second '
             'half of zstd_compress.cpp: the match-state window and its updates, the sequence store, repeat-offset '
             'bookkeeping, the block compressor dispatching to the strategy of the level (E36.28 to E36.30), and '
             'raw and RLE block fallbacks with their exact thresholds. Depends on: E36.24. Done when: block outputs '
             'equal libzstd\'s for each strategy as it lands.'),
            ('E36.26', 'zstd entropy coding I: Huffman compression, histograms and literals', F, 'p1',
             'Upstream: ' + Z + 'compress/huf_compress.cpp, ' + Z + 'compress/hist.cpp, '
             + Z + 'compress/zstd_compress_literals.cpp. Loup: loup:source/packages/loup/codec/zstd/. Histogram '
             'counting, Huffman tree building with the library\'s exact depth limiting and table reuse decisions, '
             'and literal-section encoding (raw, RLE, compressed, treeless). Depends on: E36.25. Done when: literal '
             'sections equal libzstd\'s on the corpus.'),
            ('E36.27', 'zstd entropy coding II: FSE compression, sequences and superblocks', F, 'p1',
             'Upstream: ' + Z + 'compress/fse_compress.cpp, ' + Z + 'compress/zstd_compress_sequences.cpp, '
             + Z + 'compress/zstd_compress_superblock.cpp. Loup: loup:source/packages/loup/codec/zstd/. FSE '
             'normalization and table building, the choice between predefined, RLE, repeat and new tables by '
             'estimated cost, sequence encoding, and target-cblock-size superblocks. Depends on: E36.26. Done when: '
             'sequence sections equal libzstd\'s on the corpus.'),
            ('E36.28', 'zstd match finders: fast and double-fast', F, 'p1',
             'Upstream: ' + Z + 'compress/zstd_fast.cpp, ' + Z + 'compress/zstd_double_fast.cpp. Loup: '
             'loup:source/packages/loup/codec/zstd/. The strategies of the negative levels and levels 1 to 4, '
             'including level 3 that storage segments use, with dictionary-match-state variants only as far as '
             'DuckDB reaches them. Depends on: E36.25. Done when: whole frames at levels -5 to 4 equal libzstd\'s on '
             'the corpus.'),
            ('E36.29', 'zstd match finders: greedy, lazy, lazy2 and btlazy2', F, 'p2',
             'Upstream: ' + Z + 'compress/zstd_lazy.cpp. Loup: loup:source/packages/loup/codec/zstd/. Hash chains, '
             'the row-based match finder and the binary trees of the lazy strategies (levels 5 to 15), with the '
             'row-hash choice exactly as libzstd makes it. Depends on: E36.28. Done when: whole frames at levels 5 '
             'to 15 equal libzstd\'s on the corpus.'),
            ('E36.30', 'zstd optimal parsing (btopt, btultra) and long-distance matching', F, 'p2',
             'Upstream: ' + Z + 'compress/zstd_opt.cpp, ' + Z + 'compress/zstd_ldm.cpp. Loup: '
             'loup:source/packages/loup/codec/zstd/. The optimal parsers of levels 16 to 22 with their price models, '
             'and long-distance matching where the parameters enable it. Multithreaded compression '
             '(zstdmt_compress.cpp), the dictionary builder (dict/) and the deprecated zbuff API (deprecated/) are '
             'dropped: DuckDB does not use them. Depends on: E36.29. Done when: whole frames at levels 16 to 22 '
             'equal libzstd\'s on the corpus.'),
        ]},
        {"key": 'E36.s7', "title": 'Codec package III: LZ4, Snappy and Brotli, and conformance (A3)',
         "start": '2027-11-29', "end": '2028-01-14', "items": [
            ('E36.31', 'LZ4 block format', F, 'p1',
             'Upstream: third_party/lz4/lz4.cpp. Loup: loup:source/packages/loup/codec/lz4/. '
             'LZ4_compress_default (acceleration 1, with the hash table and skip strategy exactly as lz4 1.9.4) and '
             'LZ4_decompress_safe with its bounds checks. Parquet\'s LZ4 and LZ4_RAW need no frame format. Depends '
             'on: E36.17. Done when: the output equals lz4\'s on the E29.3 corpus, and loup:lead merges it.'),
            ('E36.32', 'Snappy raw format', F, 'p1',
             'Upstream: third_party/snappy/. Loup: loup:source/packages/loup/codec/snappy/. RawCompress (fragment '
             'size, hash table sizing and emit rules of snappy 1.2.1), RawUncompress, GetUncompressedLength and '
             'MaxCompressedLength; the sink/source plumbing and the C++ platform stubs are not ported. Depends on: '
             'E36.17. Done when: the output equals snappy\'s on the E29.3 corpus, and loup:lead merges it.'),
            ('E36.33', 'Brotli shared data: static dictionary, transforms and context tables', T, 'p2',
             'Upstream: ' + B + 'common/. Loup: loup:source/packages/loup/codec/brotli/. The 122 KiB static '
             'dictionary, the transform list and the context lookup tables, as data generated from the bundled '
             'sources by a script (never typed by hand), with a check that regenerating gives identical bytes. '
             'Depends on: E36.17. Done when: the generated tables equal the C ones byte for byte.'),
            ('E36.34', 'Brotli decoder', F, 'p2',
             'Upstream: ' + B + 'dec/, ' + B + 'include/brotli/decode.h. Loup: loup:source/packages/loup/codec/brotli/. '
             'The bit reader, Huffman and prefix-code tables, the metablock state machine with context modeling, '
             'distance codes, ring buffer and dictionary references with transforms, and streaming input. It must '
             'decode any valid stream, not only DuckDB\'s. Depends on: E36.33. Done when: the brotli test-data '
             'streams and the E29.3 corpus decode, and loup:lead merges it.'),
            ('E36.35', 'Brotli encoder at quality 11: Zopfli backward references and the static dictionary', F, 'p2',
             'Upstream: ' + B + 'enc/backward_references_hq.cpp, ' + B + 'enc/brotli_hash.h, ' + B + 'enc/static_dict.cpp, '
             + B + 'enc/static_dict_lut.h, ' + B + 'enc/dictionary_hash.cpp, ' + B + 'enc/literal_cost.cpp, '
             + B + 'enc/find_match_length.h. Loup: loup:source/packages/loup/codec/brotli/. DuckDB writes Brotli '
             'only at BROTLI_DEFAULT_QUALITY (11) and window 22, which takes the HQ Zopfli path: the binary-tree '
             'hasher, static-dictionary matches and the iterative cost model. The lower-quality paths '
             '(compress_fragment, compress_fragment_two_pass, and backward_references.cpp for qualities 2 to 9) '
             'are dropped unless the spec review keeps them. Depends on: E36.33. Done when: commands for the E29.3 '
             'corpus equal the C encoder\'s at quality 11.'),
            ('E36.36', 'Brotli encoder: block splitting, clustering, metablocks and the bit stream', F, 'p2',
             'Upstream: ' + B + 'enc/block_splitter.cpp, ' + B + 'enc/cluster.cpp, ' + B + 'enc/cluster.h, '
             + B + 'enc/metablock.cpp, ' + B + 'enc/brotli_bit_stream.cpp, ' + B + 'enc/histogram.cpp, '
             + B + 'enc/bit_cost.cpp, ' + B + 'enc/entropy_encode.cpp. Loup: loup:source/packages/loup/codec/brotli/. '
             'HQ block splitting and context modeling, histogram clustering, metablock building and the bit-stream '
             'writer with its Huffman code storage. Depends on: E36.35. Done when: metablocks equal the C '
             'encoder\'s at quality 11 on the corpus.'),
            ('E36.37', 'Brotli encoder driver and one-shot API', F, 'p2',
             'Upstream: ' + B + 'enc/encode.cpp, ' + B + 'include/brotli/encode.h. Loup: '
             'loup:source/packages/loup/codec/brotli/. BrotliEncoderCompress and BrotliEncoderMaxCompressedSize at '
             'DuckDB\'s quality, window and mode: parameter sanitizing, the ring buffer, metablock decisions and '
             'last-block handling, with the small helpers (command, memory, fast_log, utf8_util). Depends on: '
             'E36.36. Done when: the output equals brotli 1.1.0\'s on the E29.3 corpus, and loup:lead merges it.'),
            ('E36.38', 'Codec package conformance, performance and leak check', T, 'p1',
             'Loup: loup:source/packages/loup/codec/tests/. Per codec: the reference libraries\' test vectors, '
             'streaming with 1-byte buffers, inputs over 4 GiB, and the byte-identical corpus. Then the native leak '
             'check and throughput against the C libraries on the reference build. Depends on: E36.19, E36.30, '
             'E36.32, E36.37. Done when: all of it is in loup CI, and E29.16 switches loup-duckdb over.'),
        ]},
    ],
}
