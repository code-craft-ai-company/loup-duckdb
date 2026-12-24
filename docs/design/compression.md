# Compression of column segments (E14)

A segment is the values of one column of up to one block. `source/storage/table/column_segment.loup` has the base class
`CompressionFunction`: one object for a way to compress and a physical type, where upstream has a record of function
pointers for each type. What differs by type is chosen by the size of a value and its physical type; there is no code
for each type, and numbers of up to 8 bytes go through one `int`. HUGEINT has files of its own.

## Writing

A checkpoint (`column_data_checkpointer.loup`) reads a column once for `AnalyzeState`s of all ways that
`compression_config.loup` lists, in upstream's order; the smallest `finalAnalyze()` wins, the first one of equals. It
then reads the column again for the `SegmentCompressor` of that way. `segment_writer.loup` holds the block being filled.
The estimates have to be upstream's to the last bit, or another way is chosen: so samples are taken at the same rows,
and floats are rounded where C++ rounds them.

The checkpoint reads the old segments one after the other. So the analyzers of a DOUBLE column see 15 vectors of 2048
rows and one of 2047, then the rows of the next segment, and take samples accordingly.

## Which ways there are

| Way | File | Written |
| --- | --- | --- |
| uncompressed, constant, empty validity | `*_uncompressed`, `numeric_constant`, `empty_validity` | always |
| RLE | `rle` | always |
| bitpacking | `bitpacking`, `bitpacking_hugeint`; kernels in `source/lib/bitpacking` | always |
| dictionary | `dictionary` | storage version below 5 |
| FSST | `fsst`; library in `source/lib/fsst` | storage version below 5 |
| DICT_FSST | `dict_fsst` | storage version 5 and up |
| ALP, ALPRD | `alp`, `alprd`, `real_vectors` | always |
| Chimp, Patas | `chimp`, `patas` | never: v1.5.6 only reads them |
| roaring | `roaring` | version 4 and up, for BOOLEAN 7 and up |
| ZSTD | open: waits for the runtime (ask A8) | version 4 and up |

Each header says how a segment of its way is laid out, and which slips of upstream it repeats.

## Checking

The unit tests in `tests/unit/storage/compression/` store columns and read them in several steps. All ways but FSST
(whose samples are random) were also compared byte by byte with segments in files of the reference build: 24 columns
of 61440 rows, storage versions 1 and 7. What differs is only memory that upstream does not set: gaps before a list on a
multiple of 8 bytes, the unused end of a block, rows of a group of 32 behind the last one, and NULLs of the first
bitpacking group.
