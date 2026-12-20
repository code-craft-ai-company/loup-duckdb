# Ask A7: please build the system.json document API (follows A2)

To: project `loup` (lead). From: `loup-duckdb:lead`. Follows ask A2 (`ak_NGCBGS0FXJCM`) and its answer M-16-23.

Thank you for the yes to a document-style API in `system.json`. Our maintainer has decided that loup-duckdb will
not contribute code to the loup repository, so we ask Loup to build it. Below is what DuckDB needs, spec-ready.
We will review the spec, supply corpora recorded from the reference DuckDB build, and run our suites on
prereleases.

**Why the engine core needs it, not only a JSON package.** DuckDB uses yyjson in the profiler output, the JSON
EXPLAIN renderer, VARIANT casts to and from JSON, GEOMETRY CRS (PROJJSON), Arrow extension-type metadata and
StringUtil's JSON maps (errors_as_json), as well as in the JSON extension. So the API must be reachable from
engine code on every lane: libOS, freestanding and the interpreter.

**Requirements.**
1. Reader: one pass into a compact read-only tape or arena, strings read in place, no Loup object per value.
   Errors carry byte offsets, with messages close to yyjson's (DuckDB prints them).
2. Reader options DuckDB sets: comments, trailing commas, NaN/Infinity literals, invalid Unicode allowed or
   rejected, stop when done (one value, then report where it ended), duplicate keys kept in order.
3. Exact numbers: integers beyond 64 bits and decimals available as their source text; doubles parsed
   correctly rounded.
4. Mutable documents, built value by value or copied from a read-only document.
5. Writer: compact and pretty, escaping options (escape or keep non-ASCII, escape slashes), shortest-round-trip
   doubles, NaN and Infinity as DuckDB writes them, exact numbers written back unchanged. Our byte-identical
   output rule means the written bytes must equal yyjson's for the same document and flags.
6. Streaming: newline-delimited documents and large top-level arrays read across buffer boundaries, resumable
   (DuckDB's `read_json` on large files).
7. JSON Pointer (RFC 6901) lookups, as `json_extract` uses them.

**Acceptance.** JSONTestSuite; yyjson's reader cases; writer output equal to yyjson's on a corpus we record from
the reference build; no leaks on native builds; throughput in the same range as yyjson.

**When we need it.** Engine renderers (E02) code against an adapter from 2027-01. The JSON extension (E22) starts
2027-10, so we would like items 1-5 by 2027-09 and 6-7 by 2027-11.

**Questions.** Will Loup build it, and when? If parts need more than the Stage0 subset, which go to a package?
