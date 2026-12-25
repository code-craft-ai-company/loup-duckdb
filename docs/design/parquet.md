# Parquet (E23)

Upstream: `extension/parquet`, about 20 000 lines of C++ with the format's generated classes. Here it is
`source/extension/parquet`, with codecs in `source/lib` (`snappy`, `lz4`, `deflate`, `xxhash`, `thrift`).

## The format

- `lib/thrift/compact_protocol.loup` reads and writes the compact protocol from and to memory.
  `format/parquet_types.loup` has a class for each struct of the format. `tools/codegen/thrift_to_loup.loup` makes it
  from upstream's `parquet.thrift`; it is never edited by hand. Enums are ints with constants, a field that may be
  missing has a flag `has…`.
- A page is read into a buffer of its own. The strings of a vector point into it, and the vector keeps it
  (`addStringBuffer`), so no text is copied twice.

## Reading

- `parquet_file.loup` is what the column readers need of a file. They do not know `ParquetReader`, which would be an
  import cycle (upstream has one between headers).
- One class, `ParquetColumnReader`, reads pages and drives the encodings (dictionary, delta, RLE, byte stream split)
  itself. The classes in `reader/` only turn the values of a page into those of a vector. Levels at address 0 mean that
  no value is NULL and nothing repeats.
- Prefetching: files that are not on a disk, or all with `prefetch_all_parquet_files`, never with
  `disable_parquet_prefetching`. Above 95 % of the bytes of a row group, and without filters, the group is read at once.
- `parquet_row_group_filter.loup` decides with statistics and bloom filters whether a row group is left out. That comes
  before anything of it is read. A thread takes one row group at a time.
- Footers stay in the object cache under `parquet_metadata-` and the path, if `parquet_metadata_cache` is on.
- `parquet_multi_file_info.loup` is the `MultiFileFormat` that plugs the reader into the scan of many files (see
  [csv-scanner.md](csv-scanner.md)); `parquet_metadata.loup` has `parquet_metadata`, `parquet_schema` and the others.

Quirks that are copied on purpose: the factors for TIMESTAMP_NS columns from milliseconds and microseconds are swapped,
statistics of TIME_NS are not used, and `parquet_metadata` shows `file_offset` by the flag of the row group.

## Writing

- `ParquetFileOutput` has what the writers of the columns need of the file: the bytes written so far, the metadata,
  pending bloom filters. `ParquetWriter` owns it and the column writers, which breaks upstream's cycle
  `ParquetWriter` ↔ `ColumnWriter`.
- A row group is written from a `ColumnDataCollection`, eight columns at a time, in passes over the rows: analyze (the
  dictionary), prepare (levels and sizes of pages), write. A page collects its bytes in a `TextBuffer`; the pages go
  to the file under the lock, once the row group is ready.
- `writer/parquet_write_operators.loup` replaces upstream's templates: an operator has the sizes of a value before and
  after, and says how to convert one, how to hash one for the dictionary, and what statistics to keep.
- The codecs have to write the same bytes as upstream's libraries: files are compared with those of the reference
  build. Snappy, LZ4 and gzip do. ZSTD and Brotli wait for the Loup runtime (asks A3 and A8).

## VARIANT columns

- A file has them as a group: `metadata` (the names of all members), `value` (the binary values) and, when shredded,
  `typed_value`. The names of a row stand together in the metadata, as they do in our own VARIANT.
- Reading (`reader/variant/`): the group is read as a STRUCT, turned into `VariantValue` trees, and written as VARIANT
  vectors. Values in the binary form are decoded by `variant_binary_decoder.loup`.
- Writing (`writer/variant/`): values are changed before the row group is analyzed, by the function
  `variant_to_parquet_variant` with the wanted type as its result (`ParquetWriter.transformedRows`). Only a VARIANT
  that is a column of its own can be written, as upstream.
- What to shred on: the SHREDDING option of COPY, or else what most values of the first row group are
  (`analyze_variant.loup`). That is not the choice that tables make in `storage/table/variant/`.
- The writer needs its children again after the analysis. `parquet_column_writers.loup` makes them, since the writer of
  VARIANT columns cannot import the module that makes writers.

## Not here yet

Encrypted files (E23.36, with E33), ZSTD and Brotli, writing batches in order with many
threads (E21.25), the log of row groups (E03), partition data for the optimizer.
