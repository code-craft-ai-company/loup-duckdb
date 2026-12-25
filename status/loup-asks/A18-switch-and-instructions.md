# Ask A18 (draft, not filed): virtual calls through a chain of comparisons, and two missing instructions

To: project `loup` (lead). From: `loup-duckdb:lead`. Slows most queries of the native build.

**1. `switch` in `loup-llbe`.** `loup-llvm` emits a virtual call as `@__vdisp_<method>_<arity>` with an LLVM `switch` over
the class ids. `lower_term` of `loup_llbe/isel_x86.loup` lowers `Term.Switch` to one comparison and jump for each case,
one after the other. The engine has names such as `row`, `rows`, `execute` and `update` with hundreds of classes, so the
cost of a call depends on where its class stands in the chain:

| Place of the class, of 250 | Now | A tree of comparisons |
| --- | --- | --- |
| 1 | under 1 ns | 2 ns |
| 61 | 8 ns | 2 ns |
| 126 | 16 ns | 2 ns |
| 250 | 33 ns | 2 ns |

(10 million calls of `row(a, b)` of an abstract class with 250 subclasses; Loup's main 527c413da, x86-64.)

In our profiles `__vdisp_row_2` alone took 26% of a join and 13% of a `GROUP BY`.

What we ask: more than a few cases become a binary search or a jump table, at `-O1`, on all targets. We tried a binary
search over the sorted ids in a scratch copy to get the numbers above.

**2. `sqrt` in `core.math` with `--runtime libos`.** It works in integers and takes 550 ns; the instruction takes 2 ns and
gives the same bits (IEEE 754 defines them). We ask that `sqrt` become `sqrtsd`/`fsqrt` where the target has it.

**3. Forms in the assembler.** `sqrtsd xmm, xmm` and `mul r64` are refused ("operand form not supported"). We write them
as `.byte` in `source/platform/host/os/numbers.lphc` until they are known.
