# Ask A31 (draft, not filed): no exception check behind a call that cannot throw

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main fba382eee, native, `--runtime libos`.

**What happens.** `loup-llvm` puts a test of the exception flag (read a thread-local word, compare, branch) behind every
call, also of a function in which nothing can throw:

    pub func load64(a: int): int { return Volatile[int].at(a).read(); }

`loup-llbe` inlines the function but keeps the test, since the volatile access might change the flag for all it knows.
A loop over raw memory has one such test, or two, for every number it reads or writes.

**What it costs.** Our shell has 163,000 of these tests. We took its IR, looked for the functions that cannot throw (no
raise, no indirect call, no call of an unknown function, and only calls of functions that cannot throw either) and left
out the tests behind calls of these: 6,300 of 32,900 functions, 31,000 tests. Millions of instructions before and after:

| Query | before | after |
| --- | --- | --- |
| TPC-H 1 | 2,120 | 2,103 |
| TPC-H 3 | 917 | 896 |
| TPC-H 9 | 2,287 | 2,161 |
| TPC-H 18 | 2,297 | 2,106 |
| json_extract of 20,000 texts | 173 | 167 |

The program is 3.7% smaller, with the same results.

**What we ask.** That `loup-llvm` finds out which functions cannot throw (the strongly connected parts of the call graph
from the leaves up, as it does for the check of the stack) and leaves out the tests behind calls of them. It helps to
know of its own runtime functions too: `__loup_runtime_str_concat` (7,500 calls with a test behind), `value_release`
(4,900), `list_push` (4,000), `value_copy` (3,600), `value_hold` (3,200) and `str_eq` (2,800) throw never or only when
there is no memory, which ends the program.

**What we do until then.** The small functions over raw memory are written so that they cannot throw (`as wrapping`), so
they will gain as soon as the tests go.
