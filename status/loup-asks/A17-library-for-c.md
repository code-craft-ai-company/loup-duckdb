# Ask A17 (draft, not filed): a library that a C program can link

**Met** by Loup's main of 2026-12-31 (329815496): `loup build --lib shared` makes our `libduckdb.so`. It need not be filed.

To: project `loup` (lead). From: `loup-duckdb:lead`. Holds up E27.16 to E27.26 (the C API and ADBC).

**What we want.** `libduckdb.a` and `libduckdb.so` for C programs on Linux, written in Loup: about 500 `@cexport`
functions over the engine.

**What works on main (527c413da).** `@cexport` wrappers, objects that live between calls, caught exceptions, finalizers
and calls of C function pointers from an `asm` block all worked in a C program that we linked by hand from the object of a
program and the companion runtime.

**What we ask.**

1. `loup build --lib static` and `--lib shared` on the libc foundation, where today E-BUILD-NATIVE says "links an
   executable only". The library holds the runtime, exports the `@cexport` names only, and has no `main`. The archive
   needs an index (`ranlib`).
2. `__loup_make_slice` visible to `extern native "c"` declarations there, as it is in the libOS. It is `static` in the
   companion, so a program that makes strings from memory links with `--runtime libos` only.
3. A word on what a library must call before its first function (module-level initialisers, the stack's base for
   checks) and whether C threads other than the first one may call in.
4. If you see a way: a typed declaration for a C function pointer, so that callbacks need no `asm`.

**How to see it.** `loup build --lib static` on any package with a `@cexport` function; for 2, `--runtime libc` on a
program that calls `__loup_make_slice` through `extern native "c"`.
