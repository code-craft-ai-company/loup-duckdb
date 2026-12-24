# JSON

Upstream has JSON as an extension (`extension/json`) on top of the C library yyjson. Here it is always built in:
`source/lib/yyjson` is the library, `source/extension/json` the extension (E22).

## Values

A document can have millions of values, so none of them is a Loup object. `source/lib/yyjson` keeps yyjson's memory
layout: a value is 16 bytes, a tag with the length and then the number or the address of the text, and the values of
a document follow each other. A value is passed around as its address, 0 for "none". `JsonMemory` owns an arena with
everything that was read or built since the last `reset()`.

- `json_reader.loup` reads, `json_writer.loup` writes, `json_builder.loup` builds new documents (whose values are
  linked, as in yyjson's mutable documents) and `json_value.loup` looks into those that were read.
- Texts that are read "in place" are changed: escapes are resolved in the text itself. `read_json` does so with its
  buffers; what returns the text of a document must not.
- `source/lib/json/json_document.loup` is another, older tree of Loup objects, for the output of the profiler and for
  syntax trees and plans as JSON (`json_serialize_sql`), where a tree is small.

## Functions and casts

- `json_common.loup` has paths, which are parsed once into steps, and `json_executors.loup` the ways to run a function
  over a vector: with one path, with a list of paths, or without.
- `json_transform.loup` makes vectors out of values, `json_create.loup` values out of vectors. Both need the other
  casts, and the casts need them; they get those as a `ChildCaster`, so there is no import cycle.
- `castJson` (`json_casts.loup`) is asked before all other casts, by `value_cast.loup`. Upstream registers casts of the
  extension instead.
- `json_execute_serialized_sql` is replaced by the query when it is bound; upstream runs it on a connection of its own.

## Reading files

`json_multi_file_info.loup` makes JSON a `MultiFileFormat`, as CSV and Parquet are.

- `json_reader.loup` reads one file. A buffer has twice `maximum_object_size` bytes. What is no whole document at the
  end of a buffer goes to the front of the next one.
- Only files whose documents are lines are read by several threads, and only when there are fewer files than threads.
  Then each buffer leaves `maximum_object_size` bytes free in front, where the thread puts the beginning of its first
  document, from the buffer before. A buffer is let go when both are done with it.
- An error in a line can only be thrown when all buffers before it are read: until then its line number is not known.
- `json_schema_detection.loup` finds the columns. It gathers what is in the documents (`json_structure.loup`), and
  then takes types off the list for each text that is no such value. The readers that did so also read the files
  later when they are still open, which is the only way with a pipe.
- `COPY … TO (FORMAT JSON)` becomes a `COPY` with the format CSV of one column, `to_json(struct_pack(…))`, without
  quotes. The other formats plan nothing themselves, so `CopyBody` only has hooks for the options and that column.
