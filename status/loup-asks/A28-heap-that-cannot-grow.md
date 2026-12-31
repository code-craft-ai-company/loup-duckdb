# Ask A28 (draft, not filed): a heap that cannot grow ends the process, also that of a program that loaded our library

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main 329815496, native, `--runtime libos`.

**What happens.** When the libOS heap gets no more memory, `__loup_runtime_heap_fatal` (`libos_core.loup`, loup#1290)
writes `MemoryError: the libOS heap cannot grow by … bytes` and exits with 1. No `catch` sees it:

```
func fill(n: int): int {
    var kept: list[int] = [];
    for (i in 0..n) { kept.push(i); }
    return kept.length();
}
func main() {
    try { println(fill(args()[0].to_int()).to_string()); } catch (Exception as e) { println("caught"); }
    println("still here");
}
```

With `ulimit -v 500000` and the argument 100000000 it prints the message and ends with 1; `still here` never comes.

**Why it matters to us.** `libduckdb.so` runs inside other programs. DuckDB's own answer to a query that needs too much is
an `Out of Memory Error` for that query; the connection and the program go on. The blocks that we allocate ourselves
(vectors, tables, buffers) do that, as our allocator throws when `mmap` refuses. Loup's lists, strings and objects cannot:
seen with `create table t as select repeat('a', 30_000_000).split('')` in 5 GB of address space, where a list wanted
134,217,728 bytes more and the program that had loaded the library was gone.

**What we ask.** Either of these would do:

1. A function of the program that the heap calls before it gives up, with the number of bytes that it wants, and that
   says whether to try again. We keep freed blocks for later and could give them back to the system
   (`giveBackFreeBlocks` of `source/platform/allocator.loup`).
2. For large requests (say 1 MiB or more, so that there is still room for the exception itself) a `MemoryError` that can
   be caught, thrown where the list or string grows. Small requests may stay fatal: they are not what fails first.

The second is the one that lets a query fail alone.
