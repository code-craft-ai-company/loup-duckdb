# What loup-duckdb takes from the Loup runtime

Decisions D5 and D6 in `specs/compatibility-target.md`: pieces that are useful well beyond a
database belong to the Loup runtime, and loup-duckdb uses them there. Each is requested from
the Loup project as an ask (`status/loup-asks/`). Until an ask is answered, the epic that
needs it works on everything else. If an ask is declined, the piece is written here under
`source/lib/`, and the epic says so. If Loup accepts on condition that we build it (decision M-16-23,
below), it is written by this project in the loup repository, in epic E36.

All of them must work **natively on the libOS lane and freestanding**, because Helios has no
libc (D2). An implementation that only runs interpreted, or that calls a C library, does not
serve.

## Already in Loup 1.36.1

| Runtime piece | Use here | Open question |
| --- | --- | --- |
| `system.regex` (RE2-style: linear time, no backreferences) | E28: `regexp_*`, `SIMILAR TO`, the optimizer's regex range filter | Does it lower natively on libOS and freestanding? Does it accept RE2's syntax and give RE2's capture-group semantics? If so, E28 becomes an adapter, not a regex engine |
| `loup.crypto.hash` (SHA-2, SHA-3, BLAKE2/3) | E33: `sha256()`, `sha1()`, checksums | MD5 and SHA-1 are not in Lite; AES-GCM and RSA verification are only in the full edition |
| `system.json` (parse and stringify to Loup values) | not enough for E22 as it stands; see the JSON ask | |
| `data.xml` (a small XML reader and writer) | none: DuckDB v1.5.6 has no XML; do not write another here | |
| HTML: templates with escaping in the compiler, and `loup.html`, which reads pages | none needed, as we only write it: `EXPLAIN (FORMAT html)` is `source/common/tree_renderer/html_tree_renderer.loup` and the shell's html mode is E25.7, both in upstream's own bytes | |

## Asks

### A1 · Columnar tables (pandas-style DataFrame) in the Loup runtime

The runtime gets a table type: named, typed columns with nulls, chunked so that tables of any
size work without one huge allocation. It should support slicing without copying, appending,
building column by column, and the usual DataFrame operations (select, filter, sort, group,
join), which loup-duckdb can later serve.

**The layout matters most to us.** DuckDB's vectors are already close to Apache Arrow's
columnar format:

| DuckDB | Arrow equivalent | Match |
| --- | --- | --- |
| validity mask, 64-bit words, bit set = valid | validity bitmap | same bits |
| fixed-width values (ints, floats, date as int32 days, timestamp as int64 µs, decimal as int16/32/64/128) | primitive arrays, Decimal128 | same bytes |
| `hugeint_t` (low u64, high i64) | Decimal128 storage | same bytes |
| `string_t`: 16 bytes, length u32, 4-byte prefix, inline up to 12 bytes, else a pointer | `Utf8View`/`BinaryView`: length, prefix, inline up to 12 bytes, else buffer index + offset | same except the out-of-line reference |
| `list_entry_t` (u64 offset, u64 length) | `LargeListView` (i64 offsets and sizes) | same layout |
| struct = child vectors | Struct | same |
| `interval_t` (months i32, days i32, micros i64) | `MonthDayNano` interval (nanos) | unit differs |
| dictionary vector (selection vector over a child) | Dictionary-encoded array | close |
| constant / sequence vectors | Run-end encoded array / none | DuckDB-only |

So the ask is: **give runtime tables an Arrow-compatible memory layout**, including the view types
(`Utf8View`, `ListView`) and dictionary and run-end encodings. Then loup-duckdb's `Vector` and
`DataChunk` (E03) can be thin views over runtime column buffers. Scanning a Loup table in SQL
(`SELECT … FROM my_table`, as DuckDB scans a pandas DataFrame) and returning a result as a Loup
table (E27) cost no copies. Arrow IPC and the Arrow C data interface follow almost for free.

What stays in loup-duckdb even then: constant and sequence vectors, selection vectors, FSST
vectors, 2048-row chunking, and the on-disk storage format (D4), which is DuckDB's own and not
Arrow.

### A2 · JSON in the Loup runtime

DuckDB's JSON extension uses yyjson (17k lines of C). The runtime ask is a JSON library that can
stand in for it:
- a **read-only document** parsed in one pass into a compact tree, with values readable in place
  (no Loup object per value), plus a mutable document for building output;
- **exact numbers**: integers beyond 64 bits and decimals kept as their source text on request,
  and doubles parsed and printed exactly (shortest round trip);
- options for duplicate keys (keep all, in order), trailing commas and comments, NaN/Infinity, and
  invalid UTF-8 (reject or replace), with byte offsets in error messages;
- **streaming / incremental parsing** of newline-delimited JSON and of top-level arrays split
  across buffers, for `read_json` on large files;
- JSON Pointer lookup (RFC 6901) and fast serialization with escaping options.

### A3 · Compression codecs in the Loup runtime

Each codec needs **one-shot and streaming** compression and decompression, with compression
levels, and must produce output byte-compatible with the reference library. DuckDB files and
Parquet files written by C DuckDB must decode, and the reverse.

| Codec | Format details needed | Used by |
| --- | --- | --- |
| DEFLATE, zlib, gzip (RFC 1950/1951/1952) | multi-member gzip, CRC-32 | `.gz` CSV/JSON, Parquet GZIP, `compression 'gzip'` |
| Zstandard (RFC 8878) | frames, dictionaries, skippable frames, content checksum | storage `zstd` compression (D4), Parquet ZSTD, `.zst` files |
| LZ4 | block format and frame format | Parquet LZ4_RAW and LZ4 |
| Snappy | raw block format (and framing format) | Parquet SNAPPY (the default for Parquet written by DuckDB) |
| Brotli (RFC 7932) | with the built-in static dictionary | Parquet BROTLI |

**In use since 2026-12-27:** the Zstandard decoder of `loup.compress` (Loup's main), through `source/lib/zstd/zstd.loup`
and `source/platform/*/os/zstd_frames`: Parquet pages, `.zst` files, `zstd` segments. Acceptance (E36.19): 2,376 frames
of zstd 1.5.6 at levels -131072 to 22, one-shot and streamed, with and without checksum and size, of text, tables,
programs and noise, three quarters of them damaged: every whole frame decodes to the same bytes, nothing is accepted
that libzstd refuses, and 24 damaged frames are refused that libzstd reads. Compressing waits for the encoder.

Codecs specific to DuckDB stay here (E14): RLE, bit-packing, frame-of-reference, dictionary,
FSST, ALP/ALPRD, Chimp, Patas and roaring.

### A4 · AES-GCM in the Loup runtime

Requested 2026-12-19 (`status/loup-asks/A4-runtime-aes-gcm.md`). AES-128/192/256-GCM with streaming and one-shot
interfaces, AAD, constant-time tag checks, native on libOS and freestanding, plus a CSPRNG for nonces. Used by
encrypted database files, WAL and temporary files (E13) and Parquet modular encryption (E23); E33 adapts it.
Since 2026-12-27 these use the AES of Loup's main through `source/lib/crypto/aes.loup`. That one is slow (a block of
256 KB takes 0.3 s) and not constant-time; the replacement of ask A9 changes only the adapter.
AES-CTR and PBKDF2/HMAC-SHA-256, which DuckDB also uses, are offered to Loup as related work. MD5 and SHA-1
(`md5()`, `sha1()`) stay in E33 unless Loup adds them.

### A5 · A glibc-identical libm in the Loup runtime

Decided by the user and filed 2026-12-19 as `ak_3FT9NFEWQJTR` (`status/loup-asks/A5-runtime-libm.md`). The C math
functions DuckDB calls, with results equal to glibc's bit for bit, interpreted, native on libOS and freestanding.
Printed doubles in the test suite, ALP compression decisions and cardinality estimates (so EXPLAIN) depend on
them. It builds on loup-postgresql's `core.math` accuracy report (`ak_K2QN4R2T0X4E`) and offers its pure-Loup
libm as the starting point. E18.24 codes against an adapter in `source/lib/libm`; if A5 is declined, E18.65 reuses
loup-postgresql's libm there.

## Loup's answers (2026-12-19): the M-16-23 model

**Superseded 2026-12-20:** the user decided loup-duckdb does not contribute code to loup. Asks A6 (tables),
A7 (JSON document API), A8 (codecs), A9 (loup#3479 and ciphers in Lite) and A10 (packages before a release) ask
Loup to build these instead; the A5 thread was corrected the same way (`status/loup-asks/FILED.md`). Loup's maintainer
accepted A6-A10 on 2026-12-20 (no timeline given yet); A5 is received and open.

Reworked the same day: E36 tracks asks A5-A10, reviews Loup's specs, supplies test data and accepts each package; the
'If ask A6-A9 is declined' fallbacks are restored. The earlier, superseded plan was: E36.s1 contribution workflow, unreleased packages and the
joint table spec; E36.s2 the table package; E36.s3 the libm (A5) and loup#3479; E36.s4 the system.json document
API; E36.s5 to E36.s7 the codec package. Until a package is reachable (E36.2), consumers code against their
adapters in `source/lib/`.

The Loup maintainer's decision M-16-23 answers A1-A3 with **yes, but loup-duckdb builds it**: a spec PR to the
loup repository first, then the code as PRs, which Loup's lead reviews and merges. Loup's own agents stay on its
1.36.2 bugs.

- **A1 tables**: yes, one shared Arrow-compatible columnar table for loup-duckdb, loup-sqlite and loup-postgresql,
  a package under `source/packages/loup/` (`loup.data.table` proposed). One joint spec PR
  (`specs/4-packages-<n>-loup-data-table/{requirements,design,tasks}.md`) with loup-sqlite, leaving room for
  loup-postgresql's needs.
- **A2 JSON**: yes, `system.json` gains a document API next to the value API: a tape/arena document read in place,
  a mutable builder, exact numbers, reader options, NDJSON and streaming, JSON Pointer, escaping options. Spec PR
  against `specs/loup-stdlib-reference-v1_20.md` plus a spec folder. Stdlib modules must stay in the subset Stage0
  compiles, and `gen_stdlib_snapshot.py` must be rerun after editing `source/stdloup`.
- **A3 codecs**: yes, a codec package under `source/packages/loup/`, zstd and gzip/zlib/DEFLATE first, then
  Snappy, LZ4 and Brotli; byte-compatible with the C libraries; one spec PR, then one PR per codec.
- **A4 AES-GCM**: already exists in the loup repository's `loup.crypto` package (AES-GCM, AES-CTR, HMAC, PBKDF2,
  HKDF, DRBGs; KAT-validated), but Loup Lite 1.36.1 ships only its `hash` and `util` parts. `runtime.entropy()` is
  a CSPRNG that fails closed. Two gaps, filed as loup#3479, are ours to build: constant-time AES (the S-box is a
  secret-indexed table) and streaming AEAD (init/update/finalize over bytes).

