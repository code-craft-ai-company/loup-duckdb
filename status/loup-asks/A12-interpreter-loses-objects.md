# Ask A12 (draft, not filed): the interpreter of Loup Lite 1.36.1 loses live objects

To: project `loup` (lead). From: `loup-duckdb:lead`. Low priority: natively nothing of this happens.

**What we see.** A long unit test under `loup test` stops with an error that cannot be true: "no method 'push' on a
value of type 'None'", "'.values' on None" and the like, for objects that are held by a local variable or a field.
Which object it is moves with every change of how much is allocated before. The same test compiled with
`loup build --runtime libos` passes, with right results and nothing left alive.

**How to see it.** Commit 20cf749 of loup-duckdb with this project's rewrite of `source/common/types/value.loup`
(first commit after it), and the two halves of the old `tests/unit/parser/grammar_test.lpscr` put together again:
`grammar_test.lpscr` plus `grammar_coverage_test.lpscr` in one file. Each half passes alone. Neither more stack nor
`LOUP_INTERP_NO_APPEND_REWRITE=1` changes anything.

**What we suspect, unproven.** The collector of the interpreter (`gc_safe_point`, `gc_mark_all`, `gc_collect` in
`interp.loup`) misses a root: a collection runs after max(4096, survivors) allocations, which fits an error that moves
with the number of allocations. We have no small repro. A switch that collects at every n-th allocation would find it.

**A second one in the same tests.** `statementsOf(g, sql, ParserOptions());` as a statement in a `try` of a test file
gives "E0001: this call omits an argument that has a default value, but the callee's default could not be located for
lowering (ruling DEF-1)". With `let made = ` before it the same line works. We pass the arguments.
