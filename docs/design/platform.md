# The platform layer (E01.1)

Everything upstream takes from the operating system comes through one small set of modules, the `os` seam (decision
D2: no libc, no FFI). Above the seam all code is shared; below it there is one implementation for each place the code
runs.

| Lane | Directory | Used by |
|---|---|---|
| host | `source/platform/host/os/*.lphc` | native builds on Linux x86-64: system calls and raw memory in Loup's inline assembly |
| scripted | `source/platform/scripted/os/*.loup` | `loup run`, `loup test`: the interpreter has neither, so memory is emulated and files go through `io.fs` |
| Helios | `source/platform/helios/os/` (E34) | builds for Helios |

`from os.memory import (...)` finds the implementation through `LOUPPATH`: `tools/env.sh` puts the scripted lane in
front of `source`, and `tools/bin/loup` puts the host lane there for `loup build`. The choice is made when the program
is compiled, so an access to memory stays one instruction. Nothing but the modules of `source/platform` and
`source/common` imports from `os`, except `os.memory`, which any code that works on raw buffers uses
(docs/design/memory.md).

## The contract

The functions of `os.files` and `os.process` have the shape of the system calls they stand for: they take and give
integers and strings, and answer a negative errno on failure. Errno numbers are Linux's on every lane. They never throw
and never make a message; `platform/errno.loup` has glibc's texts (`strerror`), which are part of upstream's IO
errors, so a backend without Linux's error numbers maps its own to these. Whoever ports a lane has to supply:

- `os.memory`: loads and stores of 8, 16, 32 and 64 bits and of floats at any address, or by number from the start of
  an array (`load64At(a, i)`, which costs less than computing the address in Loup), copy, fill and compare, get
  and give back memory, compare-and-swap;
- `os.files`: open, close, read, write, positional read and write, seek, truncate, sync, punch a hole, stat (of a
  path and of an open file), lock and ask who holds a lock, make and remove directories, unlink, rename, list a
  directory, read a link;
- `os.numbers`: the square root of a DOUBLE, the upper half of a product of 64 bits, the highest and lowest set bit and
  swapped bytes, one instruction each;
- `os.loops`: + - * over whole vectors of INTEGER, BIGINT and DOUBLE (E04.15);
- `os.vector_loops`: the loops that queries spend most of their time in (unpacking bits, comparing, picking the rows
  of a selection, hashing, adding to the states of aggregates, finding places in a table, searching text), with AVX2
  where the processor has it. A lane may do all of it with plain loops; the results are the same;
- `os.table_loops`: loops over the rows and entries of hash tables (writing columns into rows and back, finding and
  adding groups and keys, following chains, partitions), as moving addresses without checks of overflow;
- `os.string_loops`: lengths, copies into rows, hashes and equality of strings of 16 bytes, a whole column at a time.
- `os.row_loops` (native only): the innermost loops of `os.table_loops` in instructions.

  Loops in instructions are written as Intel syntax in `asm { … }`, with labels (`"next:"`, `"jnz next"`). An
  instruction that Loup's assembler does not know stands as `.byte …` with what it is behind it (ask A18).
- `os.wide_loops`: + - * of numbers of 128 bits, and DECIMALs scaled up to 128 bits. Each gives how many rows it has
  done, so that the caller finds the one that overflows and raises its error;
- `os.moment_loops`: means, variances, covariances, products and sums of DOUBLE values, rounded in upstream's order;
- `os.key_loops`, `os.digest_loops`: comparing and moving sort keys, and the blocks of MD5 and SHA;
- `os.process`: process id, working directory, free disk space, physical memory, usable processors, random bytes,
  terminals and the standard streams;
- `os.pseudo_terminal` (host only): a program on a terminal of its own, for the tests of the shell (E25.18);
- `os.callbacks` (host only): calls a function by its address, for the C API;
- `os.threads`: wait on a word of memory, with a time limit, and wake the waiters; the number of the running thread
  (docs/design/threads.md).

Which of these Helios has today, and what stands in for the rest, is the table of docs/design/helios.md.

Clocks come from the runtime's `system.time`, the environment from the prelude's `env`: both work on every lane.

`tests/unit/platform/` runs on the scripted lane under `tools/test.sh` and natively under `loup run tools/ci.loup --
native`, the same files, so that both lanes give the same answers.

## Differences from upstream

- `source/common/local_file_system.loup` is the port of `local_file_system.cpp`: it holds upstream's logic (open flags,
  messages, glob, short reads) and is shared by the lanes. The Windows and macOS branches are not ported.
- `EINTR` is retried below the seam. Upstream fails on it, which nobody can see in a test.
- The scripted lane has no locks between processes: a lock is refused only when this process holds it.
