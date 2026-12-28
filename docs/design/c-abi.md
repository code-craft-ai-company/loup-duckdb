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

## How the API is made

`source/main/capi/*_c.loup` has every function of `duckdb.h` under its C name, as a Loup function on addresses
(`host.dual`), so that tests can call them without C. One entry module per library will have the `@cexport` functions,
which only pass on; it waits for ask A17.

- **Parameters and results.** Pointers, and structs of up to 8 bytes (`duckdb_date`, `duckdb_time_tz`), are ints. A
  larger struct (`duckdb_hugeint`, `duckdb_result`, `duckdb_string_t`) is the address of one. A function whose result is
  a larger struct has a first parameter `out` for it. `duckdb_date` has 4 bytes with a sign: an entry function has to
  extend the sign.
- **Handles** (`handles.loup`). An opaque pointer (`duckdb_connection`, …) stands for a `CapiObject` in a table of the
  library, with a lock around it. `duckdb_destroy_…` takes the object out of the table. No address of a Loup object
  goes to C.
- **Results** (`duckdb_result`) are structs of the caller. Their `internal_data` is a handle. Columns that the old API
  hands out as arrays are made on demand in blocks that the handle owns.
- **Text** for C is a block that ends in a zero. It belongs to its handle, or to the caller, who frees it with
  `duckdb_free`, as upstream. Upstream takes that memory from `malloc`, and programs (its own tests too) free it with
  `free`. A library therefore says with `setForeignHeap` which `malloc` and `free` the program has, before anything
  else; without it blocks come from the runtime's heap.
- **Vectors.** A `duckdb_vector` is the handle of a `Vector`; `duckdb_vector_get_data` is its data address, whose layout
  is upstream's already.
- **Errors.** Each function catches every exception, and gives what upstream gives for it. Nothing may leave a function.
- **Callbacks** (`callbacks.loup`). `callBack(address, …)` calls a function of the program through
  `source/platform/host/os/callbacks.lphc`. A program in Loup gets a number for a function of its own from
  `callbackOf`; numbers below 65536 are not addresses. `ForeignData` is a pointer of the program with its destructor.
- **Functions that C gets from us** are the ones in the structs of Arrow (`release`, `get_next`, …). `exportedAddress`
  gives their addresses, which a library has to say with `setExport` first.
- **Arrow** (`arrow_structs.loup`). Our objects are written into structs of the C data interface, which own them until
  their `release` is called. Structs of the program are read into objects, whose end releases them.
- **Extensions in C** get a struct with all these functions (`duckdb_ext_api_v1`). `extension_api.loup` has the names of
  its members in their order, generated from upstream's header; nothing uses it before extensions can be loaded (D7).
- **Threads.** The engine has one thread until ask A14, so callbacks come on the thread of the caller.

## ADBC

`source/common/adbc/` is the driver behind `duckdb_adbc_init`, on top of the C API and made like it: functions on
addresses, with `AdbcStatusCode` as their results.

- `duckdb_adbc_init` writes the addresses of the functions into the program's `AdbcDriver`, as `exportedAddress` gives
  them. A library has to say them with `setExport` first; a function without an address answers "not implemented".
- `private_data` of a database, a connection and a statement is a handle. A result stream has one too.
- An `AdbcError` owns its message. Its `release` says which of our three ways to give it back applies: message, message
  with details, or details alone (the message of a stream stays with the stream).
- A connection has at most one result that is still running. Before another statement runs, the open streams of the
  connection are read to their ends and kept in memory (`materializeStreams`).
- The queries of GetObjects are upstream's texts (`object_queries.loup`). GetInfo and the statistics are Arrow arrays
  that the driver fills itself (`manual_array.loup`).

## Tests

`tests/unit/main/capi` calls the functions from Loup; `tests/harness/c_memory.loup` makes the arrays and texts that a C
program would have.

Upstream's `test/api/capi` (155 test cases) ran against these functions on 2026-12-28, without A17. A bridge outside
this repository maps a finished libOS program, with all functions of the C API in it, at its fixed addresses into
upstream's `unittest`, and calls them by the addresses in its map. That works when three things hold: `fs` is swapped at
each crossing (the runtime keeps its thread state there), the C side does not use `brk` (the runtime's heap does), and
the parameters are put into 64-bit words. It is a way to test, not to ship: a library waits for A17.
