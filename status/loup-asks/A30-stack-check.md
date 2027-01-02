# Ask A30 (draft, not filed): the check for stack overflow is in nearly every function of a large program

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main fba382eee, native, `--runtime libos` (loup#2367).

**What happens.** A function checks the remaining stack at its entry when it is on a cycle of the call graph. In our
shell 29,097 of 32,915 functions are, also functions that call nothing, such as a store of four bytes:

    func store32At(a: int, i: int, v: int) { store32(a + i * 4, v); }

`compiler/loup_llvm/stack_check.loup` gives every function an edge to every `finalize` body, since a function may end a
value. One destructor that reaches far (ours free memory through the buffer manager) then puts everything it can reach
on a cycle.

**What it costs.** The check is four instructions and a raise, and `loup-llbe` no longer inlines these functions. The
same source, with the tool chain of 329815496 and with this one: query 9 of TPC-H 2,291 and 2,581 million instructions,
a recursive query 887 and 941 million, the loop that puts the keys of a join into its hash table 43% more.

**What we do until then.** Our builds use a `loup-llvm` that leaves the check out when `LOUP_NO_STACK_CHECK` is set.

**What we ask.**

1. No edge to the destructors from a function that holds no value with a count: all its registers are numbers, truth
   values or characters. That alone covers the loops over raw memory.
2. For the others an edge only to the destructors of the classes whose values it may end.
3. The check in one function of each cycle, not in all: a set of functions that every cycle goes through, such as the
   targets of the back edges of a depth-first walk.
4. A switch of `loup build` for programs that bound their recursion themselves, as upstream does with
   `max_expression_depth`.
