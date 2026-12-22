# Memory (E01.8)

DuckDB works on raw, aligned byte buffers: vectors, blocks, rows, hash tables. Loup's own values (lists, strings,
objects) are counted references. Measured natively on 2026-12-22 (20 million accesses): a 64-bit load from raw memory
takes 0.5 ns, an element of a `list[int]` 2.3 ns. So:

- **Buffers are raw memory**, named by their address, an `int`. `os.memory` reads and writes them (`load64(a)`,
  `store32(a, v)`, `copyMemory(to, from, n)`). An address is only valid while its owner lives, exactly as in upstream.
- **Owners are objects.** `AllocatedData` (`source/common/allocator.loup`) holds an address and a size and gives the
  memory back in `finalize()`, when its last reference goes. Code that works on a buffer keeps the owner in a field or
  a local for as long; vectors and blocks do this through the object they hold (`VectorBuffer`, `BufferHandle`).
- **Per-row code makes no objects.** It takes addresses and counts. What it has to return goes into a buffer.
- **The allocator** gives sizes up to 512 KiB from classes (four for each doubling, at most a fifth wasted), cut from
  chunks of 4 MiB that stay with the process, and larger ones from the system directly. Blocks up to 2 KiB may come
  from the runtime's own heap (`getSmall`, `freeSmall`: zeroed, aligned to 8 bytes), which keeps a cache per thread.
  Upstream's callers know the size of what they free, so blocks have no header. Addresses are aligned to 16 bytes,
  blocks of 4 KiB and more to 4 KiB (direct I/O).
- **Limits.** The buffer manager enforces `memory_limit` with a count for each `MemoryTag` (E13), before it allocates.
  When the system has no memory left the allocator throws upstream's `Out of Memory Error`. Loup objects outside the
  buffer pool (plans, expressions, catalog entries) are not counted, like upstream's `new`.
- **Zeroes.** New memory is not cleared, except where upstream clears it. Bytes that upstream writes to a file
  without having set them are written as zeroes (D4).
- **The interpreter** has no raw memory. The scripted lane emulates it: a block is a list of 64-bit words, an address
  its number and an offset. An access outside a block or to a freed one fails there, which makes the unit tests a
  check of what the native code cannot check.

The vector design (E03.1) builds on this; the tables asked of the runtime (A6) can lend their column buffers by address.
