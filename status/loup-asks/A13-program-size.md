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

This probably explains the second problem of A12, too.
