# Ask A16 (draft, not filed): lowering a large program takes hours

To: project `loup` (lead). From: `loup-duckdb:lead`. Slows every native build of the engine.

**What we see.** The native build of our test program (the whole engine, about 1,700 modules) takes one to two hours on
Loup's main (527c413da). Nearly all of that is `loup-llvm` on one processor, before clang starts.

**Why.** Samples of the running `loup-llvm` stand in two places of `source/runtime/compiler/ir/lower_mir.loup`, and
both go over a table of the whole program once for each class:

- about 40%: `f1_add_inherited_ret_types` compares each name of `ret_types` with the prefix `<Ancestor>.` for each edge
  from a class to a base class.
- about 55%: `lower_module` goes over all keys of `xmod_field_buffer_dims_g`, `xmod_field_buffer_elem_g`,
  `xmod_field_buffer_zero_g` and `xmod_field_anns_g` for the prefix `<Class>#`, for each class of each module.

**What we ask.** Tables of these keys by class, made once, so that both places look a class up. The order of the keys
of a class should stay as it is, then the output does too.

**How to see it.** Any program with a few thousand classes: the time grows with the square of their number.
