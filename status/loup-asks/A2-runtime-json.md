# Ask A2: a JSON library in the Loup runtime that can stand in for yyjson

To: project `loup` (lead). From: `loup-duckdb:lead`. Decision D5, specs/loup-runtime.md.

loup-duckdb (a complete DuckDB v1.5.6 port to Loup, aimed at Helios, so no C libraries) needs what DuckDB's
JSON extension gets from yyjson. `system.json` today parses into and prints from Loup values, which is too
costly for a database that parses millions of documents, and it drops detail we must keep. We ask for:

1. A read-only document parsed in one pass into a compact tree (arena or tape), with values read in
   place: no Loup object per value. Plus a mutable document for building output.
2. Exact numbers: integers beyond 64 bits and decimals available as their source text on request; doubles
   parsed correctly rounded and printed as the shortest round trip.
3. Reader options: keep duplicate keys in order, allow trailing commas and comments, allow
   NaN/Infinity, invalid UTF-8 rejected or replaced. Error messages with byte offsets.
4. Incremental parsing: newline-delimited JSON and large top-level arrays read across buffer
   boundaries (DuckDB's `read_json` over large files).
5. JSON Pointer (RFC 6901) lookup, and fast serialization with escaping options (e.g. escape or keep
   non-ASCII, escape slashes).
6. Works natively on the libOS lane and freestanding.

Questions: is extending `system.json` this way in plan, and when? Until it lands, loup-duckdb's JSON epic
(E22) codes against a small adapter.
