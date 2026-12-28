# What loup-duckdb asks of Helios (E34.5)

**Drafts.** Nothing here is filed. The project lead files each as a GitHub issue in `code-craft-ai-company/helios` with
the label `Loup Ask` and writes its number into the table; E34.5 is done when every ask has an answer or an item of
its own for the way around it. What Helios has today, service by service, is in docs/design/helios.md (its state of
2026-12-28, commit `6f90d286b`; read it again before filing). Where another project has asked for the same, the ask
joins that one.

| Ask | In a line | Needed for | Joins | Issue |
|---|---|---|---|---|
| H1 | files past 1 MiB, written at an offset | the first database | loup-sqlite's survey, Q4 | |
| H2 | paths below a granted folder | every file | SR-4 (`Cap[Dir]`), helios#293 | |
| H3 | the time of a file's last change | reading CSV and Parquet again | | |
| H4 | rename over an existing file, as one step | WAL and COPY | | |
| H5 | shared and exclusive locks on a file | two processes, one database | helios#678 | |
| H6 | a program of 40 MB, a heap of gigabytes, pages given back | starting at all | SR-1, helios#292 | |
| H7 | the AVX registers kept across a switch | speed | | |
| H8 | threads that run at the same time, and how they start | `threads` above 1 | SR-2, SR-3, SR-8, helios#291–#299 | |
| H9 | the date in microseconds; the memory of the machine as a number | `now()`, `memory_limit` | | |
| H10 | room for arguments and environment | the shell, the test runner | | |
| H11 | the size of the console, raw keys, Ctrl-C while a query runs | the shell | | |
| H12 | a sync that reports a refused flush, for file and folder | no lost commit | helios#677 | |

Order: H6, H1 and H2 decide whether anything runs; H12, H4 and H5 whether data is safe; then H8, H9, H10, H11, H7, H3.

## H1 · Files past 1 MiB, written at an offset

`#32` and the by-name write put the whole file through one staging buffer of 1 MiB (`hfsRmwMax`), and answer 0 past it.
A DuckDB database has three headers of 4 KiB and then blocks of 256 KiB, written at any offset in any order; TPC-H SF1
is 250 MB, and temporary files reach many GB. **Ask:** `pwrite` at any offset up to 2^40, whose cost is that of the
bytes written and not of the file, and one call for at least 256 KiB (64 KiB now). A write past the bound should be an
error, not 0. Files of 4 GiB and more are read and written with the same calls.

## H2 · Paths below a granted folder

The engine gets paths as text: `ATTACH 'sub/x.db'`, `read_csv('data/*.csv')`. **Ask:** a held folder, and open, stat,
create, rename, remove and list by a path relative to it, `..` refused; and the folders a program was given with the
name each was granted under, so that `/data/x.db` finds its grant. Listing gives names and whether each is a folder.

## H3 · The time of the last change

`stat` gives size, kind and inode. The cache of external files keeps what it read as long as size and time of change
are the same (upstream `external_file_cache.cpp`), and `read_blob` and `read_text` show the time as a column.
**Ask:** the time of the last change in `stat` and `fstat`, in microseconds, moved by every write and truncate.

## H4 · Rename over an existing file

`#30` answers EEXIST when the target exists. A checkpoint that runs beside commits ends with the rename of
`x.db.checkpoint.wal` over `x.db.wal`; with a remove before the rename, a crash between the two loses committed rows.
**Ask:** a rename that replaces the target: after a crash the name has the old file or the new one, never none.

## H5 · Locks on a file

DuckDB takes a write lock on a database it opens to write and a read lock on one it opens to read (`F_SETLK` on the
whole file), and reports who holds the other. `#85` has only exclusive ranges and is refused to programs with a table
of their own. **Ask:** shared and exclusive locks on an open file for such programs, refused at once when held by
another program, given up when the holder closes the file or ends in any way, and the id of the holder on a refusal.
The way around it is a lock file (E34.8), which cannot do shared readers.

## H6 · A large program and a large heap

`build/duckdb` has 38.7 MB; an image may have 160 KiB. The engine holds about 45 MB when it starts, and a query as much
as `memory_limit` allows; a heap may have 576 KiB, and nothing can be given back. **Ask:** SR-1 with room for an image
of 64 MB and an address range of at least 1 TiB for the heap, pages on first touch, and two calls: get a range of zeroed
pages, and give back any part of one. When there is no memory left the call has to say so: the engine makes an error of
it and goes on. Stacks of 8 MB for the main thread and for each other one, or a size chosen at the start (the parser and
the planner recurse).

## H7 · AVX registers

A switch keeps 512 bytes (FXSAVE64): the x87 and SSE registers, but not the upper halves of the AVX registers. Loops of
the engine use AVX2 and FMA where the processor and the system have them, which they find out as the manual of the
processor says (CPUID and XGETBV).
**Ask:** XSAVE with the AVX state for ring-3 programs, or the bits of XCR0 left clear, as long as it is not kept. The
second is all that correctness needs; the first keeps the speed
of scans and joins (to be measured with `useWideLoops(false)`).

## H8 · Threads

For the authors of the runtime's Helios seam, and the first question to settle: **does a second thread of a hosted
program start inside the runtime, without setting the module globals to zero again?** (docs/design/helios.md, "Module
globals and threads".) If it cannot, E34.3 moves ours.

**Ask of the kernel:** threads of one program that run at the same time on several processors (SR-8), are interrupted
when they do not yield, and are allowed to programs with a table of their own (SR-3); a pointer of their own (SR-2);
futex wait with a time limit; wake of one or of all; the number of processors a program may use.

## H9 · Clock and machine

`#47` gives the date in whole seconds: `now()` and `current_timestamp` have microseconds, and two rows inserted within
a second have to sort. **Ask:** the date in microseconds or finer. And the memory and the processors of the machine as
numbers: the default of `memory_limit` is 80 % of the memory, and today the number is only in the text of `system
hardware compute`.

## H10 · Arguments and environment

Both share 448 bytes. The test runner gets four paths, and `duckdb -c "…"` a whole statement. **Ask:** 128 KiB, or as
much as the parent wants to give.

## H11 · The console

The line editor of the shell needs every key as it is pressed, without echo; the renderers need the width; Ctrl-C has to
reach a program that is busy with a query and reads nothing. **Ask:** the size of the console and an event when it
changes; keys without echo (`#15` op 0 may do); and Ctrl-C as an event that a second thread can wait for, or a word
that the program can look at now and then.

## H12 · Sync

A commit is a write to the WAL and a sync; after it the client is told that the data is safe. helios#677 says that a
flush that the disk refused is not reported. **Ask:** `#34` answers only when data and size are on the disk, and
answers an error when they are not, also for an earlier write to that file; and a new, renamed or removed name is as
safe after a sync of its folder. E34.16 will test it by stopping QEMU at 100 moments.
