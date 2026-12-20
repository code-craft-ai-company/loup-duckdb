# loup-duckdb
*Work-In-Progress*

A complete port of [DuckDB](https://github.com/duckdb/duckdb) **v1.5.6** to Loup (Code Craft AI's
language, `code-craft-ai-company/loup`). The end target is **Helios**, the Loup operating system, which has
no libc, so the port uses no C libraries on any target.

**Goal:** 
- The same SQL, the same results and errors, and the same `.duckdb` files as DuckDB v1.5.6. This is
measured by DuckDB's own sqllogictest suite, run unchanged. Decisions are in
[`specs/compatibility-target.md`](specs/compatibility-target.md); the work is broken down in
[`specs/epic-breakdown.md`](specs/epic-breakdown.md) and planned on the Link-AI board of project
`loup-duckdb` ([`specs/roadmap.md`](specs/roadmap.md)).
- Stress the language syntax and semantics and show it capabilities and help form the foundations of the Loup language.
- 
## Layout

| Path | What it holds |
| --- | --- |
| `source/` | the engine; mirrors upstream `src/` (`source/planner` is upstream `src/planner`) |
| `source/platform/` | the only code that touches the OS: a host backend now, a Helios backend later |
| `source/extension/` | the in-tree extensions (core_functions, json, parquet, icu, tpch, tpcds, autocomplete), linked statically |
| `source/shell/` | the `duckdb` CLI (upstream `tools/shell`) |
| `source/lib/` | libraries that upstream takes from `third_party/` and the Loup runtime does not provide |
| `tests/unit/` | Loup unit tests (`*_test.lpscr`) |
| `tests/harness/` | the Loup sqllogictest runner, which runs the upstream tests in place |
| `tests/compat/` | dated scoreboards of the upstream suite |
| `specs/` | requirements, decisions and design |
| `status/` | the live picture of the work, and asks to the Loup project (`status/loup-asks/`) |
| `tools/` | developer scripts: fetch upstream, build, test, roadmap |
| `third_party/` | the pinned DuckDB v1.5.6 source, the reference (fetched by `tools/fetch-upstream.sh`, not committed) |

## Building

```
tools/fetch-upstream.sh     # once: clone and verify DuckDB v1.5.6 into third_party/
tools/build.sh              # build/duckdb (static, no libc: loup build --runtime libos)
tools/test.sh               # unit tests
```

## License

DuckDB is MIT-licensed (© Stichting DuckDB Foundation). This port is derived from it; see
[`NOTICE.md`](NOTICE.md).
