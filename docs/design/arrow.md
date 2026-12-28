# Arrow (E27.7–.14)

Results can leave the engine as Arrow arrays, and Arrow arrays can be read as a table. Both follow upstream v1.5.6 in
what the schemas and buffers contain, byte for byte. How they are held is our own.

## Objects instead of C structs

The C data interface passes structs of pointers with a `release` callback in them. The engine has no use for these, so
`source/common/arrow/arrow.loup` has classes:

- `ArrowSchema`: format, name, flags, metadata, children, dictionary.
- `ArrowArray`: length, null count, offset, `buffers` (addresses), children, dictionary.
- `ArrowArrayStream`: `getSchema()` and `getNext()`, None at the end. `checkedSchema()` and `checkedNext()` add the
  words that arrow_scan's errors have upstream.

The structs themselves are only at the border: `source/main/capi/arrow_structs.loup` writes them from these objects for
the C API and ADBC, and makes objects of those that come in.

## Who frees what

- A buffer belongs to the `ArrowBuffer` it was made with, and `ArrowArray.addBuffer` keeps that object alive.
- `release()` lets go of the buffers and children at once. Without it that happens when the last reference is gone.
- `takeChild(i)` moves a child out of its parent, as the C interface allows; the parent may be released then.
- A vector made from an array points into its buffers where the layouts agree. It gets an `ArrowAuxiliaryBuffer`, which
  keeps the array alive as long as the vector or anything made from it.

## Handles instead of pointers

Upstream's `arrow_scan(pointer, pointer, pointer)` takes the address of a factory and of two functions. Here the first
is the number of an `ArrowStreamFactory` in the registry of the database (`callbacks.arrowStreams`), and the other two
are ignored. `arrowScanArguments(handle)` makes the three values. Whoever adds a factory removes it again.

A factory's `produce(parameters)` gets the wanted columns and the filters, which it may apply. A filter that the scan
accepted is not checked again, as upstream. Types whose Arrow form a producer may not filter (string views, and nested
types with them) keep their filter above the scan (`supportsPushdownType`).

## Collecting results as Arrow

`connection.context.setResultCollector(Some(ArrowCollectors(batchSize)))` makes the queries that follow give an
`ArrowQueryResult`, whose arrays have about `batchSize` rows. With more than one thread and an order to keep, batches
are first gathered and then converted by tasks of their own.

## Quirks of upstream that are kept

- A NULL as the key of a MAP is a plain error, "Arrow doesn't accept NULL keys on Maps".
- The dictionary of an ENUM is always of the format `u`, whatever the size of the offsets.
- BLOB, BIT, BIGNUM and GEOMETRY become views from output version 1.4 on, also without `produce_arrow_string_view`.
- A UNION has one buffer; an array of NULLs has none.
- The positions of a dictionary inside a list look up their validity as if they were not nested.

One is not kept: extension values inside of an ARRAY are all converted, where upstream forgets some of an appended
part that does not begin at the first row.

## Tests

`tests/unit/arrow/exports.tsv` has schemas, buffers and column types from the reference build for 197 results.
`tests/unit/arrow/roundtrips.tsv` has the queries of upstream's own round trips.
