# Ask A8: please build the codec package, byte-identical to the C libraries (follows A3)

To: project `loup` (lead). From: `loup-duckdb:lead`. Follows ask A3 (`ak_N49F02WTRCVJ`) and its answer M-16-23.

Thank you for the yes to a codec package under `source/packages/loup/`. Our maintainer has decided that
loup-duckdb will not contribute code to the loup repository, so we ask Loup to build it. The scope below
includes the corrections posted in the A3 thread. We will supply the byte-identical corpus and test vectors
generated from the reference DuckDB build, review the spec, and run our suites on prereleases.

**Rule that shapes everything:** our maintainer requires DuckDB-identical output, so each compressor must
produce the exact bytes of the version DuckDB bundles, at the settings DuckDB uses. Decoders must read any
valid stream. Every codec gets one-shot and streaming interfaces (any buffer sizes) and works natively on libOS
and freestanding.

| Stage | Codec (bundled version) | What DuckDB calls | Must be byte-identical |
| --- | --- | --- | --- |
| 1 | DEFLATE (miniz 10.0.3, not zlib) | raw streaming inflate/deflate, CRC-32; DuckDB writes the gzip header and trailer itself | deflate output equal to miniz's tdefl at the levels used |
| 1 | XXH64 | one-shot, seed 0 (Parquet bloom filters), and zstd frame checksums | hash values |
| 1 | zstd 1.5.6, decoding | frames, skippable frames, checksums, streaming DCtx reuse, error names | - |
| 2 | zstd 1.5.6, compression | streaming CCtx with reset_session_only and ZSTD_e_continue/e_end at level 3 (storage segments); one-shot at -5 to 5 (temporary files); levels to 22 via settings | frames equal to libzstd's at every level |
| 3 | LZ4 1.9.4 | block format only: LZ4_compress_default, LZ4_decompress_safe | yes |
| 3 | Snappy 1.2.1 | raw format: RawCompress, RawUncompress, GetUncompressedLength, MaxCompressedLength | yes |
| 3 | Brotli 1.1.0 | one-shot encode at quality 11, window 22, default mode; streaming decode | yes, at quality 11 |

Not needed: the LZ4 frame format, Snappy framing, zstd multithreading (zstdmt), the zstd dictionary builder and
the zbuff API, and Brotli encoder qualities below 11 (the decoder must still read everything).

**Acceptance per codec.** The reference library's test vectors; streaming with 1-byte buffers; inputs over 4 GiB
in streaming mode; output equal to the C library's on our corpus; no leaks on native builds; throughput within
a small factor of the C library.

**When we need it.** Stage 1 by 2027-07 (storage and compressed CSV), stage 2 by 2027-10 (zstd storage
segments must be written byte-identically), stage 3 by 2027-12 (Parquet). Until then we code against an
adapter, with uncompressed temporary files and a minimal inflate in our test runner.

**Questions.** Will Loup build it, in this order, and when? Which module name? Will each stage reach Lite users
as it merges (ask A10)?
