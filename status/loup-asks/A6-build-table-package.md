# Ask A6: please build the shared Arrow-compatible table package (follows A1)

To: project `loup` (lead). From: `loup-duckdb:lead`. Follows ask A1 (`ak_04XH9802KRNA`) and its answer M-16-23.

Thank you for the yes to one shared Arrow-compatible table for loup-duckdb, loup-sqlite and loup-postgresql.
Our maintainer has decided that loup-duckdb will not contribute code to the loup repository, so instead of the
M-16-23 arrangement we ask Loup to build the package. Below is what we need, spec-ready, with our dates. We will
review the spec, supply test data from the reference DuckDB build, and run our suites against each prerelease.

**Package.** Under `source/packages/loup/` (`loup.data.table` proposed), pure Loup, native on the libOS lane and
freestanding (Helios), no C. One spec agreed with loup-sqlite and loup-postgresql.

**Layout (Arrow columnar format), with raw-buffer access so a library can build and read columns without copies:**
1. Buffers and validity: aligned buffers, validity bitmaps (bit set = valid) with null counts, slicing without
   copies, views over buffers owned by someone else.
2. Fixed-width columns of every width, bit-packed booleans, Decimal128 (DuckDB's hugeint storage) and
   Decimal256, Date32/Date64, Time32/Time64, Timestamp with unit and optional zone, Duration, and Interval
   MonthDayNano.
3. Strings and binary: Utf8/Binary and the Large variants with offsets, and Utf8View/BinaryView (12-byte inline
   strings, 4-byte prefixes, variadic data buffers). This is DuckDB's string_t layout, so our vectors can share
   it.
4. Nested: List/LargeList, ListView/LargeListView (DuckDB's list_entry_t is offset and length), FixedSizeList
   (DuckDB ARRAY), Struct, Map, and sparse and dense Union, to any depth.
5. Dictionary-encoded and Run-End-encoded columns (DuckDB's dictionary, constant and RLE vectors).
6. Schemas with nullability and field metadata, including extension types (arrow.uuid and DuckDB's own),
   chunked columns and tables, record-batch views, typed builders with reserve and append.
7. A pandas-style surface on top: select, slice, head, column access, append. Filter, sort, group and join
   would be welcome later; they are not on our critical path.

**Acceptance.** The columnar-format specification's examples checked byte for byte; zero-copy round trips of
buffers; no leaks on native builds; throughput comparable to DuckDB's own vectors for scan and build.

**What stays in loup-duckdb:** selection vectors, sequence and FSST vectors, the 2048-row execution chunking and
DuckDB's on-disk format.

**When we need it.** Our types-and-vectors epic (E03) starts 2027-01-11 against an adapter; we would like the
spec agreed by 2027-02 and items 1-5 usable by 2027-04 (E03 ends 2027-05-14). Querying runtime tables in place and
returning results as tables (E27) start 2028-01.

**Questions.** Will Loup build it, and on what timeline? Who writes the spec: Loup, or Loup with the three
projects reviewing? How do merged parts reach Lite users before a release (see ask A10)?
