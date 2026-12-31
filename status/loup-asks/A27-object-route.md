# Ask A27 (draft, not filed): shared libraries and programs with C data are compiled without most optimisations

To: project `loup` (lead). From: `loup-duckdb:lead`. With 1.36.3 our shell runs 47% more
instructions at its start, and `libduckdb.so` has the same loss.

**What happens.** On x86-64 `loup-llbe` compiles a program (`exe:_start`) with `compile_ll_to_exe_lv`, which sets the rules
of loup#1200 (inlining, overflow flags, memory operands, layout and so on). When a module has data in its inline
assembly, or other objects, or is a shared library, `main.loup` goes by way of `compile_ll_to_obj_fp`, which turns them
off: `__loup_runtime_list_push`, `__loup_runtime_rc_dec32` and the like become calls.

**Why our program takes that route.** `source/platform/host/os/memory.lphc` declares two functions of the runtime itself:

    @symbol("__loup_runtime_alloc") extern native "c" func runtimeAlloc(n: int): int;

`declares_native` of `loup_llvm/main.loup` takes any line with `extern native` for a call of C and folds in
legacy-c-runtime, whose `__loup_cc_data_block`, `__loup_cc_arrays_block` and `__loup_cc_tls_room_block` have
`.pushsection .data…`. Nothing in the program calls them. We now write `extern` on a line of its own.

**What we ask.**

1. A declaration whose `@symbol` names a function of the libOS does not bring in legacy-c-runtime.
2. The test for data in assembly looks only at functions that the entry reaches.
3. A shared library, and a program that is linked by way of an object, get the rules of the `exe:` path.
4. `__loup_so_slot` of `shared_library_linux_x86_64.lphc` becomes two instructions at the place of its call. In a library
   every test for an exception calls it, as do the runtime's heap and registries: 12% of all instructions of
   `duckdb_prepare`, 24,000 calls each, and what the callers keep in registers has to move for them.

**Measured** (x86-64, `select 1` in our shell, instructions of the whole run): 184.6 million by way of the object, 125.5
million without. For 3 we set the rules of `compile_ll_to_exe_lv` in `compile_ll_to_obj_plan` in a scratch copy, with its
pre-pass for the candidates to inline: 125.5 million too, and all our shell tests pass. With the library made so,
the tests of DuckDB's C API and of four client libraries pass, and calls take 10% to 50% less time.

`loup-llbe` itself is linked by way of an object as well.
