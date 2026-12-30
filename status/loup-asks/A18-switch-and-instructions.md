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

Loup's main of 2026-12-30 (711dce5fd) assembles SSE4.2, AVX2, FMA and AES by name (loup#3963): 7,200 of our 7,600 lines of
bytes are instructions now, and give the same bytes. These forms, 364 lines, are still refused:

- general: `mul r64`, `div r32`, `idiv r64`, `bswap r32/r64`, `cmc`, `setCC r8/m8` (some), `cmp r8, imm`, `or r8, r8`,
  `mov al, m8`;
- scalar reals: `sqrtsd xmm, xmm`, `ucomisd xmm, xmm`, `cmppd xmm, xmm, imm`, `movsd`/`movss` to memory and from it, `movhpd m, xmm`, `cvtsi2sd xmm, r64`, `cvtsi2ss xmm, m`,
  `cvtsd2si`/`cvtss2si r, m`, `ucomisd xmm, m64`; the x87 `fild`, `fmul`, `fadd`, `faddp`, `fdivrp`, `fstp`;
- AVX: `vcmppd`/`vcmpps` with a number or by name (`vcmpunordpd`, `vcmpltpd`), `vblendvpd`, `vroundpd`/`vroundps`,
  `vmovmskpd`/`vmovmskps`, `vpgatherdd`/`vpgatherdq`, `vbroadcastsd ymm, m`, `vpinsrb` from memory, `vmovhps`,
  `vfnmadd231pd`;
- SHA: `sha1rnds4`, `sha1nexte`, `sha1msg1`, `sha1msg2`, `sha256rnds2`, `sha256msg1`, `sha256msg2`.
