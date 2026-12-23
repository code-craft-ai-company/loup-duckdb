# Ask A13 (draft, not filed): a Loup Lite release with the fix of loup#2607

To: project `loup` (lead). From: `loup-duckdb:lead`. Will block the engine: every item adds to its size.

**What we see.** On 1.36.1 two unit tests that load the whole parser stopped compiling after a function was added to
an unrelated module: "function '__text_b64_val' expects 1 argument(s), but 3 provided" for the constructor of a class,
or "this call omits an argument that has a default value, but the callee's default could not be located for lowering
(ruling DEF-1)".

**Why.** loup#2607: past 2 to 3 million syntax nodes a program's ids run into those of the standard library's modules
(system.text's begin 2 million after the program's). It is fixed on Loup's main since 2026-12-07 (loup#2607,
loup#2622), after 1.36.1.

**What we did.** The interpreter's lane no longer imports `system.text`, so these tests compile again; the next module
in line is `system.env`. That gains little. We need a release with the fix before the engine's own size gets there.

**2026-12-23: we are there.** The native test of the SELECT binder has 6 million syntax nodes. Its own ids now reach
those of the built-in module of `Regex` (11,000,000 on), and the build says nothing: it gives `pc * width` in
`Regex.search` the type marks of a node of ours, so an integer is counted as a string. Each regex then ends in a crash or in
"arithmetic overflow: result does not fit uint64", in some builds and not in others, since every change moves the ids.
So a program of this size can be wrong anywhere, and from here on we need a toolchain with the fix.

This probably explains the second problem of A12, too.
