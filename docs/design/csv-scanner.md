# CSV files, and functions that read files

How CSV files are read, and where the Loup modules differ from upstream (E21.1). Upstream:
`src/execution/operator/csv_scanner/`, `src/common/multi_file/`, `src/function/table/read_csv.cpp`.

## Reading several files

| Upstream | Here |
|---|---|
| `MultiFileFunction<OP>` | `source/common/multi_file/multi_file_function.loup` |
| `MultiFileReaderInterface` | the abstract class `MultiFileFormat` in `multi_file_states.loup` |
| `BaseFileReader`, `BaseUnionData` | the same names in `base_file_reader.loup` |
| `MultiFileReader` | functions in `multi_file_reader.loup` |
| `MultiFileColumnMapper` | `mapColumns` in `multi_file_column_mapper.loup` |
| `HivePartitioning::ApplyFiltersToFileList` | `multi_file_pushdown.loup` |

- **A format is an object,** `CsvFormat` for CSV, where upstream has a template. It makes the readers, and one object
  serves all scans of the function. The formats of E22 and E23 are further subclasses.
- **There is no `MultiFileReader` class.** Only the lakehouse extensions have readers of their own, so what it does
  are functions that get the name of the function for their messages.
- **A column is a number,** without upstream's types for global and local ones; the comments say which it is.
- **Constants stay out of the readers.** The name of the file, its number, the partitions and columns that only other
  files have become constant expressions, which `finishChunk` runs over the chunk that the reader has filled.
- **Filters** on names of files and partitions go to the function through `ComplexFilterInput`, with what is needed of
  the `LogicalGet`; the function does not know the plan.
- **The locks are upstream's.** One lock of the scan covers the list of files and the parts that are given away; a
  file is opened with only its own lock held. No thread waits for a file while it holds the lock of the scan.

## The scanners

The inner loop is upstream's `BaseScanner::Process<T>`. `BaseScanner` has it once and calls the result object, one
subclass each for counting columns, for skipping rows and for the values; the states, the iterator and the number of
lines are small objects that the scanner and its result share, so that neither refers back to the other.

- **The tables of the state machine** are made for the options when they are first asked for. The cache belongs to the
  buffer manager of a file, not to the database: a table is small and only made for options that are used.
- **Buffers** are blocks of the buffer manager. A scanner holds its buffer pinned. `BufferUse` is shared by the
  scanners of one buffer, and its finalizer tells the buffer manager of the file that nobody needs the buffer any
  more.
- **Values that cross two buffers** are put together in memory of the result; all others refer to the buffer, which
  the vectors keep alive.
- **`max_line_size` and `buffer_size`** go together as upstream: a value can be in two buffers but not in three.

## Scanning with several threads

`CsvGlobalState` (`table_function/global_csv_state.loup`) gives away a file in parts of `bytesPerThread`. A scanner
looks for the first line that begins in its part and reads on to the end of the last one. What a file and its scanners
share is in `CsvTasks`: the buffers, the errors, the state machine, where the first row begins, and the counts of
begun and finished parts. The last part that is finished checks with `CsvValidator` that the parts fit together,
throws what errors have waited for the numbers of their lines, and fills the tables of rejects.

- The number of a line is known once all parts before it are read. Until then `CsvErrorHandler` keeps the error.
- When a query ends early, as with LIMIT, the scanner says so when it is closed, and errors have no line numbers.

## The sniffer

`CsvSniffer` writes what it finds into the options, but never over what the user has set. The steps are upstream's:
the dialect, the types, the header. These of upstream's habits can be seen in results and are kept:

- the largest number of columns begins at 0, not at the number of the first candidate;
- the thousands separator is not removed when the types are refined;
- with `strict_mode = true` and `new_line = '\r\n'`, both set by the user, no row is read.

## Rejects

The tables of `store_rejects` are ordinary temporary tables. `ObjectCache` of the database remembers which names are
such tables. The rows are appended to the local storage of the transaction, as those of an INSERT.
