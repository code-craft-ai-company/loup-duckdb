# Templates and dispatch (E02.2)

Upstream makes a loop for each type and operator from templates. Measured natively on 2026-12-22, adding two arrays of
2,048 numbers (the least of 15 runs; the same loop from g++ -O2 takes 0.35 ns per row, 0.68 for the checked INT32):

| Way | ns per row |
| --- | --- |
| a loop for the type, moving addresses, `wrapping int` arithmetic | 0.5 |
| the same, checked arithmetic, `Volatile` accesses in the loop | 0.8 |
| the same, through `load64` and `store64` of `os.memory` | 1.8 |
| a loop for the type, address computed as `a + i * 8` | 2.5 |
| INT32, moving addresses, result checked for overflow | 2.8 |
| INT32, moving addresses, all of it `wrapping int`, `Volatile` accesses in the loop, checked once at the end | 1.7 |
| a virtual method or a function value for each row | 3.4 to 3.9 |
| the operator chosen by a number in a function for each row | 3.6 |
| the type chosen for each access | 6.6 |

So:

- **Never choose the type per access.** A kernel is written for one physical type and chosen once per vector.
- **Move addresses** (`while (p < end) { ...; p = p + 8; }`) instead of computing them from an index.
- **The hot kernels** (comparison, hashing, `+ - *`, SUM, COUNT, MIN, MAX, copying, gathering, scattering, the integer
  decompressors) are written out per type, by a generator in `tools/codegen` where there are more than a few. The
  bodies are the same text with another load, store and width.
- **Everything else** takes a function value for the row (`fn(int, int): int`): 3 ns more per row is nothing next to a
  date part, a string function or a cast. The executors of E04 come in both forms.
- **By number**: `load64At(a, i)` of `os.memory` computes `a + i * 8` without a check for overflow. The copy of 2,048
  numbers takes 1.26 ns per row with it, 1.66 with `load64(a + i * 8)`, 1.01 without any call (ask A20).
- **What still costs**: a call that is not inlined away, and after each such access the test for a pending exception
  (`load32` of `os.memory` has both). A kernel with `Volatile` accesses has to be a native module, so the few loops
  worth it are in `os.loops`, behind the platform seam, as `copyMemory` is: + - * of INTEGER, BIGINT and DOUBLE.
  Through the executor, for 2,048 rows without NULLs: a virtual `row` 4.3 ns, a loop over `os.memory` 3.4, a
  comparison to booleans 3.0, a selection 5.9.
- **Eight rows at a time.** The C++ compiler makes vector instructions of upstream's loops; Loup's does not. The few
  loops that matter are written with AVX2 in the host lane of `os.vector_loops`: unpacking 13 bits into 4 bytes takes
  0.08 ns per number there, 1.4 in a plain loop of `Volatile` accesses, 2.8 in one over `os.memory`. So the executors
  bring the numbers of a dictionary or a selection next to one another first and then run the loop for flat vectors
  over them. A new loop there needs a twin in the scripted lane and a test in
  `tests/unit/platform/vector_loops_test.lpscr`, which natively runs both the wide and the plain one.
- **Class hierarchies** (operators, expressions, catalog entries) are abstract classes. A virtual call per vector costs
  nothing that can be measured.
- **Generics**: a generic function that calls a method of its type parameter does not build natively in 1.36.1
  (`E_OWN_UNKNOWN_TYPE`), so there are none.

`fast_mem.hpp` is `copyMemory` and `fillMemory` of `os.memory` and `compareMemory` of `common.fast_mem`; a copy of a
known size of 8 or 16 bytes is one or two loads and stores in the loop.
