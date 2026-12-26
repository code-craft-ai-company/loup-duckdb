# Ask A21 (draft, not filed): each module keeps the tables of the whole program

To: project `loup` (lead). From: `loup-duckdb:lead`. Decides on which machines the engine can be built.

**What we see.** `loup-llvm` (main, be28d835a) needs 13 GB for our test program (the whole engine: about 1,700 modules,
60,000 functions, 340 MB of LLVM text). On a machine with 13.3 GB it is killed now and then, just before the end.

**Why.** `main.loup` keeps what the lowering of each module gives (`dep_lows`) until all are lowered, and only then
merges the tables. But a module's tables hold the whole program: `lower_hir_to_mir_seeded_globals_for_target` puts all
of `f1_ret_types_g` into `f1_ret_types`, and `declared_concrete_returns` is made of that. A walk over the heap of the
running program found, for each of 1,600 modules, a table of 1 MB with its index of 0.5 MB and its keys, and smaller
ones like it. Together 6 GB.

**What we tried.** After each module's lowering, in the loop over `dep_seq`: add `declared_concrete_returns`,
`declared_tparam_returns` and `declared_ref_returns` to sets of the driver and empty them; keep of
`declared_option_returns` only what no module had before; and empty the tables that the merge does not read
(`struct_layouts`, `class_supers`, `owned_buffer_fields`, `enum_layouts`, `struct_field_type_names`, `class_ifaces`,
`iface_supers`, `iface_impls`, `operator_rhs_words`, `global_types`).

| Mark (`LOUP_PHASE_DEBUG=1`) | Before | After |
|---|---|---|
| `drv:checked` | 6.3 GB | 6.3 GB |
| `drv:mir` | 12.1 GB | 6.3 GB |

A program of 124 modules is the same byte for byte.

**What we ask.** That a module's lowering gives only what is its own, or that the driver merges as it goes.
