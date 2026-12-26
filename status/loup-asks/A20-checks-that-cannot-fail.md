# Ask A20 (draft, not filed): checks after calls that cannot raise, and sums computed twice

To: project `loup` (lead). From: `loup-duckdb:lead`. Costs a third of our loops over columns.

Measured with Loup's main (be28d835a), `--runtime libos`, x86-64: 2,048 numbers copied with `^ 5`, the least of 300
runs, in a program with one `throw`.

| The loop | ns per row |
| --- | --- |
| `store64(r + i * 8, load64(a + i * 8) ^ 5)`, where `load64` is `return Volatile[int].at(a).read();` | 1.66 |
| the same with the address computed in `wrapping int` inside the called functions | 1.26 |
| `Volatile` in the loop, no calls | 1.01 |

**1. The check for an exception after a call.** `loup-llvm` puts one after every call of a function of the program
(`fn_defined_set_g`, "may_throw"): the thread's block, a load, a comparison and a jump. It stays when `loup-llbe` puts
the called function in place. A function that raises nothing and calls only such functions needs no check. In our shell
that is 5,370 of 30,627 functions, among them every load and store of memory, and 24,520 of 164,001 checks; most checks
of the hot loops are among them. The `.ll` file (340 MB for us, ask A13) gets smaller too.

**2. The overflow test computes a sum twice.** `a + b` of `int` becomes `add; jno` on a copy of `a`, and then the same
`add` once more for the value; `a * 8` becomes two `imul`; `v / 100` with `v % 100` becomes up to four `idiv` in the
object route (the `exe:` route turns them into multiplications). The result of the first is the value.

**3. A shift by a constant** below 64 (`row >> 6`) is tested against 64 when the program runs, and because the test can
raise, the function around it counts as one that can (see 1).

**4. For those who measure:** `LOUP_LLBE_EXE_MAP` puts its text together with `emt = emt + eml + "\n"` for each
function; for 30,000 functions it takes 14 GB. `exe_map_lines().join("\n")` takes nothing.
