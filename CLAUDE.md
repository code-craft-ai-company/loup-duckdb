# CLAUDE.md

loup-duckdb is a complete port of DuckDB v1.5.6 to Loup, aimed at Helios (the Loup OS, no libc). 100%
compatibility, measured by DuckDB's unchanged sqllogictest suite and by `.duckdb` files interchangeable with
DuckDB v1.5.6.

## Start here, every session

Read `status/current-work.md`, then `specs/compatibility-target.md` (decisions D1–D11, upstream→here mapping),
`specs/loup-runtime.md` (what comes from the Loup runtime) and `specs/epic-breakdown.md`.

## Rules

- **Only Loup code** (D12): every component is rewritten in Loup, and the project must eventually build and test on
  a machine that runs only Loup code (Helios is all Loup). Write no C or C++, and write our tools (generators,
  runners, CI, scoreboard) in Loup, not Python or bash. Only fetching, building and running upstream's C++
  reference stays on the host: it drives upstream's own binaries (`unittest`, the `duckdb` CLI) and records what
  other checks need as data (E00.49).
- **No C, no FFI, no libc** (D2). Every OS call goes through `source/platform/`. A `third_party/` library is
  either provided by the Loup runtime (`specs/loup-runtime.md`), rewritten in `source/lib/<name>`, or dropped.
- **Upstream is the reference, never edited.** `third_party/duckdb-1.5.6` is pinned by `tools/fetch-upstream.sh`
  (tag v1.5.6, commit 069cc9f9b5be). Its tests run in place; a failing upstream test is fixed in the engine.
- `source/` mirrors upstream `src/`: code for `src/planner/binder/...cpp` goes in `source/planner/binder/...loup`.
  Each module's header comment names the upstream files it ports. Read the upstream file for the behaviour to match.
- Behaviour users can see (results, error messages, EXPLAIN, settings, system views, CLI output) matches
  upstream byte for byte. On-disk bytes match too (D4): `.duckdb` files, WAL, and CSV/JSON/Parquet output.
- **Parser:** the PEG grammar (D3), from upstream `extension/autocomplete/grammar`.
- **Runtime first** (D5, D6, D11): tables, JSON, the common codecs and crypto come from the Loup runtime.
  loup-duckdb does **not** contribute code to the loup repository: we ask Loup to build them (asks A5-A10) and
  support with spec reviews, test corpora from the reference build and prerelease testing. Engine code always
  goes through a small adapter in `source/lib/`, so the switch to the shipped package is local. New needs of that
  kind become new asks (`status/loup-asks/`), filed through Link-AI to project `loup` by the lead (a liaison
  of `loup`).
- Toolchain: Loup Lite 1.36.1 in `~/.loup`, pinned by `tools/toolchain-pin.txt` (env.sh refuses another build, but for
  the build of Loup's main (1.36.3 to be) named in `tools/toolchain-main.txt`, which our largest programs need: set
  `LOUP_HOME` to it); run `. tools/env.sh` first in every shell (sets `LOUPPATH=source`, so
  modules import by path: `from main.version import (...)`). Build: `tools/build.sh` → `build/duckdb`
  (`loup build --runtime libos`: static, no clang, no libc). Unit tests: `tests/unit/<area>/*_test.lpscr`,
  `@mode(host.scripted)`, `from debug.assert import (expectEq, expect)`; run `tools/test.sh`. Unit tests that run whole queries do so only
  natively: `loup run tests/unit/native.loup -- --together FILE…` (one program, as long to build as the shell).
- Conventions (where code goes, module headers, names Loup reserves, pitfalls): `docs/conventions.md`.
- Module modes: shared engine logic is `@mode(host.dual)` (interpreted under `loup test`, compiled natively);
  constants without lists/classes may be `portable`; only entry points and `source/platform/host` are `host.native`.
- Native builds: at most two at a time on this machine, shared with loup-postgresql (`tools/bin/loup` waits for a
  slot). Scratch space is `$LOUP_DUCKDB_SCRATCH` (/mnt/data/myron/scratch/loup-duckdb), never /tmp.
- Loup 1.36.x pitfalls are recorded in `../loup-postgresql/CLAUDE.md` (native leaks, `x!` binding rules,
  reserved words, list fields are values, checked int arithmetic). Read them before writing per-row code; copy a
  rule here when this project hits it. Ours so far: write the type of a `let` bound to an `if` expression
  (the native build refuses it otherwise); use `lower` of `source/common/string_util.loup`, not `toLowerCase()`;
  natively no `abstract func` returns a string or list, and bind a call's result before casting it or chaining on a
  list it returns (these leak); an object made inside the arguments of `super(…)` leaks: put it in a `let` first; so
  does a struct kept in a field that is assigned; `list.filter(fn)` of objects does not build natively: write a loop.
- Roadmap: `tools/roadmap/roadmap_data.py` (and `epics/eNN.py`) is the source of truth;
  `tools/roadmap/build_roadmap.py --markdown|--board|--link|--sync KEY...`. Item keys are permanent once on the board:
  never renumber, give a new item the next free number in its epic, and `--sync` items whose text changed.
- Link-AI: this project's lead bot is `loup-duckdb:lead` (the `linkai` skill; workspace paired at this folder).
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
