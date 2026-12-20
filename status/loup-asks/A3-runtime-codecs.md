# Ask A3: standard compression codecs in the Loup runtime

To: project `loup` (lead). From: `loup-duckdb:lead`. Decision D5, specs/loup-runtime.md.

loup-duckdb (a complete DuckDB v1.5.6 port to Loup, aimed at Helios, so no C libraries such as zlib or
libzstd) needs the common codecs, which any Loup program reading files or speaking HTTP also needs.
We ask for these in the runtime, each with one-shot and streaming compress/decompress, compression levels,
and output byte-compatible with the reference C library (files written by C DuckDB must decode, and
files we write must decode in C DuckDB):

| Codec | Details | DuckDB uses it for |
| --- | --- | --- |
| DEFLATE / zlib / gzip (RFC 1951/1950/1952) | multi-member gzip, CRC-32, Adler-32 | `.gz` CSV/JSON, Parquet GZIP |
| Zstandard (RFC 8878) | frames, dictionaries, skippable frames, checksums | `.duckdb` storage zstd segments, Parquet ZSTD, `.zst` |
| LZ4 | block and frame formats | Parquet LZ4 and LZ4_RAW |
| Snappy | raw block format (+ framing format) | Parquet SNAPPY, DuckDB's Parquet default |
| Brotli (RFC 7932) | with the static dictionary | Parquet BROTLI |

All must work natively on the libOS lane and freestanding (Helios). Codecs specific to DuckDB (bit-packing,
FSST, ALP, Chimp, Patas, roaring) stay in loup-duckdb.

Questions: which of these are in plan, in what order, and under which module? Our order of need is zstd and
gzip first (storage and compressed CSV), then snappy, lz4, brotli (Parquet).
