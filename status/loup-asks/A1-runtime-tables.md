# Ask A1: columnar tables (pandas-style DataFrame) in the Loup runtime

To: project `loup` (lead). From: `loup-duckdb:lead`. Decision D6, specs/loup-runtime.md.

loup-duckdb is a complete port of DuckDB v1.5.6 to Loup, aimed at Helios, where there is no libc. We would
like a pandas-style table type in the Loup runtime: named, typed, nullable columns, chunked so that
tables of any size need no single huge allocation. It should support slicing without copying, appending,
building column by column, and select/filter/sort/group/join. loup-duckdb will use these tables for its
own vectors, scan them in SQL in place (as DuckDB scans pandas DataFrames), and return query results as
runtime tables.

The request that matters most to us: an Arrow-compatible memory layout. DuckDB's vectors already
match Arrow nearly byte for byte:
- validity: bitmap, bit set = valid (DuckDB uses 64-bit words of the same bits);
- fixed-width values: ints, floats, date (int32 days), timestamp (int64 µs), decimal as int16/32/64/128,
  and 128-bit integers (DuckDB's hugeint is low u64 + high i64, which is Decimal128's storage);
- strings: DuckDB's string_t is 16 bytes (u32 length, 4-byte prefix, up to 12 bytes inline). That is
  Arrow's Utf8View/BinaryView, except that a long string holds a pointer where Arrow holds a buffer
  index and offset;
- lists: u64 offset + u64 length per row = Arrow LargeListView; structs = child arrays;
- intervals: months i32, days i32, micros i64 (Arrow MonthDayNano uses nanoseconds);
- dictionary and run-end encoded arrays.

So we ask for: an Arrow columnar layout with the view types (Utf8View, BinaryView, ListView/LargeListView),
Dictionary and Run-End encodings, Decimal128 (and 256 if cheap), timestamps with a unit and optional time
zone, and nested Struct/List/Map/Union. Access to the raw buffers, so a library can build and read
columns without copying. Working natively on the libOS lane and freestanding. Arrow IPC read/write
and the Arrow C data interface would be welcome later.

What stays in loup-duckdb: constant, sequence and FSST vectors, selection vectors, the 2048-row execution
chunking, and DuckDB's on-disk format.

Questions for you: is this in Loup's plans, and under which module (`data.table`?); is an Arrow-compatible
layout acceptable; and a rough timeline. Until it lands, loup-duckdb's E03 (types and vectors) writes its
vectors against a small adapter so that we can switch with little churn.
