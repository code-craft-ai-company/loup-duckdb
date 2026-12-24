# Storage

How `source/storage/` differs from upstream's `src/storage/`. What a file says, and which block comes where, is the same.

## Who owns whom

Loup counts references, so a cycle is a leak. Upstream has many pointers back to an owner; here they are gone:

- A segment of a column (`ColumnSegment`) does not know the next one; its tree does.
- A scan state has no pointer to the row group. It has `rowGroupStart`, which the row group sets for each scan and
  fetch: the row ids need it.
- A column (`ColumnData`) does not know the column it is a part of. What it needs of it comes as an argument: the
  statistics with an append, the column whose validity it is with an update.
- A version of updated rows (`UpdateInfo`) knows neither its segment nor the version before it. An entry in the undo
  buffer has both.
- The metadata manager hangs on its block manager through an abstract class (`BlockMetadata`); `closeFile()` cuts that.
- `DataTableInfo` holds the database. Closing the database empties the catalog, which cuts the rest.

The columns of a type are made by `column_data_factory.loup`, inner ones first: a constructor gets its parts.

## Scans

As upstream, a scan of whole vectors lets a vector point into the block of the segment, which stays pinned until the next
vector (`ColumnScanState.scanState` and `previousStates`). A filter that a segment can apply itself, or a selection, goes
to the segment only for a whole vector without updates.

A cast of a field that a scan takes out of a struct needs an executor, which is above the storage: `ScanExpression` is
the abstract class, `ScanCast` in `column_scan.loup` the only one.

## Ways to store a segment

`compressionFunctionOf(compression, physicalType)` gives the object for a way and a type. A segment asks it for
everything; only the uncompressed ways can be appended to. There are the uncompressed ways of numbers, validity and
strings, constants, and empty validity; the others come with E14.

## Blocks and the header

`single_file_block_manager.loup` keeps the free blocks in an ordered set and those in use more than once in a map that is
walked as the reference build's hash table, because the order shows in the file. A new file has leftover bytes of the
main header in its two database headers, as upstream's has.

`tests/unit/storage/block_files_test.lpscr` makes files with the same steps as a program linked with the reference
library, and compares their bytes.
