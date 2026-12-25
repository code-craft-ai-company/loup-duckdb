# The C API on the host (E27.15)

Programs in C want `libduckdb` with `duckdb.h`. D2 forbids calls from the engine into C libraries, not calls from C into
the engine. Helios does not get this part. Tried on 2026-12-25 with the build of Loup's main in
`tools/toolchain-main.txt`.

## What the language can do

| Need | Answer |
| --- | --- |
| A function that C calls | `@cexport(name="duckdb_open") pub func …`: a wrapper with the C calling convention. Narrow integers have their C types: `int32`, `uint8`, `bool` |
| Pointers | plain `int` addresses, read and written with `os.memory` |
| Structs passed by value (`duckdb_date`, `duckdb_hugeint`, `duckdb_string_t`) | not tried. Up to 8 bytes they are one word; `duckdb_hugeint` and `duckdb_decimal` arrive in two registers or in memory |
| Calls of C functions, for callbacks | an `asm` block that aligns the stack and calls the address; six words and more as needed. In `source/platform/host`, as all assembler |
| State between calls | module-level objects stay. An exception that is caught inside the call leaves nothing behind |

A prototype of five functions (open, run, a callback for each row, close) was linked into a C program. Objects lived from
call to call, an exception became an error code, and finalizers ran at close.

## What the toolchain cannot do yet

- `loup build --runtime libos --lib static` builds an archive, but it lacks the runtime (it is for other Loup programs)
  and an index for `ld`.
- `loup build --lib static` and `--lib shared` on the libc foundation are refused: only programs can be linked.
- The libOS keeps its thread state at fixed offsets from `fs`, where glibc keeps its own. A C program can therefore only
  use the libc foundation.
- On that foundation `os.memory` does not link: `__loup_make_slice` is a `static` function of its companion.

The prototype went around these by hand: the object of a *program* with `main` renamed, linked with the companion after
its `static` was removed. That needs C, so it is not a way for this repository. Ask A17 is about these points.

## How the API will be made

- **Handles.** An opaque pointer (`duckdb_connection`, …) is the address of a block of 16 bytes: a kind, to find
  mistakes, and a number. The number is the place of the Loup object in a table of the library, with a lock around it.
  `duckdb_destroy_…` takes the object out of the table and frees the block. No address of a Loup object goes to C.
- **Results** (`duckdb_result`) are structs of the caller. Their `internal_data` is a handle. Columns that the old API
  hands out as arrays are made on demand in blocks that the handle owns.
- **Text** for C is a block of the C heap of the library, ends in a zero, and `duckdb_free` frees it.
- **Vectors.** A `duckdb_vector` is the handle of a `Vector`; `duckdb_vector_get_data` is its data address, whose layout
  is upstream's already.
- **Errors.** Each function catches `DuckDBException` and everything else, keeps the message with the handle, and
  returns `DuckDBError`. Nothing may leave a `@cexport` function.
- **Threads.** The engine has one thread until ask A14, so callbacks come on the thread of the caller.
- **Where.** `source/main/capi/*.loup` has the API as Loup functions on addresses (`host.dual`), so that unit tests
  can call them without C. One entry module per library has the `@cexport` functions, which only pass on.

Upstream's `test/api/capi` can run against the library when A17 is answered. Until then the segment stays at p3, as the
roadmap says.
