# Helios (E34.1, E34.2)

How the platform layer (docs/design/platform.md) maps onto a user program of Helios, from the state of the helios
repository on 2026-12-28 (commit `6f90d286b`): `CLAUDE.md`, `specs/USERSPACE.md`, `docs/ABI-LAYERING.md`,
`docs/SERVER-READINESS-PARKED.md`, the ring-3 library `userspace/libraries/{rt,abi-posix}` and the kernel's
`kernel/src/syscall`. Helios changes daily: read a row again before building on it.

## What loup-duckdb is there

A hosted Loup program: `@mode(host.native)` over a Helios seam of the Loup runtime. That seam does not exist yet; who
writes it is an open question of the Helios owner (loup-sqlite asked for it, Link-AI `ak_X63220X6F19A`), and
loup-duckdb needs nothing else from it than loup-sqlite does. Two layers are ours to tell apart:

- **The runtime's seam** (`source/runtime/libos` in the loup repository) carries what every Loup program needs: the
  start of the program, the heap, `print`, clocks, environment, threads. Loup and Helios build it.
- **Our seam**, the modules `os.*`, carries what the engine asks for itself. The Helios lane is
  `source/platform/helios/os/*`, beside `host` and `scripted`; `tools/bin/loup` puts it on `LOUPPATH`. The roadmap's
  names (`source/platform/helios/file_system.loup` and so on) are this lane: `os/files`, `os/memory`, `os/threads`,
  `os/process`. Everything above it, `LocalFileSystem` and its messages included, stays shared.

The program file is a static position-independent ELF (Helios owner, 2026-12-20), which `loup-llbe` has to emit.
Statically linked extensions (D7) mean one file. Nothing else has to change for the format: the engine has no libc, no
C and no dynamic linking today.

## Authority

A Helios program reaches only what it was given at its start: there are no ambient paths. So the launch manifest names

| Grant | For |
|---|---|
| read and write on the folder of the database | the file, its `.wal`, `.checkpoint.wal`, `.recovery.wal` and `.tmp/` |
| read and write on `temp_directory`, when it is set elsewhere | spilled blocks |
| read on folders with data | `read_csv`, `read_parquet`, `ATTACH … (READ_ONLY)` |
| read and write on the home folder | `~/.duckdbrc`, `~/.duckdb_history`, `~/.duckdb/` |
| the console, with READ and WRITE | the shell |
| for tests: read on the test tree and `data/`, read and write on the folder for `__TEST_DIR__` | the runner |

A path outside of the grants fails the way a path without permission fails on Linux: the lane answers `-EACCES`, and
the shared code makes upstream's message of it ("Cannot open file …: Permission denied"). A path that no grant covers
and that does not exist answers the same, so that a program cannot find out what is there; that is the one case where
Helios's answer differs from Linux's `ENOENT`.

## Capabilities, service by service

*There* = in the kernel and usable from ring 3 today. The asks are those of docs/helios-asks.md.

| Service of `os.*` | Helios today | Missing | Until then |
|---|---|---|---|
| **files**: open, close | `#9`, `#11`: by the hash of one name in the current folder | resolving a path below a granted folder (H2) | walk the path with `#19`, one name at a time |
| read, write, at an offset | `pread` `#31`, `pwrite` `#32`, at most 65,536 bytes a call | writing past 1 MiB of a file (H1); larger calls | the lane splits a call; without H1 no database larger than 1 MiB |
| size, kind | `stat` `#26`, `fstat` `#27`: size, kind, inode | time of the last change (H3) | 0; the external file cache then has to check the size alone |
| truncate, punch a hole | `ftruncate` `#33` | a hole | `punchHole` answers `-EOPNOTSUPP`; upstream does nothing then either |
| sync | `fsync` `#34` | that a refused flush is reported (helios#677) | nothing: durability needs it |
| rename, unlink, mkdir, rmdir, list | `#30`, `#10`, `#12`, `#29`, `#16`; rename inside one folder, refused when the target exists | rename over an existing file, as one step (H4) | remove the target first: a crash between the two loses a WAL |
| locks | `#85` RangeLock, 64 entries, exclusive only, refused to own-table programs | shared and exclusive, given up when the holder ends, and who holds it (H5) | lock files (E34.8) |
| links, modes | none | nothing we need | `readLink` gives "", `changeFileMode` answers 0 |
| **memory**: get and give back pages | `#17 sys_vm_map` gives zeroed pages, up to 576 KiB in all; nothing is given back; `mmap` `#63` is refused to every program | a heap of gigabytes, pages given back one range at a time (H6) | none: the engine starts with about 40 MB |
| loads, stores, atomics, copies | instructions; the program's own | the upper halves of the AVX registers kept across a switch: it saves 512 bytes (FXSAVE64), so x87 and SSE only (H7) | `isWide()` answers false: the loops without AVX2 give the same results |
| keep from swap, drop pages | Helios does not swap | | `keepFromSwap` does nothing |
| **threads**: start, wait for the end | `#59`–`#61`: cooperative, in the program's own turn; refused to own-table programs | threads that run at the same time (H8) | `threads=1`, which is our default as well |
| wait and wake on a word | futex `#57`, `#58` | a time limit | `sleep` and look again |
| run on a processor | ring 3 runs on one processor | the number of processors (H8) | `processorCount` answers 1 |
| **clocks** | `#47`: nanoseconds since the start, monotonic nanoseconds; the date in whole seconds | the date in microseconds (H9) | the date read once, plus the monotonic clock since then |
| time zone | none, as intended | nothing | UTC, or `TZ` |
| **process**: arguments, environment | 448 bytes together, copied into the child | room for them (H10) | the shell reads options from `~/.duckdbrc` |
| random bytes | `#105`, 256 bytes a call; refuses until the pool is ready | | the lane asks in pieces and waits |
| memory of the machine, free disk space | text of `system hardware compute`; `statfs` `#35` | a number for memory (H9) | `memory_limit` has to be set |
| process id | `#1` | | |
| working folder | `chdir`: an inode in the program's window | its path as text (H2) | the path the program was started with |
| terminal: is it one, its size, raw mode | the console with typed input (`#15` ops 0–4) | size, raw keys, Ctrl-C as an event (H11) | the shell without line editor, `-csv` style output at 80 columns |
| start a command (`.shell`, `.output \|…`, the pager) | programs are started by capability | nothing: `.shell` stays unavailable | an error |
| pseudo terminal, `processorMicros` | only the tests and `.timer` use them | | user and system time 0 |

What stops a first program is therefore size and memory: an image may have 160 KiB and a heap 576 KiB, while
`build/duckdb` has 38.7 MB. Helios has both on its list (SR-1, after HWP-1b). Then files larger than 1 MiB. The rest has
a way around it that gives a correct engine with one thread, but for the rename: that one costs safety in a crash.

## Module globals and threads (E34.2)

In a program built from `@entry`, the first instructions set every module global to zero, and a thread of a Helios
process starts at the entry of the program. So a thread start resets the module globals of the whole process
(USERSPACE.md, the globals rule for thread hosts).

A hosted program is not built that way today: on Linux the runtime's `_start` runs once, and `clone` starts a thread
inside the runtime, so its globals stay. The Helios seam can keep that if its `_start` looks at the role of the thread
before anything is initialised. That is an inference from the Linux seam, not something tried: it is the first question
to the authors of the seam (H8), and with a yes E34.3 has nothing left to do.

Should it be a no, `tools/lint/thread_globals.loup` has the list of what E34.3 has to move. It knows every module `var`
and every module `let` that holds an object, with what a zero in it would mean, and `tools/ci.loup` fails for one that
it does not know:

- **5 caches** whose zero means "find it out again": what the processor can do, tables made by their first use;
- **11 pieces of state**: the lists of free blocks, the default allocator, the mask for vectors without NULLs, the lock
  of the cached hashes, a counter of debug names, and six objects of the C API, which Helios does not need;
- the interpreter's lane has 6 more, and starts no threads;
- 20 lists and dicts of constants are made at the start of their module: safe only if that start does not run again.

Function registries, settings, catalogs, the scheduler and the logs hang on the `DatabaseInstance`, as upstream's do.
E34.3 would so be small: five objects behind one word.
