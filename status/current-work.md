# Current work

## 2026-12-19: repository set up (lead)

- Upstream DuckDB v1.5.6 cloned and pinned (`tools/fetch-upstream.sh`); codebase analysed into 36 epics
  (`specs/epic-breakdown.md`).
- Decisions D1–D8 recorded (`specs/compatibility-target.md`): complete port, Helios with no libc, PEG parser,
  byte-compatible `.duckdb` files, JSON/codecs/tables from the Loup runtime, static extensions, host first.
- Scaffold: `loup-duckdb.lppkg`, `tools/{env,build,test,fetch-upstream}.sh`, the CLI stub
  (`build/duckdb -version` prints upstream's version line), one unit test.
- Runtime asks A1 (tables), A2 (JSON), A3 (codecs) drafted in `status/loup-asks/`, to be filed with project `loup`.
- Link-AI: workspace paired (tc-app-server:loup-duckdb), `loup-duckdb:lead` enrolled and holds the lead; liaison of
  `loup` approved (ar_WSFA889QDECA); asks filed 2026-12-19: A1 tables ak_04XH9802KRNA, A2 JSON ak_NGCBGS0FXJCM, A3
  codecs ak_N49F02WTRCVJ, A4 AES-GCM ak_WX649SEZ09JR (status/loup-asks/FILED.md).

## 2026-12-19: roadmap deep pass (lead + 8 agents)

- Every epic rewritten into its full task list: 36 epics, 199 segments, 1,073 items (777 features, 296 tasks;
  p1 770, p2 243, p3 58, p4 2), in `tools/roadmap/epics/eNN.py`; rendered to `specs/roadmap.md`.
- `tools/roadmap/coverage.py --check`: all 2,399 in-scope upstream paths (source files, third_party libraries,
  test/sql directories) are named by some item. `--sizes 1500`: 21 items over 1,500 upstream lines, all generated
  code/data tables or single upstream files split by content across several items.
- `tools/roadmap/validate.py`: keys dense, references resolve; 53 files named by two epics reconciled to one owner
  (2 deliberate shares: printf.cpp, data_table.cpp).
- Open points for the user (decided 2026-12-19, below): byte-identical vs interchangeable
  `.duckdb` output; libm as a runtime ask; MD5 and regex needed by the test runner in E00, months before E28/E33;
  corrections to asks A2 (core dependency), A3 (LZ4 block only, gzip framing, XXH64), A4 (no CTR/PBKDF2 needed).

## 2026-12-19: decisions and Loup's answers (lead)

- The user decided the deep-pass open points (D4, D9, D10 in `specs/compatibility-target.md`): byte-identical files
  (new E00.47, deterministic reference build); libm asked of Loup as A5 (`ak_3FT9NFEWQJTR`; E18.24 is an adapter,
  E18.65 the fallback); MD5 moved into E00 (E00.46) and the runner uses `system.regex` directly (E00.14, E00.17);
  scope corrections posted in the A2, A3 and A4 threads (A3 now also asks for XXH64).
- Loup answered A1–A4 (decision M-16-23, D11): yes to tables (one Arrow table shared with loup-sqlite and
  loup-postgresql), JSON (a document API in `system.json`) and codecs (a package), but **loup-duckdb builds them**,
  spec PR first, as PRs to loup. AES-GCM/CTR already exist in the loup repository's `loup.crypto`, not shipped in
  Lite 1.36.1; the gaps (constant-time AES, streaming AEAD, loup#3479) are ours too. `specs/loup-runtime.md`.
- Roadmap: 1,077 items (4 new, 10 changed), on the board (`build_roadmap.py --board`, `--link`, `--sync`).
  Keys are now permanent: a new item takes the next free number in its epic (validate.py checks 1..N, any order).

## 2026-12-20: Loup runtime work planned (lead)

- New epic E36 (user's direction): 7 segments, 38 items, 2026-12-21 to 2028-01-14, ordered by when the engine
  needs each piece: contribution workflow, unreleased packages and the joint table spec; the table package; libm
  (A5) and loup#3479; the system.json document API; the codec package in three parts. Large libraries are split
  to the roadmap's item size (zstd into 10 items, Brotli into 5).
- 20 'If ask A1-A4 is declined' items retired (`RETIRED` in roadmap_data.py: resolved wont_fix on the board, keys
  kept). E00.24 and E13.12 stay as interim measures until the codec package lands. E29.s4 became the switch-over
  (E29.16). E00.41-43 and E00.45 record Loup's answers.
- build_roadmap.py gained `--segments` (rename and redate in the draft), `--retire`, a standalone `--propose`
  and per-segment dates; `tools/roadmap/linkai_api.py` makes API calls the bot CLI lacks.

## 2026-12-20: asks instead of contributions (lead)

- The user decided loup-duckdb does not contribute code to the loup repository, and made this bot a liaison of
  `loup`. Filed: A6 tables `ak_0VWM8SNRVYKJ`, A7 JSON document API `ak_C3FSHTN1TS4C`, A8 codec package
  `ak_W6AV2BKYAAJR`, A9 loup#3479 and ciphers in Lite `ak_MTBRD33RQND5`, A10 packages before a release
  `ak_2SFVGVS5C03W`; A5 thread corrected (Loup to build the libm). Each carries spec-ready requirements,
  acceptance tests and our dates.
- E36 on the roadmap still describes contribution work (proposal rm_GVGV40PDHA86, not yet accepted); it needs
  reworking into ask tracking and our support work, pending the user's direction.

## 2026-12-20: E36 reworked into ask tracking; fallbacks restored (lead)

- E36 (7 segments, 16 items): track A5-A10 and use merged packages before a release (A10); review Loup's specs;
  supply test data from the reference build (Arrow vectors, libm results, crypto vectors, JSON and codec corpora);
  test prereleases and accept each package. 22 E36 items that planned writing the packages are retired.
- The 20 fallbacks are restored and reopened on the board, renamed 'If ask A6-A9 is declined' (p3); E29.s4 holds
  the codec fallbacks and the switch-over (E29.16). Roadmap: 1,094 items; proposal rm_GVGV40PDHA86 re-proposed.

## 2026-12-20: E00, the toolchain, the reference build and the runner's front half (lead)

- Proposal rm_GVGV40PDHA86 accepted and linked; A6-A10 accepted by Loup (no timeline), A5 received.
- E00.1 toolchain pin (`tools/toolchain-pin.txt`, checked by env.sh), E00.2 version line, E00.5 upstream pin (tree
  hash, no stray files), E00.6 reference build (`tools/build-reference.sh`, `$LOUP_DUCKDB_SCRATCH/reference`),
  E00.11 file reader (`check-parser-dump.sh`: 4,870 files equal; the check and its C++ dump tool were removed
  under D12 on 2026-12-20, after the reader passed), E00.12 discovery (`check-test-list.sh`) resolved.
  E00.3 conventions (`docs/conventions.md`) and E00.10 runner design (`specs/sqllogictest-runner.md`) await review.
- E00.18/E00.19 expansion committed (`expand.loup`); `check-expand.sh` compares it with `unittest --output-sql`.
  The items stay open until the reference backend (E00.14/15/28).
- E00.47: patch 0001 seeds every unseeded RandomEngine from LOUP_DUCKDB_RANDOM_SEED: CSV and Parquet become
  reproducible. `.duckdb` files still differed: upstream writes bytes it never initialised (the gap of an
  uncompacted FSST segment, header padding). Patch 0002 zeroes buffers from LOUP_DUCKDB_ZERO_INITIALIZE (upstream's
  `unittest --zero-initialize`, plus the encryption buffer that setting misses: 4 bytes per encrypted block header);
  D4 now says loup-duckdb writes zeros there. `check-reference-determinism.sh`: all 9 files identical across runs.
- E00.13 substitutions committed (`env.loup`): `check-expand.sh` now equals upstream's runner on all 4,870 files.
- Native libOS probe: only the prelude's `exec(argv)` runs processes (all of `io.proc` fails to build, loup#1119);
  `env()`, `executablePath()`, `io.fs` and `/usr/bin/timeout` work. Recorded in the runner design.
- Link-AI's live feed keeps answering HTTP 502; the bot's lease had lapsed (reclaimed with `persona claim`).

## 2026-12-20: only Loup code (D12) (lead)

- The user: the project rewrites every DuckDB component in Loup, and it must eventually build on a machine that runs
  only Loup code. Recorded as D12 and in CLAUDE.md: no C or C++ of ours, tools included.
- The C++ reference driver planned for E00.28 is dropped: the reference backend drives upstream's own `unittest`
  (verdicts) and `duckdb` CLI (outcomes), one script per file through `exec`. E01.17's C++ I/O driver became the CLI.
- Removed `tools/reference-driver/parse_dump.cpp` with `tools/check-parser-dump.sh` and the Loup dump it compared
  against; E00.11 had passed it on all 4,870 files, and E00.28's verdicts cover the reader from here on.
- Still on bash/Python: `tools/*.sh` (wrapping `loup build`/`loup test`), the host-only reference checks and the
  roadmap tools. Only the first are in the build path; they move into Loup before E34.
- The user asked for a reference extension showing how to extend loup-duckdb in Loup, as upstream's demo
  extensions do in C++: new items E24.40 (examples/extension-demo, docs/extending.md) and E24.41 (embedding
  examples). Not yet on the board (lead lease lost): `build_roadmap.py --sync E24.40 E24.41 E24.32 E35.13 E00.28
  E01.17`.
- "Helios is all Loup": D12 widened to every tool of ours. The code generators (E00.34-E00.40, E05.6, E23.3), CI
  (E00.4), the scoreboard (E00.30), the Helios image builder and lint (E34.13, E34.2) and the leak harness (E35.22)
  are now planned in Loup. New E00.49 records the reference's answers as data so comparisons run without it, and
  E25.22 ports the pytest shell tests to Loup for Helios (E34.15). Board sync pending with the others:
  `--sync E00.4 E00.9 E00.27 E00.30 E00.34 E00.35 E00.36 E00.37 E00.38 E00.39 E00.40 E05.6 E23.3 E34.2 E34.13
  E34.15 E35.22 E36.2 E00.49 E25.22`.

## 2026-12-20: E00.46 MD5 (lead)

- `source/common/crypto/md5.loup`: DuckDB's streaming MD5Context (add, addBytes, finish, finishHex) and md5Hex.
  `tests/unit/common/md5_test.lpscr`: RFC 1321 suite, reference CLI values (UTF-8, padding boundaries 55-65,
  1000 bytes), pieces across blocks, and the runner's result hash of test_repeat_function.test (10000 values
  hashing to 532e2dcd...). Native probe ($LOUP_DUCKDB_SCRATCH/probe-md5) prints the same digests. Board resolve
  pending (lease).

## 2026-12-20: E00.28 rethought; E00.14 statement verdicts; E00.8 baseline running (lead)

- E00.28: the duckdb CLI cannot stand in for the engine (no column types; errors on stderr not tied to commands).
  Outcomes will be recorded from upstream's own runner in mode output_result (probed: names, types, rendered
  values and error text per command) and replayed (E00.49). Runner design section 3 rewritten.
- E00.14: `sqllogictest/statement.loup` (CheckStatementResult: ok/error/maybe/debug, internal errors, raw and
  substituted error text, ignore_error_messages as skip-rest or skip-mark) and `sqllogictest/regex.loup`
  (system.regex with `.` rewritten to `[\s\S]`, full match). `tests/harness/regex_sweep.loup`: all 1,718
  upstream patterns compile. Still to do for E00.14: wire into the runner and the verdicts on recorded outcomes.
- E00.8: `tools/record-reference.loup baseline` (Loup, D12) runs the reference unittest per file into
  `tests/compat/reference-baseline.json`. Default set (4,120 files): 4,066 pass, 53 skip, 1 fail
  (attach_fsspec: an artefact of the absolute --test-temp-dir, to triage). The 750 hidden files (.test_slow) are
  being recorded and will be added to the same file; the full outcome recording (E00.49) runs alongside.
- E00.15-E00.17 `sqllogictest/query.loup` (CheckQueryResult), E00.18/E00.21 `sqllogictest/run_file.loup` (the step
  loop and the file verdict). E00.49/E00.28: `record-reference.loup outcomes` records upstream's runner in mode
  output_result (the switch goes into the deterministic build's tree copy, restored after each file);
  `tests/harness/backend/reference.loup` replays it; `tests/harness/check_runner.loup` compares verdicts with the
  baseline. First sample (test/sql/error, test/sql/catalog): 124 of 124 files agree; 4 concurrent-loop files are
  unsupported until E00.20. Note: a failed result's ToString is GetError() plus a newline, and <REGEX>: full-matches
  that, so EngineError.text keeps the newline.

## 2026-12-20: running processes: io.proc now, ask A11 for native and Helios (lead)

- The user decided that scripts and native programs both need a proper way to run a process. Probed on 1.36.1:
  `io.proc` works fully under `loup run` (cwd, env, timeoutMs, memoryLimit, start/poll/kill); a native libOS
  program can only `exec` (loup#2443; the spec had cited loup#1119, the general refusal). Loup's `main` has
  L7.1a (the `_ps_*` primitives on Linux), unreleased; nothing for Helios yet.
- Ask A11 drafted (`status/loup-asks/A11-native-processes.md`): native `io.proc` in a Lite release, and the
  same contract on Helios. Not filed: the `loup-duckdb:lead` role is held by another session. E36.39 follows it;
  E36.1 and E00.27 updated. Sync: `--sync E36.1 E36.39 E00.27` (and the E36 epic title).
- The recordings were stopped by memory pressure (both resume); the baseline restarted under a 16 GB cap.

## 2026-12-21: E05: the PEG parser's front, quoting, error excerpts (cloud session)

- E05.3, E05.5-E05.9: the grammar files (verbatim), `tools/codegen/inline_grammar.loup` (its text equals upstream's
  `inlined_grammar.gram`), the tokenizer, the grammar parser, the matcher and its parse tree in `source/parser/peg/`;
  `stripUnicodeSpaces` in `source/parser/parser.loup`.
- Check: `tests/harness/peg_corpus.loup` runs the SQL of all 4,120 `.test` files (77,601 texts, distinct within each of
  four shards) through our matcher and the reference's `check_peg_parser`: 77,601 agree, 0 differ. Message and
  position of the 145 rejected texts equal the reference's; files with text outside ASCII were compared again after the
  switch to ASCII lowercasing. The 750 `.test_slow` files too: 149,552 texts in four shards agree, 0 differ, with the
  17 rejected ones equal in message and position.
- E05.4: `source/parser/keyword_helper.loup`; categories equal `duckdb_keywords()`. columns, generated, map, struct
  and try_cast are in two PEG lists but only type/function names in kwlist.hpp, which quoting follows.
- E05.22: `qualified_name.loup`, `query_error_context.loup`. 2,221 generated errors (long lines, CR, tabs, CJK, emoji)
  give the reference's excerpt byte for byte.
- Part of E30.1, E30.3, E30.6: `tools/codegen/unicode_display.loup` converts utf8proc's widths and grapheme classes into
  runs of code points (`source/lib/unicode/`), not into the full property records E30.1 plans: 23 KB, enough
  for clusters and widths. 12,616 sequences of all classes count as in the reference (for E18: `length_grapheme`
  answers the byte length for an all-ASCII string, so CR LF counts 2 there).
- Still open: E05.4 `duckdb_keywords()` itself and the listed upstream tests (they need the engine); E05.8/E05.9
  suggestions for autocomplete, keyword overrides, the recursion-depth limit; E05.22 `qualified_name_set.hpp`;
  E30.1's other fields. Board not synced (the lead role is held elsewhere), and the native `if`-expression
  problem (`status/loup-asks/repro-if-expression-type.loup`) is not filed with Loup.

## 2026-12-21: E05: the syntax tree (cloud session)

- E05.1, E05.10-E05.15: `source/parser/` holds the classes for expressions, query nodes, CTEs, result modifiers,
  table references and pivots, each with toString, copy and equals; beneath them logical types, constant values,
  128-bit integers and the texts of doubles (`source/common/types/`, parts of E03) and the enums
  (`tools/codegen/enum_util.loup`, part of E02.18). `source/common/unordered_order.loup` gives the order in which
  upstream walks its unordered sets, which shows in SQL text and files (EXCLUDE, REPLACE, RENAME, named parameters).
- Written by hand and not generated as E05.1 planned: the classes carry little that a generator could know. The
  serialization (`source/storage/serialization/{,de}serialize_parser.loup`, over `source/common/serializer/`) is by
  hand until E00.35's generator covers all of upstream's 18 specs.
- JSON form (parts of E22): `source/extension/json/json_{,de}serializer.loup`, on the adapter `source/lib/json/`
  until ask A7 delivers.
- Check: `tests/harness/tree_corpus.loup` takes the SELECT statements of the `.test` files (36,058 and 36,060 texts)
  through the reference's `json_serialize_sql` and `json_deserialize_sql`, for storage versions v0.10.2 and latest.
  All 72,118 agree: same SQL text, same JSON (sets compared as sets), equal copies, and the same error for the 12 the
  reference cannot read back. A native build runs it in 7 seconds and holds its memory steady over repeated passes,
  apart from about 80 bytes for each DOUBLE constant read (not explained).
- Not there yet: Hash and `parsed_expression_iterator`/`expression_util` (E05.10), StatementNode (E05.13),
  ColumnDataRef, DelimGetRef and BoundRefWrapper (E05.14), type names bound to built-in types and casts of constants
  in pivot lists for old storage versions (E04), and the binary format (E02.20). The listed upstream tests need the
  engine. Three leaks and their ways around: `status/loup-asks/repro-native-leaks.loup`, not filed. Board not synced.

## 2026-12-22: E05: SELECT statements from the parse tree to the syntax tree (cloud session)

- E05.2, E05.24-E05.34: `source/parser/peg/transformer/`. It builds the trees of upstream's **default** (libpg_query)
  parser, with its query locations, its counting of expression depth and its error messages; the PEG grammar only
  decides what is accepted. Where upstream's own PEG transformer differs, the module headers say so.
- `tools/codegen/check_transformer.loup` lists the grammar rules no function handles: 397 covered, 331 belong to
  statements not ported yet. It lives beside the other generators, not in `tools/peg` as E05.2 planned.
- Checks: `tests/harness/transform_corpus.loup` over the suite's 36,060 SELECT texts: 36,058 give the reference's tree,
  locations included; the 2 others are the `->>` and `==` gaps below. Depth limits: 181 of 197 queries need the same
  max_expression_depth, the other 16 use syntax that only one of the two parsers accepts. Unit test:
  `tests/unit/parser/transformer_test.lpscr` (54 trees, 28 error messages with positions, 26 depths), with data
  written by the reference CLI from the `.sql` files beside it.
- Memory, natively: 3,000 queries of the corpus leave one object behind. `SELECT * EXCLUDE (..) REPLACE (..)` still
  leaves about 0.5 KB per statement (not explained). New leak patterns: `docs/conventions.md` and
  `status/loup-asks/repro-native-leaks-objects.loup`, not filed.
- Not there yet: every other statement (E05.35-E05.45); PIVOT without a value list is refused as not ported,
  as it needs CREATE TYPE statements in front of it (E05.19); the engine does not call the transformer yet.
- Differences between the grammars, for E05.50:
  - precedence: `->>`, and `==` binds tighter than `=`;
  - accepted here only: `a = b = c`, `a <= b < c`, chained IS DISTINCT FROM, `FROM (((a)))`, `x::SETOF s.t[]`,
    `(SELECT 1 LIMIT 1) LIMIT ..`, `SELECT lambda 1: 2`, `a.b.c.d.f(1)`;
  - refused here only: `position(a IN b + 1)`, `a!!!`, `~~~~a`, `@a`, `f(VARIADIC ..)`, `substring(a FROM 1)`,
    `OVERLAY(..)`, `x::interval(3)`, `NATIONAL CHARACTER 'b'`, `nchar(3) 'c'`, `time(3) '10:00'`, `e'\''`;
  - other error texts: `FROM a.b.c.d`, `a.b.c.f(1)`, a CTE before SHOW or DESCRIBE, WITHIN GROUP with an unknown
    aggregate, `e'\u0000'`; chained LIKE and GLOB give other trees;
  - `((a JOIN b))` in FROM takes time that grows with the square of its depth.
- Board not synced.

## 2026-12-22: E05: all other statements (cloud session)

- E05.16-E05.21: the statement classes, parse infos, constraints, columns and macros under `source/parser/`, with
  toString and copy. E05.24, E05.35-E05.45: their transformers, so every statement of the grammar now gives a tree.
  `check_transformer.loup`: 694 rules covered, none left without code or a reason.
- Oracle for statements that are no queries, as the CLI prints no trees of them: after `PRAGMA enable_verification` it
  parses the text of a copy of each statement again, and a debugger's breakpoint at `Parser::ParseQuery` reads that
  text. `tests/harness/statement_corpus.loup` compares ours with a file of such texts. Results over the `.test` files:
  - INSERT, UPDATE, DELETE, MERGE, TRUNCATE and WITH: 26,006 agree, 8 differed (PIVOT without values; compared before
    that was ported);
  - utility statements: 5,794 agree, 1 differed (the order in POSITION, since fixed);
  - CREATE and ALTER: 6,331 agree, 2 differ. In one the reference cannot print the statement either ("FIXME: column
    definition to string"), the other is a PIVOT without values, for which the reference records no text.
- PIVOT without values becomes a MultiStatement of CREATE TYPE statements and the query. Nothing of the reference shows
  that text, so it follows the source only.
- SELECT corpus again: 36,058 of 36,060 with locations; depth 181 of 197, as before.
- Unit test `tests/unit/parser/statements_test.lpscr`: 221 texts and 107 errors of the reference.
- Memory: no CREATE or ALTER of the probes leaves an object behind; a PIVOT without values leaves one per column
  (not explained). Statements that end in an error were not looked into.
- More differences between the grammars, for E05.50:
  - refused here only: `ON COMMIT .. AS SELECT`, `WITH (a = 1 + 2)`, `ALTER .. TYPE VARCHAR COLLATE x`, `f := 3` in
    PRAGMA, `CALL f(DISTINCT a)`, `CALL f(1 ORDER BY a)`, `COPY .. TO foo.csv`, `DROP MACRO TABLE a.b`,
    `SET SCHEMA 'x'`;
  - accepted here only: `CREATE TEMP SCHEMA`, `CREATE OR REPLACE INDEX`, `CREATE TEMP INDEX`, `ENUM (1)`,
    `ALTER TABLE t SET NOT NULL`, `ALTER .. a.b DROP DEFAULT`, `ALTER DATABASE`, `EXECUTE p()`,
    `EXPLAIN ANALYZE (FORMAT json)`, `DROP TEMP SECRET`, and `?` in views, macros, defaults and checks;
  - another error text: OR REPLACE with IF NOT EXISTS, `START 'a'`, mixed table and scalar macros.
- The interpreter's append rewrite breaks some programs: switched off in `tools/env.sh`, see `docs/conventions.md`. Not
  filed with Loup. Board not synced.

## 2026-12-22: E05.46, E05.47: ParseQuery, the scanner and the list parsers (cloud session)

- `source/parser/scanner.loup` is upstream's scan.l by hand: the tokens, their errors and positions (in characters, as
  upstream counts them, though it reads them as bytes). The PEG matcher now gets these tokens; the PEG tokenizer stays
  for autocomplete. `source/parser/parser.loup`: ParseQuery with the split-and-retry path, statement texts, and the
  list parsers. Tokenize and TokenizeError are in scanner.loup, KeywordList in keyword_helper.loup.
- Upstream quirk kept: after a syntax error each statement is trimmed and parsed again, and the trim drops trailing
  bytes beyond ASCII, so in the CLI `é;` is no error and `SELECT é é é;` is "SELECT clause without selection list".
- Checks: `duckdb.tokenize` of the v1.5.6 Python wheel agrees on 30,000 texts; the 38,746 statements of the `.test`
  files give the error and position of `json_serialize_sql` but for 51 (`statement_corpus.loup errors FILE`, new).
  Of statements changed at random 95.7% agree; the rest is E05.48-E05.50.
- Trees as before: SELECT 36,058 of 36,060, CREATE and ALTER 6,331 of 6,333.

## 2026-12-22: E05.48, E05.50: the grammar of the default parser as recorded patches (cloud session)

- `source/parser/peg/grammar/patches/default_parser.gram` replaces and adds rules where upstream's PEG grammar and its
  default parser differ; its header explains the notation (variants `Name1`, `!X`, `'NOT LA'`, `'NO TOKEN'`,
  `'RAISE …'`). The files in `statements/` stay upstream's. The autocomplete extension is to read those alone.
- A syntax error now has the text and the place of the default parser: the furthest token the patched grammar reaches.
  Without a parser extension a query is not parsed again statement by statement (`ParserOptions.hasParserExtensions`).
- Errors of the grammar's actions have the place of `errposition`, in characters (`refusal` in `peg_transformer.loup`).
- `enum_util.loup` names the candidates for an unknown name (parts of E02.12: `similarityRating`, `topNJaroWinkler`).
- `check_transformer.loup` now follows the patched grammar from `Statement`: 753 rules covered, 0 without code.
- Checks against the reference: 38,163 statements of the suite changed at random, all with the same error and place
  (1,631 differed before); 36,060 SELECT texts, all trees and locations equal; CREATE and ALTER 6,331 of 6,333.

## 2026-12-22: E05.49: the errors of the transformer and the grammar's actions (cloud session)

- `tests/unit/parser/upstream_errors.tsv`: 411 statements for the errors that `src/parser/transform` and the actions
  of the default parser's grammar raise, with the place in upstream that raises each, and the reference's message and
  position. All agree. Four more differ only because `json_serialize_sql` cannot write their tree (`int[0]`,
  `map(int)`, `map(int, int, int)`, PIVOT `IN (*)`); they are left out.
- The checks that the default parser makes in its grammar's actions, before it reads the rest of the text, are in
  `source/parser/peg/grammar_actions.loup`; the others are in the transformers.
- A second corpus: 4,422 statements generated from the default grammar itself, so that each rule and alternative
  occurs, also those that no test of the suite uses. 440 differed at first, now 2 (again the serializer: PIVOT
  `IN (DEFAULT, ..)`). Most were gaps of the patched grammar, so this belongs to E05.50 too.
- Again: 38,163 changed statements with equal errors; 36,060 SELECT trees with equal locations; CREATE and ALTER
  6,331 of 6,333; `check_transformer.loup` 782 rules, 0 problems.
- Known limit: an error of a grammar action gives way to a syntax error later in the same statement (except those
  that the grammar raises itself). The default parser reports whichever it reaches first. No statement of the corpora
  shows it.
- Memory: the leaks of minus signs, ATTACH options and PIVOT columns are gone. Left for E05.59: one object per PIVOT
  column without values, and 2 to 18 objects for each statement that ends in an error.

## 2026-12-22: E05.52, E05.53: extension hooks, libpg_query dropped (cloud session)

- `ParserOptions.extensions` holds the parsers of extensions: `parseStatement` gets each statement that our parser
  refuses, `parseInstead` the whole query when `allow_parser_override_extension` is fallback or strict.
  `ExtensionStatement` keeps what the extension read. `parser_extension_test.lpscr` runs the parser half of upstream's
  demo extension on the statements of its tests. Still to come: `plan_function` with the table functions (E09), the
  setting and the registration (E20), so `loadable_parser_override.test` itself has to wait.
- E05.53 is recorded under D3 in `specs/compatibility-target.md`.
## 2026-12-22: E05.51: autocomplete without the catalog (cloud session)

- `sqlAutoComplete` and `checkPegParser` (`source/extension/autocomplete/`) answer as the reference does: the 8,534
  answers for whole and cut statements of the suite are all equal, names, order, scores and error texts.
  They use upstream's grammar as it is; the parser uses it with our patches. `loadUpstreamMatcher` gives the former,
  and `tokenShape` and the variant choices follow upstream there too (`1abc`, `t.e`).
- An `AutoCompleteSource` gives the names. Still to come: one that reads the catalog (E06), the settings (E20) and the
  file system (E01), and the table functions `sql_auto_complete` and `check_peg_parser` (E09).
  `enable_peg_parser()` and `disable_peg_parser()` will do nothing: we have one parser.
- `tests/harness/autocomplete_corpus.loup` compares a file of the reference's answers.

## 2026-12-22: E05.58: the parser's speed (cloud session)

- Time to read a text to statements, as a multiple of the reference's (`extract_statements`), start-up not counted; the
  range of several runs on a shared machine, where the same program varies by up to a half:

  | texts | before | now |
  |---|---|---|
  | 22 TPC-H queries | 123x | 7x |
  | 99 TPC-DS queries | 97x | 8-9x |
  | the giant query | 167x | 7-14x |
  | VALUES, 10,000 rows | 86x | 7-9x |
  | `SELECT 1` | 162x | 8-11x |

- A program reads its first statement after 4 ms, before it was 48: `tools/codegen/compile_grammar.loup` compiles the
  patched grammar to `source/parser/peg/compiled_grammar.loup`. Run it after `inline_grammar.loup` and
  `peg_rules.loup`; a unit test fails when it is stale. Autocomplete still compiles upstream's grammar when it is used.
- What else did it: a token is a number for its kind, and a table says which matchers can start with it, and with the
  token after it; the levels of an expression are passed over at once and leave the tree when they hold no operator;
  tree nodes are two numbers; the matcher reads the scanner's tokens in place. The results are the same: all corpora
  agree as before.
- The statements generated from the grammar (E05.49) found two readers of the tree that the change broke, `IN ARRAY
  (SELECT ..)` and the header of PIVOT, which no unit test did; `transformer_test.lpscr` has them now.
- The target of 2x is not reached. For long texts more than half of the time is now the making of the tree's objects:
  allocation, reference counts and list growth in the Loup runtime, spread over many places. Next gains are fewer
  objects for each constant (`Value`, its type, the lists they hold) or a faster allocator.

## 2026-12-22: E05.59: the parser leaves nothing behind (cloud session)

- Reading each of 89,881 statements (the suite's, changed ones that fail, those generated from the grammar) leaves no
  object, string, list or tuple; before, half of them did. Peak memory is the same after 10 and after 100 passes over
  998 of them, picked evenly (7.7 MB), and after 1, 10 and 50 passes over 2,000 (35 MB; before 35, 38 and 70 at 100).
- Counted with a private copy of the toolchain whose exit report also counts strings, lists and tuples;
  `tools/leakcheck` (E35.22) does not exist yet, so nothing in the repository repeats this measurement.
- The compiler decides by the bare name of a method whether the string that it returns is freed: five `toString`
  methods that only threw spoiled others. That rule and the other patterns are in `docs/conventions.md`. For ask A5's
  follow-up: worth reporting to Loup, not filed, no small repro.
- The comparisons with the reference are as before. They found one error of the rewrite (sets of GROUPING SETS not
  sorted) that no unit test did; `parser_test.lpscr` has it now.

## 2026-12-22: E05.54: a test for each rule of the grammar and the scanner (cloud session)

- `tests/unit/parser/grammar_test.lpscr`: 490 statements with the reference's text of a copy, 368 refused ones with
  message and position, both by `.gram` file, and 168 texts for the rules of `scan.l` with their tokens and errors. It
  fails when a rule that a statement can reach stands in no tree of these rows; 29 rules never stand in one, and the
  test lists them with the reason. `tests/harness/grammar_coverage.loup` finds the rules; `check_transformer.loup` now
  uses it too. There is no CI yet (E00.4), so the unit tests are where this is checked.
- The statements were picked from the suite and from those generated from the grammar, so that each alternative and each
  optional part of a rule occurs as well, as far as the reference has a text or an error for it.
- Comparing the generated statements by their text, not only by their errors, showed what the suite does not:
  `LIMIT ALL` is a NULL constant; `SET TIME ZONE +1.5` has no plus sign; the typed columns of `f() AS t(a INT)` count
  for nothing; `ONLY t` is located at `t`; `$1_0` is `$1`, a parameter number keeps its low 32 bits, and `$ 1` is no
  parameter; control characters are no names. All of them now read as in the reference.
- The ten test files of `tests/unit/parser` pass interpreted and as native programs.

## 2026-12-22: E00.23 to E00.28: the runner is complete and agrees with upstream's (cloud session)

- Test configurations, tags, `sleep`, `unzip`, gzip test files and `<FILE>:` results (E00.23 to E00.25).
- `sqllogictest/logger.loup` (E00.26): the failure reports of `sqllogic_test_logger.cpp`, byte for byte, checked with
  17 files that each fail in one way against what the reference printed (`tests/unit/harness/reports/`), a summary, and
  a JSON record per file. Not done: results of 100 rows or more, which upstream draws as a box (E25).
- `loup run tests/harness/run.loup -- [options] [SPEC]` (E00.27): one native process per file, several at a time, with
  a time limit, a memory cap, shards and `--resume`. The 4,120 files of the default set replay in about 30 s.
- `run.loup --check` (E00.28) compares verdicts and failure reports with upstream's runner: 4,097 files agree, none
  differs, 23 cannot be compared: 21 have concurrent loops, whose recorded outcomes are interleaved (E00.20 needs the
  threads of E01 anyway), one holds values with tabs, and `hive_partition_append.test` never ends in the deterministic
  build, whose fixed seed makes its random file names repeat.
- The recording comes from `loup run tools/record-reference.loup -- outcomes default` (about 40 minutes).

## 2026-12-22: E00.4, E00.21, E00.30: one command, requirements, the first scoreboard (cloud session)

- `loup run tools/ci.loup --` (E00.4): build, generated modules, unit tests, and the suite with this project's engine
  against the last scoreboard; about 4 minutes, exit status 1 on any regression. CI proper has to call it.
- `tests/harness/backend/engine.loup`: the runner's engine is our own code. So far the parser: a query that does not
  parse gives its error as upstream does, and everything else stops the file with "not implemented: SELECT". The
  binder and what follows plug in there (E24).
- `sqllogictest/require.loup` (E00.21): the answers agree with the reference for all 4,120 files, reasons included.
- `loup run tests/compat/scoreboard.loup --` (E00.30) writes `tests/compat/results.tsv` and a dated board. The first:
  30 of 4,066 files pass (0.7 %), 24 of which run nothing on the reference either. Not done: posting the summary
  to the coordination channel (the lead's).


The 750 `.test_slow` files of upstream with the test runner of 16:55 UTC, two at a time, 300 s and 7 GB of address space
for each: 704 pass (557 on 2026-12-28), 22 are skipped, 24 do not pass:

- eight write ZSTD, which waits for the runtime's encoder (ask A8);
- seven pass when they run alone without the limits (`out_of_core_ie_join`, `test_window_sort`, `test_window_distinct`,
  `csv_memory_management`, `csv_write_memory_limit`, `variant/tpch_sf1`, `roaring_bool_various_distributions`), up to 4.4
  times slower than the reference, which uses several threads there;
- three were faults of ours, mended since but not run again yet: samples of more than 46,340 rows ended with "arithmetic
  overflow", `enable_external_file_cache = false` did nothing, and the runner took all memory to match a text of 100 MB
  with a pattern (it uses our RE2 now, not `system.regex`);
- six are left: figures of memory, a block of 8 GB, lists that do not fit into the memory of this machine, the order of
  batches of several threads, a folder that is a link in the reference's checkout, and an extension that we link in.

Statements that change rows took 2 to 4 times the reference's time when measured by themselves (updates, deletes with an
index, ON CONFLICT, MERGE). Since then updates work on arrays of row numbers, the old rows of a DELETE or UPDATE come
from a scan of their vector, and the rows that an UPDATE has seen are in a plain hash set; to be measured with the next
build.

## Next

1. Follow asks A5-A10 (`linkai_bot.py asks`); on a decline, promote that ask's fallbacks (E36.1).
2. E00: runner self-tests with the original sqlite files (E00.29), the scoreboard over the configurations (E00.31),
   the differential harness (E00.9).
3. E01 platform layer and E03 types/vectors (against the A6 adapter), E05 in parallel: what is
   left of it (E05.51, E05.55 to E05.57) needs the runner, functions, settings and the shell.

## 2026-12-22: the platform layer (E01), first half

- Designs: `docs/design/platform.md` (one os seam, lanes chosen through LOUPPATH: `source/platform/host` compiled,
  `source/platform/scripted` for `loup run` and `loup test`), `docs/design/memory.md`, `docs/design/threads.md`.
- E01.1 the seam: `os.memory`, `os.files`, `os.process` for both lanes; Linux error texts, file status, open flags.
  Natively these are Linux x86-64 system calls written in Loup, no libc.
- E01.3 `common/path.loup`; E01.2 `common/file_system.loup` with open flags, file handles, `open_file_info`,
  `multi_file/multi_file_list`; E01.4 and E01.5 `common/local_file_system.loup`: files, locks and who holds them,
  canonical paths, globs that look into directories only as far as asked. Glob results and the messages for a locked
  file (held for writing, held for reading) compared by hand with the reference build; the message that names the user
  who holds the lock could not be, this machine has no login ids.
- `tests/unit/native.loup` (CI step `native`): compiles unit tests natively and counts the objects left. It showed that
  an object built in the argument list of a call leaks when the callee throws (`docs/conventions.md`).
- `run.loup --check` with the outcomes recorded under `force_storage`: 4,097 files as upstream, 0 different, 23 not
  compared. The recording for `peg_parser_strict` is still running.
- E01.9 `platform/allocator.loup` (size classes and pages) and `common/allocator.loup` (`Allocator`, `AllocatedData`);
  E01.11 `platform/thread.loup` over `os.threads` (locks, signals, semaphores, atomic words, threads); E01.12
  `common/cgroups.loup` (natively the same memory limit and processor count as the reference reports on this machine);
  E01.13 `platform/time.loup`, `platform/env.loup`; E01.6 `common/virtual_file_system.loup` and pipes; E01.7
  `common/opener_file_system.loup`. The thread test ran 60 times and the allocator test 20 times natively without a
  wrong count or a leak. These items stay open: their "done when" needs SQL (settings, extensions, compressed files).
- Next: E02 as far as E03 needs it, then E03 types and vectors.

## 2026-12-22: E02 foundations and E03 types, values and vectors (cloud session)

- E02 so far: E02.6, E02.7, E02.10, E02.12 without the JSON maps, E02.24 to E02.26, most of E02.9; the designs of E02.1,
  E02.2 and E02.8 (`docs/design/errors.md`, `ownership.md`, `templates.md`).
- E03.6 to E03.8: `common/types/logical_type.loup`, `max_logical_type.loup`, `function/cast_rules.loup`. All pairs of 61
  types give the reference's common type and implicit cast cost (`tests/unit/types/type_pairs.tsv`).
- E03.10, E03.11: `common/types/value.loup`, checked with 55 values of the reference: type, text, SQL text, hash. Not
  there yet: VARIANT, aggregate states, the text of GEOMETRY, and casts between types other than widening numbers (E18).
- E03.12 to E03.19: 128-bit integers, dates and times, intervals, strings, BIT and BIGNUM on raw memory.
- E03.22 to E03.26, E03.29, E03.30: `vector_buffer.loup`, `vector.loup`, `nested_vector.loup`, `vector_cache.loup`,
  `data_chunk.loup`, `list_segment.loup`, `common/vector_operations/vector_hash.loup`. Every sample value goes through
  every form of a vector, and the hashes of the vectors are the reference's. Open: FSST (E14), serialization (E03.27),
  verification (E03.28), VARIANT (E03.35), TYPE in a vector.
- `tests/unit/native.loup` finds modules next to a test, and its default files include the types, the vectors and the
  grammar. That showed two leaks in the parser (a number literal; an unknown window name), both fixed.
- The interpreter of Loup 1.36.1 loses live objects in one long test:
  `status/loup-asks/A12-interpreter-loses-objects.md` is a draft for the lead. `grammar_test.lpscr` is two files
  because of it.
- `run.loup --check` with the strict PEG parser configuration: 4,096 files as upstream, 1 different (not looked into
  yet), 23 not compared; with forced storage 4,097 as upstream, none different.
- E02.19 to E02.21, E02.23: the binary format (`common/serializer/`), blobs, FLOAT and all types' information in
  `storage/serialization/`, memory streams, files through a buffer, `common/file_buffer.loup`; design in
  `docs/design/serialization.md`. E03.27: `storage/serialization/serialize_vector.loup`. Entries of the reference's WAL
  are read and written again with the same bytes (`tests/unit/types/wal_chunks.tsv`).
- E03.28: `common/types/verify_vector.loup`; the table function `test_vector_types` waits for E19.
- E03.20: `common/types/cast_helpers.loup` writes numbers, dates and times to memory; checked with 92 values of the
  reference. E03.9: `common/types/type_map.loup`; `ConflictInfo` waits for the indexes (E16).
- E03.31 to E03.33: `common/types/geometry.loup` (WKT, WKB, extents, the spatial extension's older form) and
  `geometry_vector.loup` (shredding), numbers of texts through `lib/fast_float/from_chars.loup`. Checked with the texts
  of upstream's geometry tests: `tests/unit/types/geometry_text.tsv`, `geometry_wkb.tsv`. The reference cuts a character
  outside ASCII in the message "Expected '(' but got '...'"; ours shows all of it, because a Loup string is UTF-8.
- E03.34: `common/types/geometry_crs.loup` reads coordinate systems (PROJJSON, AUTH:CODE, WKT2:2019), checked with
  `geometry_crs.tsv` from the reference. Open: finding them in the catalog (`TryIdentify`, `TryConvert`: E06).
- E03.35: VARIANT in `common/types/variant/` (rows, vectors, trees of values), its values in `common/types/value.loup`,
  VARIANT to JSON in `function/cast/variant/to_json.loup`. A column of 46 rows from the reference's WAL reads, shows
  and writes as there (`variant.tsv`). Open: the casts of vectors (E18).

## 2026-12-22: vector operations (E04.1 to E04.7)

- The kernels and executors in `common/vector_operations`: `unary_executor`, `binary_executor`, `ternary_executor`,
  `generic_executor` (also for the functions with six and seven arguments) and `aggregate_executor`. The scheme is in
  the header of `unary_executor.loup`, the measurements in `docs/design/templates.md`.
- E04.6, E04.7: `comparison_operators`, `is_distinct_from`, `boolean_operators`, `null_operations`, and
  `execution/expression_executor/execute_comparison.loup`. 36 types compared with the reference under all eight
  operators (`tests/unit/vector_operations/comparisons.tsv`), with the order in which nested comparisons select rows.
- E04.1 is not at its goal: the checked addition of INTEGER takes 1.7 ns a row at best, the reference 0.68; the goal is
  twice that. E04.15 writes that loop. The upstream tests the other items name need functions and a planner.
- The larger tests (`all_comparisons.lpscr`, `all_executors.lpscr`) run natively only.
- E04.8: `vector_hash.loup` chooses its loop once a vector; 10,000 hashes of each of 21 types are those of the reference
  (`hashes.tsv`, `all_hashes.lpscr`), also through dictionaries, constants and selections.
- Of upstream's statement classes only `relation_statement` is left; it goes with the Relation API.
- E04.9: copies of every type, form and offset (`tests/unit/types/all_copies.lpscr`), sequences with a selection. The
  entry points for casts come with the cast functions (E18).
- E04.10: `common/operator/numeric_cast.loup`: every number type to every other (`numeric_casts.tsv`, values and error
  texts); `general_cast.loup` and `function/cast/default_casts.loup` have what a cast reports.
- The text of FLOAT and DOUBLE is fmt's own algorithm now (`lib/fmt/grisu.loup`): it prints 50331648 where the shortest
  FLOAT is 50331650. 400,000 texts agree with the reference (`all_real_texts.lpscr`).
- E04.11: `common/operator/text_cast.loup`, with `integer_cast_operator.loup` and `lib/fast_float`: texts to booleans
  and numbers, strict or not (`text_casts.tsv`; 40,000 random texts were compared once more). Upstream's oddities with
  underscores and with 19 decimals are the same.
- E04.12: `common/operator/decimal_cast.loup`: to, from and between DECIMALs, and from texts (`decimal_casts.tsv`;
  176,000 random casts were compared once more). `fixedText` of `double_text.loup` is fmt's "%f".
- E04.13: `common/operator/temporal_cast.loup` (texts to dates, times and INTERVAL, and between dates, times and
  timestamps) and `binary_cast.loup` (BLOB, BIT, UUID, GEOMETRY, pointers); `other_casts.tsv`, some 970,000 random casts
  once more. Where ICU does the cast in the reference (zones with names, far years in TIMESTAMPTZ) nothing is compared:
  that is for E31. CastFromType waits for LogicalType::Deserialize.
- E04.14: `common/operator/string_cast.loup`: numbers, DECIMALs, dates, times and INTERVAL to VARCHAR, on the writers of
  `cast_helpers.loup`. All tests of casts read their results through it.
- E04.15: `common/operator/numeric_arithmetic.loup` (+ - * / % of numbers and DECIMALs, negation, absolute value) and
  `temporal_arithmetic.loup` (dates, times, INTERVALs), `interpolate.loup` for the quantiles. The loops of INTEGER,
  BIGINT and DOUBLE are in `os.loops`, natively with `Volatile` accesses and one check at the end; a vector with an
  overflow goes row by row for the message. `integer_access.loup` has the loads by size that several kernels share.
- E04.16, and the layout of E04.17: `common/types/row/tuple_data_layout.loup`, whose header says how rows are kept
  (bytes in pinned blocks, plain addresses, moved when a heap block comes back elsewhere),
  `common/sorting/sort_key.loup` (the shapes), `execution/operator/aggregate/aggregate_object.loup` (sizes only).
- E13.1, E13.6 to E13.8: blocks of memory (docs/design/memory.md, "Blocks"): `storage/buffer/block_handle.loup`
  (handles, pins, the interfaces of the two managers), `buffer_pool.loup` (counts and eviction queues) and
  `standard_buffer_manager.loup`. Upstream's own C++ tests of them are ported. They wait for a database: the settings,
  the object cache, and the readers of files (E13.3 on).
- E13.10 and E13.12: `storage/temporary_file_manager.loup`: blocks of the usual size share files, others have one each;
  nothing is compressed until there is zstd (E29.16).
- E04.17 to E04.21: `common/types/row/tuple_data_*.loup`: the states, the allocator (row and heap blocks, pins, heap
  pointers that move), scatter and gather of every type, the collection and its iterator. `tests/unit/row/rows.tsv` has
  rows and heaps of the reference library, byte for byte (1,500 random chunks were compared once more). Where it writes
  bits it never set, these are zeros here. Large collections are destroyed by one thread until there are tasks (E09).
- E04.22: `common/row_operations/row_matcher.loup` (what matches, and in which order, is that of the reference library,
  `matches.tsv`; 1,500 larger random cases were compared once more) and `row_aggregate.loup`; the callbacks for states
  are `StateFunctions` of `aggregate_object.loup`. Filters of aggregates come with E10.
- E04.23: `common/types/row/block_iterator.loup`: a place among rows is one integer; `RowPlaces` says where the row is.
- E04.24: `common/types/row/partitioned_tuple_data.loup` and `common/radix_partitioning.loup`.
- E04.25 to E04.27: `common/types/column/`: the collection, its segments, allocator, iterators and consumer, the
  partitioned one, and `common/types/batched_data_collection.loup`. Memory use and serialized bytes of random
  collections are those of the reference library (`tests/unit/column/columns.tsv`; 718 larger cases were compared
  once more). The Hive partitions come with E21, the constructors that take a ClientContext with E09.
- E04.30 to E04.32: `lib/pdqsort`, `lib/vergesort` and `lib/ska_sort` over `common/sorting/sort_rows.loup`. They leave
  equal keys in the order that upstream does (`tests/unit/sorting/sorts.tsv`; 2,688 cases up to 100,000 keys once more).
- E04.33: `common/sorting/sort_key.loup` and `sort_projection_column.loup`.
- E04.34: `function/scalar/create_sort_key.loup`: keys and back, byte for byte (`tests/unit/sorting/keys.tsv`; 3,000
  random chunks once more). The two SQL functions are registered with E18.
- E32.1, E32.3, E32.5, E32.6: `lib/fmt`: `writer.loup` (one argument), `printf.loup` and `format.loup` (the two kinds of
  format strings); `docs/design/number-text.md`. `tests/unit/numfmt/formats.tsv` has formats of the reference, errors
  included; 200,000 more had no differences. The SQL functions (E32.7) come with E18.
- E02.11: `common/format.loup`: the texts of errors from a format and values. A value of the wrong type gives upstream's
  INTERNAL error, as for `USING COMPRESSION auto`.
- E02.15 to E02.18: `common/engine_enums.loup` has the enums that `common/enum_util.loup` does not, generated by the same
  tool: all 239 with the reference's names and numbers. `common/enums/`: names of operators, statements, relations,
  catalog entries, compressions, optimizers, metrics and HTTP codes, negated and flipped comparisons, inverse joins
  (`tests/unit/common/enum_names.tsv`). `StatementProperties` comes with the catalog (E06).
- E02.14: `common/bind_helpers.loup`, `common/printer.loup`, `common/unicode_bar.loup`, `replaceTypes` of
  `common/types/logical_type.loup` (TypeVisitor). ExtraOperatorInfo comes with the planner (E07), the primitive
  dictionary with the Parquet writer (E23).
- E02.31 to E02.33: `common/render_tree.loup` and `common/tree_renderer/`: a plan as boxes, JSON, HTML, Graphviz, YAML
  and Mermaid. 60,000 random trees give the reference's bytes (`tests/unit/common/render_trees.tsv` has 62). Operators
  and profiler nodes become `RenderItem`s with E07 and E09.
- E02.34, E02.35: `common/box_renderer.loup` and `box_renderer_values.loup`: results as boxes with nested values over
  several lines. 3,000 random results (and 500 with up to thousands of rows) with random settings are the reference's,
  with every name, type, value, NULL and quoted text marked. Values become text one by one until the casts of vectors
  are there (E18).
- E02.36: `common/progress_bar/`, `common/profiler.loup`, `execution/progress_data.loup`: the bar, the texts of the
  times and the Kalman filter give the reference's lines and estimates (to the last bit) for 3,000 made-up queries.
  The executor of E09 has to be a `ProgressSource`; the settings that switch the bar on come with ClientConfig (E09).

## 2026-12-22: Unicode (E30)

- E30.1 to E30.6: `source/lib/unicode/`: `unicode_data.loup` (generated by `tools/codegen/unicode_data.loup`),
  `properties.loup` (categories, widths, the other case), `utf8.loup` (valid or not and where, repair, code points),
  `normalize.loup` (NFC, text without accents) and `grapheme.loup`. The fields nobody in DuckDB reads (bidi classes,
  compatibility decompositions, case folding, titles) are left out. The SQL functions come with E18.
- E30.7: every code point has the reference's category, combining class, width, classes, cases, NFC and bare letter
  (`tests/unit/lib/unicode_blocks.tsv`), and 60,000 random texts its NFC, clusters and widths; as many byte strings its
  mistakes and repairs. Open: Unicode's own NormalizationTest.txt and GraphemeBreakTest.txt (unicode.org cannot be
  reached from the cloud session). Unlike E30.4's text says, `upper('ß')` is `ẞ`, as in the reference.
- Three unit tests had failed since E02.31: two met loup#2607 (ask A13, a draft for the lead), one a list constant that
  the interpreter fills too early (`docs/conventions.md`). All three pass again.

## 2026-12-22: The catalog (E06)

- E06.1 to E06.3, E06.14, E06.15: `source/catalog/catalog_entry.loup` (entries, `CatalogTransaction` and the base
  classes that the layers below the catalog need), `catalog_set.loup` (versions; its header has the design: who holds
  whom, locks, undo), `dependency_list.loup`, `dependency.loup`, `dependency_manager.loup`,
  `catalog_entry/dependency/dependency_entry.loup`, `default/default_generator.loup`, `source/common/constants.loup`.
- `tests/unit/catalog/catalog_replays.tsv`: made-up transactions of up to three connections that create, drop, rename,
  comment on and own entries that depend on each other, with what the reference did (results, errors, what each one
  sees). 19,656 longer ones gave the same results natively, and every version was freed. The transaction manager is
  the test's own until E15; upstream recurses without end on some cycles of dependencies that SQL cannot make, those
  are left out. The sweeps of test/sql/catalog wait for the engine.
- E06.4 to E06.7, E00.40: `catalog_search_path.loup` (the path itself; what asks a context is in `catalog.loup`),
  `entry_lookup_info.loup` with the errors of `CatalogException`, `catalog.loup` (every lookup by name, the suggestions,
  `CatalogEntryRetriever`), `duck_catalog.loup`, `catalog_entry/duck_schema_entry.loup` (all but the CREATE functions,
  which come with their entries), `default/default_schemas.loup`. `source/main/extension/extension_entries.loup` is
  generated by `tools/codegen/extension_entries.loup` from upstream's header (E24.28 is left with the static loader);
  `extension_alias.loup` and the part of `extension_helper.loup` that finds extensions and words the hints.
- `ClientContextBase` now has what lookups ask of a session: databases, default database, search path, a transaction for
  a catalog, settings, and loading an extension. The real context (E09, E24) has to override these.
- `tests/unit/catalog/catalog_lookup_test.lpscr`: made-up databases, schemas, entries, default tables, search paths and
  retrievers, with what the reference answered (entry, or error with its extra info). 4,218 longer ones gave the same
  natively without leaks. Not tried: autoloading (E24.30).
- E06.8, E06.10 to E06.13, E06.16 to E06.18, as far as they need no binder and no storage: in `catalog_entry/` the
  tables (`table_catalog_entry.loup`, still abstract: DuckTableEntry is E06.9), views, sequences, types, macros,
  coordinate systems, and the base classes of functions and indexes; `column_dependency_manager.loup`;
  `duck_table_fields.loup` (ALTER TABLE for fields inside a struct, up to the call of `remap_struct`);
  `source/common/index_map.loup` (upstream's hash sets of column numbers, in their order). The CREATE functions of
  `duck_schema_entry.loup` for sequences, types, views, macros and coordinate systems.
- In `default/` the generators of the schemas, views, macros, types and coordinate systems that are always there. Their
  definitions are in `default_entries.loup`, which `tools/codegen/default_entries.loup` writes from upstream's sources.
  A session should override `ClientContextBase.parserMatcher` with the grammar it has: without that every default entry
  loads it anew.
- Open there: function entries with function sets, collations (E18), the entries of tables and indexes with their
  storage and foreign keys (E06.9, E06.12: E13, E17), the parameters of the built-in types (`TryDefaultBind`: casts of
  values, E18), binding a view (`ClientContextBase.bindView`, E07), sequences in the write-ahead log (E15).
- Tests, all against the reference: `catalog_entry_test` (4,411 longer runs natively, no differences),
  `column_dependency_test` (3,600 tables), `table_fields_test` (3,000 changes), `default_entries_test` (all 250).
  `tests/harness/bound_types.loup` stands in for the binder where a test needs the types of a CREATE statement.

## 2026-12-23: The planner's trees (E07.1, E07.5) (cloud session)

- `docs/design/planner.md`: how trees are held, walked and rewritten. Children go by number, functions that rewrite
  return what belongs in a node's place, walks take a small object instead of a closure.
- `source/planner/expression.loup` and `source/planner/expression/`: every bound class except functions, aggregates,
  windows (E07.6, they need E18) and subqueries (they need the binder). Casts are there with `addCastToType`,
  `castIsInvertible` and `expressionReturnType`; `source/function/cast/cast_function_set.loup` stands in for the
  casts themselves until E18.8.
- `serialize_expression.loup`, `deserialize_expression.loup` and `expression_iterator.loup`.
- Checked against made-up trees that the reference serialized: 4,000 trees (bytes, text, name, hash, ten flags,
  equality both ways) and 6,000 casts, 0 differ; 400 and 651 of them are in the repository. The reference's hash of a
  NULL is 0 outside of vectors, so `Value` has `hash()` and `hashInVector()`.
- Open: `bound_subquery_expression`, `expression_nullability.cpp`.

## 2026-12-23: Logical operators (E07.7, E07.8) (cloud session)

- `source/planner/logical_operator.loup`, `logical_operator_visitor.loup`, `logical_operator_deep_copy.loup` and
  `source/planner/operator/`: every operator of E07.8 except LogicalGet, which needs table functions and filters. With
  them `bound_result_modifier.loup`, `joinside.loup`, `correlated_columns.loup`, `expression_map.loup`,
  `table_index_generator.loup`, `tableref/bound_pivotref.loup`, and the serializers
  `serialize_logical_operator.loup` and `deserialize_logical_operator.loup`.
- Checked against made-up plans that the reference serialized: 7,501 plans (bytes, column bindings, types, table
  numbers, expressions, the text of EXPLAIN, estimates, deep copies, what a visitor that moves columns leaves), 0
  differ, no leaks natively; a part of them is in `tests/unit/planner/logical_plans.tsv`.
- Open: LogicalGet; statistics in operators and filters that joins push into scans (E08); CreateJoin with the binder
  (E07.25); the join side of a subquery (E07.31).

## 2026-12-23: Operators of statements, infos in bytes (E07.9, E02.22, E06.20, E06.17) (cloud session)

- `source/planner/operator/logical_{insert,delete,update,merge_into,simple,set,reset,explain,create,create_table,
  create_index,vacuum,copy_database}.loup`, `bound_constraint.loup`, `constraints/`, `parsed_data/` and
  `plan_context.loup`: what reading a plan needs of the session. The binder will override its two methods (E07.39).
- `source/storage/serialization/{serialize,deserialize}_{create,parse}_info.loup`: all infos of statements and of
  catalog entries. Of 8,842 statements only those differ whose text the reference cannot write itself (it follows a
  null pointer).
- `source/catalog/default/bind_default_types.loup`: DECIMAL(4, 1), STRUCT(a DATE) and the like without a connection.
- Checked against the reference: 6,000 plans of queries and 6,000 of statements, which it read back itself; 0 differ,
  no leaks natively. Statements that fail leave a few objects behind (6 of the 8,842).
- Open in E07.9: PRAGMA, PREPARE, EXECUTE, CREATE SECRET, COPY TO, EXPORT (they need functions), the operators of
  extensions, `RewriteInPlaceUpdates`, `BindExtraColumns` and the table of VACUUM (the binder).

## 2026-12-23: Scalar functions and how a call finds its overload (E18.1, E18.2, E18.3) (cloud session)

- `docs/design/functions.md`: what stands for upstream's pointers to functions (`ScalarBody`, `ScalarBinding`), how a
  call is bound, where a function goes.
- `source/function/{function,scalar_function,function_set,function_binder}.loup`,
  `source/execution/expression_executor_state.loup`, `source/planner/expression/bound_function_expression.loup`, and
  the catalog entries and infos of scalar functions and collations. `CollationBinding::PushCollation` is part of the
  function binder.
- The first functions: the `length` family, `substring`, `substring_grapheme`, `list_extract`, `abs`.
- Checked against the reference: 80,000 made-up calls of made-up overloads (choice, errors, casts, template types,
  collations), 0 differ; 1,720 runs of the functions, 0 differ; no leaks natively.
- `VARIANT(…)` and `GEOMETRY(a, b)` parse now: upstream's PEG grammar refuses them, its default parser does not.
- Open: aggregates (E19) and table functions (E20) in the function binder, bind functions that need the binder
  (E07.3), statistics (E08), the settings `old_implicit_casting` and `default_collation` (the session has fixed values
  for them), registration in the system catalog (E18.4).

## 2026-12-23: Functions in the catalog and in plans (E18.2, E18.4, E18.5, E07.15) (cloud session)

- `source/function/function_serialization.loup`: calls in serialized expressions. 2,301 calls that the reference wrote
  read back to the same text and the same bytes.
- `tools/codegen/function_lists.loup` writes the lists of the 520 functions and aliases;
  `source/function/{function_list,built_in_functions}.loup` and `source/extension/core_functions/function_list.loup`
  register those that are ported. `tests/unit/function/function_entries.tsv` has every entry of the reference with its
  descriptions and overloads: the test compares each function that gets registered with it.
- The cost of an implicit cast for all pairs of 81 types equals the reference
  (`tests/unit/planner/cast_cost_test.lpscr`).
- `source/main/config.loup` has `parseLogicalType` only.
- Open: aggregates in the lists (E19), collations in the catalog (they wait for `lower`, `strip_accents`,
  `nfc_normalize`), registration when a database opens (E13).

## 2026-12-23: The design of the binder, and how names find columns (E07.2, E07.4) (cloud session)

- `docs/design/binder.md`: the modules (`BinderBase` and functions, since imports may not go in a circle), who holds
  whom, how expressions are replaced, errors, order, limits.
- `source/planner/{binding_alias,bind_result,table_binding,bind_context}.loup`, `source/common/column_index.loup`,
  `setChildList` of the parsed expressions.
- Checked against the reference: 20,000 bind contexts with 162,877 answers (names, errors, candidates, `*`, USING,
  positions), 0 differ, no leaks natively.
- Open in E07.4: the binding of a CTE that is bound late (E07.32); generated columns are tested with whole queries.

## 2026-12-23: The core of the binder, and binding expressions (E07.3, E07.11, E07.13) (cloud session)

- `source/planner/{binder_base,binder,expression_binder,bound_parameter_map,bind_macro_function}.loup`, the functions of
  `source/planner/binder/expression/`, the binders of WHERE, of constants and of TRY in
  `source/planner/expression_binder/`, and types as they were written (`source/planner/binder/bind_logical_type.loup`).
- Checked against the reference: 20,000 random expressions with macros, typed macros, parameters, collations, casts,
  function chains and correlated columns, through five kinds of binder. What still differs are NULLs
  that a cast to ENUM or to a list gives in `TRY_CAST` (E18.8); no leaks natively but for a rare one of 23 objects.
- XML and HTML: the Loup runtime has `data.xml`, DuckDB has no XML; see `specs/loup-runtime.md`.
- Open: `planner.loup` (CreatePlan, PrepareSQLStatement), the binders of select lists (E07.12, E07.16), queries,
  tables, statements, the binders of CHECK, ALTER, INSERT, UPDATE, RETURNING and indexes, bind functions of
  extensions' types.

## 2026-12-23: Binding and planning SELECT (E07.11, E07.12, E07.16, E07.18, E07.27, E07.28) (cloud session)

- `source/planner/binder/query_node/`, `source/planner/binder/tableref/` (nothing, VALUES, subqueries), the binders of
  the clauses in `source/planner/expression_binder/`, `source/planner/query_node/bound_select_node.loup`, stars
  (`bind_star_expression.loup`), hashes of parsed expressions and `source/parser/parsed_expression_map.loup` (E03.12).
- `source/lib/re2/re2.loup`: an adapter around `system.regex` for `COLUMNS('pattern')`, until RE2 is ported (E28).
- Checked against the reference: 24,000 random queries, names, types, serialized plans and errors. 70 differ, all for
  known reasons: calls that would have to run while binding (E10), `||`, `list_filter` and `regexp_full_match` in
  COLUMNS (E18), RE2's own error messages (E28). No leaks natively.
- Open: tables (E07.22); the binders of CHECK, ALTER, UPDATE, relations and indexes (E07.11).

## 2026-12-23: Aggregate functions, binding aggregates and windows (E19.1, E19.4, E07.17) (cloud session)

- `docs/design/aggregates.md`: states as bytes in an arena with the sizes of upstream, a kernel for each function, and
  what upstream's templates became. `source/function/aggregate_function.loup`, `aggregate_state.loup`,
  `source/function/aggregate/` (count, first, last, any_value, min, max, also with a number n) and
  `source/extension/core_functions/aggregate/` (sum, sum_no_overflow, kahan_sum, count_if, string_agg).
- `bind_aggregate_expression.loup`, `bind_window_expression.loup`, `bound_aggregate_expression.loup`,
  `bound_window_expression.loup`; plans with aggregates are read back too (`function_serialization.loup`).
- Tests: `aggregate_function_test.lpscr` runs 480 calls on made-up rows against the results of the reference: by
  group, all in one state, and combined. `select_binder_test.lpscr` has 357 more queries with aggregates and windows;
  7,600 random ones differ only where a function is missing (`list_value`, `+`, `||`) or RE2 words an error.
- Open: aggregates with an order at run time (E19.2), EXPORT_STATE (E19.3), the other aggregates (E19.5 ff.), their
  statistics (E08); RANGE frames with an offset need `+` and `-` (E18).

## 2026-12-23: Subqueries, joins, set operations and CTEs (E07.25, E07.29-E07.33) (cloud session)

- `plan_subquery.loup`, `source/planner/subquery/` (the flattening of dependent joins with its rewriters),
  `source/planner/operator/create_join.loup`, `bind_joinref.loup`, `plan_joinref.loup`, `lateral_binder.loup`,
  `bind_setop_node.loup`, `plan_setop.loup`, `bind_cte_node.loup`, `bind_recursive_cte_node.loup`, and of
  `bind_basetableref.loup` the names of CTEs. The functions `error`, `row` and `struct_pack`.
- `docs/design/binder.md` says how they go together.
- Open: conditions of joins that are true only once they are computed (`ON 1 = 1`) stay in the plan until expressions
  run (E10); decorrelating a table function with an input (E07.22); type pushdown into scans (E07.22).

## 2026-12-23: UNNEST, PIVOT and UNPIVOT (E07.20, E07.26, parts of E18 and E19) (cloud session)

- `bind_unnest_expression.loup`; `bind_pivot.loup`, `bind_unpivot.loup` and `pivot_helpers.loup` in
  `source/planner/binder/tableref/`. `docs/design/binder.md` says what they become.
- Functions they need: `struct_extract`, `struct_extract_at`, `array_extract`, `list_value`, `unpivot_list`, `concat`,
  `||`, `list_concat` and the aggregate `list`, each compared with the reference on made-up rows (385 calls and 512
  calls of aggregates in the unit tests, 0 differ).
- `value_cast.loup` casts single values between dates and times and from text to them.
- Checked against the reference with random queries: names, types, serialized plans and errors are the same, but for
  functions that are not ported and the names that "Did you mean" gives from them.
- Next: base tables, views and table functions (E07.22, E07.23).

## 2026-12-23: Tables, views and table functions (E07.22, E07.23, E20.1-E20.4) (cloud session)

- `bind_basetableref.loup` (tables, views, replacement scans, AT), `bind_table_function.loup`,
  `bind_named_parameters.loup`, `bind_table_macro_node.loup`; `logical_get.loup` with its serialization.
- `docs/design/table_functions.md`: a table function is an object that binds and one that gives rows. `range`,
  `generate_series`, `repeat`, `repeat_row`, `summary`, `unnest`, `query`, `query_table`, `seq_scan` (its binding).
- `table_function_test.lpscr`: 269 calls against the rows of the reference; `select_binder_test.lpscr` has 329 more
  queries and reads each plan back. Every plan of 955 random queries is the reference's, but for known gaps.
- Open: DuckTableEntry with storage (E06.9, E13), filters in scans (E10), statistics (E08).

## 2026-12-23: DESCRIBE, SHOW, SUMMARIZE, PREPARE, EXECUTE and small statements (E07.24, part of E07.3, E07.21, E07.41)

- `bind_showref.loup`, `bind_summarize.loup`, `pragma_queries.loup`, `pragma_table_info.loup` (with `pragma_show`).
  SHOW TABLES and the like bind once the `duckdb_*()` functions are there (E25), SUMMARIZE once its functions are.
- `planner/planner.loup`, `main/prepared_statement_data.loup`, `bind_prepare.loup`, `bind_execute.loup`, and in
  `binder/statement/` EXPLAIN, SET, RESET, CALL, VACUUM, ANALYZE, LOAD, INSTALL, ATTACH, DETACH, UPDATE EXTENSIONS and
  the statements of transactions. `statement_binder_test.lpscr` compares them with the reference's plans.
- Not yet run: the native tests of these. Our largest test programs now meet loup#2607 (ask A13), and need a toolchain
  with its fix, from Loup's main.
- Next: DROP, ALTER, CREATE (E07.38, E07.39, E07.41), then what changes data (E07.35 to E07.37).

## 2026-12-23: DROP, ALTER, CREATE, changes of rows, PRAGMA, COPY and EXPORT (E07.34-E07.41) (cloud session)

- In `source/planner/binder/statement/`: DROP, ALTER, COMMENT ON, CREATE (schemas, tables, views, macros, types,
  sequences, indexes), INSERT with ON CONFLICT, UPDATE, DELETE, MERGE INTO, RETURNING, PRAGMA, COPY, EXPORT and COPY
  FROM DATABASE; the binders of CHECK, ALTER, indexes and UPDATE (E07.11); `statement_preprocessor.loup`.
  `docs/design/binder.md`, "Other statements".
- `statement_binder_test.lpscr` compares 840 lines of statements with the plans of the reference and reads each plan
  back; `statement_preprocessor_test.lpscr` compares what PRAGMAs become. No leaks natively.
- Toolchain: `tools/toolchain-main.txt` names a build of Loup's main with the fix of loup#2607 (ask A13) that
  `tools/env.sh` accepts beside the pinned release.
- Known differences: names that "Did you mean" gives from functions that are not ported, `+`, LIKE and `random()`
  (E18), the ICU overloads of `range`, formats (E21: a file name without a known format asks for `csv`).
- Open: CREATE SECRET and formats that plan themselves (E24), checks against the storage of other tables (E13), the
  statements of extensions and relations (rest of E07.41 and E07.11).
- Next: E07.10 (verification of plans), table filters (E07.42, E07.43), then E08.

## 2026-12-24: The optimizer, execution and aggregates (E07.10, E07.42, E07.43, E08, E09, E10) (cloud session)

- `source/optimizer/`: all passes of upstream but TOP_N_WINDOW_ELIMINATION (E08.38: needs `arg_min`/`arg_max`,
  `array_length`, `expression_nullability.cpp`), REGEX_RANGE and the rule for regular expressions (E28). The tests in
  `tests/unit/optimizer/` compare each pass, alone and together, with the plans of the reference.
- Statistics (`source/storage/statistics/`), table filters (`source/planner/filter/`), arithmetic and string functions.
- `source/execution/` and `source/parallel/`: the expression executor, pipelines, events, tasks, the scheduler, and the
  operators for scans of made-up rows, filters, projections, LIMIT, samples, UNNEST, PIVOT, CTEs (recursive ones with
  UNION and USING KEY too), results kept and streamed. `docs/design/execution.md`.
- E10: hash tables of groups, radix partitions, hash, perfect hash and ungrouped aggregates, grouping sets, DISTINCT,
  `TemporaryMemoryManager` (E13.11). `docs/design/aggregates.md`. Open: aggregates with ORDER BY (E10.9: needs E12)
  and partitioned aggregates (E10.11).
- `queries.tsv` and `aggregate_queries.tsv`: whole queries, with the rows of the reference in its order, run with and
  without the optimizer.
- Several worker threads need a runtime that counts references atomically (ask A14, drafted):
  `pipelines_test` and `queries_threads_test` are not in the native suite until then.
- Open: leaks of the statistics propagator in joins; sessions with settings (E09.29, waits for E24); physical EXPLAIN.

## 2026-12-24: Joins, ORDER BY (E11, E12) (cloud session)

- E11: hash joins (in memory, in parts with the probe side spilled, perfect hash joins, Bloom filters and other filters
  for the scans of the probe side), nested loop, blockwise, positional, cross product, delim joins, EXCEPT, INTERSECT.
  `docs/design/joins.md`. `join_queries.tsv`: 344 queries with the rows of the reference in its order, natively the same
  with and without the optimizer and with every hash table in parts.
- Joins with ranges and ASOF joins (E11.15 to E11.20): merge join, IE join, ASOF join, and the ASOF join as a nested loop
  with `arg_min` (E19.6). 681 queries of the reference.
- E12: `source/common/sort/` (sorted runs, their merger, the sort, the sort strategies), ORDER BY and Top-N, window
  operators with all functions of upstream (E12.10 to E12.20), aggregates with ORDER BY (E10.9). `docs/design/sort.md`.
  `order_queries.tsv`, `window_queries.tsv`, `big_window_queries.tsv`: about 610 queries.
- E08.38: `topn_window_elimination.loup` makes `arg_min` or `arg_max` of `row_number() ... <= n`. 245 plans, each twice.
- Functions on the way: `list_sort` and its kin, `range` and `generate_series` as lists, `create_sort_key`, `epoch` and
  its kin, `to_days` and its kin; casts of BLOB, BIT, UUID and GEOMETRY (`function_queries.tsv`).
- Open: runs that do not fit into memory (E12.9), unit tests of the sort's parts (E12.22),
  partitioned aggregates (E10.11), leaks of the statistics propagator in joins.
- Next: storage (E13).

## 2026-12-24: Storage, first part (E13) (cloud session)

- Files: `block_pointer`, `storage_versions`, `database_header`, `storage_options`, `single_file_block_manager`,
  `partial_block_manager` and `metadata/`. `block_files_test` compares whole files with those of the reference library.
- Columns: `storage/table/column_segment`, `update_segment`, `column_data` and a class for each kind of column (standard,
  validity, row ids, lists, arrays, structs, geometries), with the uncompressed and constant ways to store a segment.
  Not tested yet: that comes with row groups and tables, through SQL. `docs/design/storage.md`.
- `ceil`, `floor`, `trunc` and `round` (E18.21), which `INTERVAL (x) HOUR` needs.
- Next: row groups, tables, transactions, so that CREATE TABLE and INSERT run; then checkpoints and the WAL.

## 2026-12-24: Compression (E14) (cloud session)

- RLE, bitpacking (HUGEINT too), dictionary, FSST, DICT_FSST, ALP, ALPRD, roaring, and reading of Chimp and Patas
  (E14.1 to E14.15, E14.18 to E14.24). `docs/design/compression.md`. Segments are byte for byte those of the reference.
- Upstream's own tests run against the engine: 2189 of 3413 files of test/sql passed before CSV, COPY, the profiler and
  compression were in (873, 1361 and 2101 before that).
- Open: ZSTD (E14.16, E14.17: ask A8).

## 2026-12-24 and 25: Storage, transactions, files and VARIANT (E13, E15-E17, E21-E24) (cloud session)

- The database file, checkpoints, the log, transactions, indexes and MERGE INTO are written, and the engine runs
  upstream's tests through `tests/harness/backend/engine.loup`. The last run over the whole of `test/sql` (before CSV,
  JSON, Parquet and VARIANT): 2,189 of 3,413 files pass.
- CSV reading and writing, COPY, EXPORT and IMPORT, the profiler and system views, JSON (E22), Parquet (E23) and
  VARIANT (E03.35, E13.20, E13.21, E23.32-E23.35) are written. They are checked, and parts have unit tests with values
  of the reference build; upstream's tests for them have **not run yet**, since the native build of the test program
  takes one to two hours.
- The log (E24.21, E24.22, the functions of E18.60 and E20.11 for it): `source/logging/`, `docs/design/logging.md`; all
  places where upstream logs do so. `tests/unit/logging`. Upstream's `test/sql/logging` (E24.23) has not run yet.
- Missing in Parquet: ZSTD and Brotli (asks A3, A8), encrypted files (E33, ask A9), writing batches in order (E21.25).
- Native builds of the whole engine need 7.5 GB and more: never two at once on a machine with 16 GB.

## 2026-12-25: Regular expressions (E28, E18.34, E08.11, E08.18) (cloud session)

- `source/lib/re2/` is all of RE2 that DuckDB needs: parser, simplifier, compiler, DFA, NFA and backtracking. Matches,
  groups, errors and possible ranges are those of the reference for 2,418 pairs of patterns and options, without leaks.
  Left out, since nobody can see it: one-pass programs, Latin-1, sets of patterns, prefix acceleration.
- The `regexp_…` functions, `string_split_regex`, the rule that makes LIKE of patterns, and REGEX_RANGE. Their queries
  with the answers of the reference: `tests/unit/execution/regexp_queries.tsv` (not run natively yet).

## 2026-12-25: Secrets (E24.25, E24.26) (cloud session)

- `source/main/secret/`, CREATE and DROP SECRET, their settings, and duckdb_secrets, which_secret and
  duckdb_secret_types. A secret file has the bytes of the reference's (`tests/unit/main/secret_test.lpscr`).
  Upstream's `test/sql/secrets` has not run yet.
- Natively a list has no `isEmpty()`: the build of the test program stops there. Write `length() == 0`.

## 2026-12-25: gzip files, exported aggregate states, `switch` (E21.28, E02, E19.17) (cloud session)

- `.gz` files are read and written through `source/common/gzip_file_system.loup`: every gzip file of upstream's data is
  read like `gzip -dc` does, and what is written has the bytes of the reference. `.zst` waits for ask A8.
- `EXPORT_STATE`, `combine` and `finalize`: the states are laid out as in the reference, whose answers to 472 queries
  are in `tests/unit/execution/state_queries.tsv` (not run natively yet). `switch` and `uuidv4`; with them no function
  of the list of DuckDB v1.5.6 is missing.

## 2026-12-25: TPC-H extension (E26.1 to E26.6) (cloud session)

- `source/extension/tpch/`: `dbgen` (`call dbgen(sf=…, children=…, step=…)`), `tpch_queries()`, `tpch_answers()` and
  `PRAGMA tpch(n)`. The words, queries and answers are generated by `tools/codegen/tpch_data.loup` from upstream's files.
- All eight tables have the rows of the reference at scale 0.01, and customer, supplier, part, partsupp, orders and
  lineitem at scale 1 too; the parts made by `children` and `step` as well. That was the generator alone: `dbgen`
  through SQL and upstream's `test/sql/tpch` have not run yet.
- `source/main/appender.loup` writes rows into a table without SQL; TPC-DS will use it as well.

## 2026-12-25: TPC-DS extension (E26.7 to E26.19) (cloud session)

- `source/extension/tpcds/`: `dsdgen(sf=…)`, `tpcds_queries()`, `tpcds_answers()` and `PRAGMA tpcds(n)`. Tables,
  distributions, queries and answers are generated by `tools/codegen/tpcds_data.loup` from upstream's files.
- All 24 tables have the rows of the reference at scale 0.01 and 1, again from the generator alone. `dsdgen` through
  SQL and upstream's `test/sql/tpcds` have not run yet.

## 2026-12-25: rows written before the commit, PEG parser extension, whole `test/sql` (E13.27, E35) (cloud session)

- `source/storage/optimistic_data_writer.loup`: full row groups of a transaction are written to the file at once, as
  upstream does; an insert of several threads writes its own row groups before they are merged.
- `source/extension/autocomplete/peg_parser_extension.loup`: `enable_peg_parser()` now really puts upstream's grammar
  before our parser, with its syntax errors.
- The first run of all 3413 files of `test/sql` with a native engine (commit cfbc0d3): 2926 pass, 415 fail, 15 crash, 40
  skipped, 17 with loops our runner cannot run. Most failures of that run that need no new part (ICU, encryption,
  Zstandard, batch index) are fixed since; the next run will tell.

## 2026-12-25: batch inserts, order of row groups, second and third run of `test/sql` (E21.25, E15, E10.11, E24, E35)
## (cloud session)

- `PhysicalBatchInsert` and `PhysicalBatchCopyToFile`: rows keep their order when several threads insert or copy.
- `PhysicalPartitionedAggregate`; `RowGroupReorderer` with the row groups that an OFFSET skips; values of the type TYPE
  in vectors; the ids of deleted rows are in the memory of the buffer manager, where `duckdb_memory()` counts them.
- The run of all of `test/sql` at commit bba4212: 3224 pass, 130 fail, 1 crash, 41 skipped, 17 unsupported. About 60 of
  the failures wait for ICU (E31), Zstandard (ask A8), encryption (E33) and `read_duckdb` (E13.44). The reference's own
  runner passes all of them but `attach/attach_fsspec.test`.

## 2026-12-25: read_duckdb, cache of file contents, bytes of files (E13.44, E13.48, part of E24.15) (cloud session)

- `read_duckdb` and `FROM 'file.db'`: `source/function/table/read_duckdb.loup` scans tables of files that nobody has
  attached, through hidden databases that go when the last reader is done.
- `source/storage/external_file_cache.loup` and `caching_file_system.loup`: what is read ahead of Parquet files stays in
  the memory of the buffer manager for the next query; `duckdb_external_file_cache()` shows it. The caching file system
  for remote files waits for HTTP (E24.27).
- The profiler counts the bytes that queries read from files and write to them (`source/common/byte_counts.loup`).

## 2026-12-25: ICU extension (E31, E18.26, E18.35) (cloud session)

- `source/lib/icu`: time zones, 18 calendars and collations rewritten in Loup, with the data of ICU as tables that
  `tools/codegen/icu_data.loup` makes; `source/extension/icu`: the functions, casts and settings. Dates in 18 calendars
  and the sort keys of 312 collation names were compared with the reference build without a difference.
- Not there: sort orders of scripts named in a locale (`colReorder`, `kr`) for script names.

## 2026-12-25: The command-line shell (E25) (cloud session)

- `source/shell` is the `duckdb` program: options, dot commands, output modes, pager, prompts, highlighting, the line
  editor with search and completion, and the progress bar. Design and known differences: `docs/design/shell.md`.
- `source/platform/host/os/process.lphc` starts commands, holds back interrupts and sets the terminal.
- Tests: `tests/unit/shell`, with lines coloured by the reference build. Upstream's `tools/shell/tests` run with
  `--shell-binary build/duckdb`.

## 2026-12-25: Shell compared with the reference build, faster 128-bit sums (E25, E19) (cloud session)

- TPC-H 1-22 and TPC-DS 1-99 at scale 0.01 and 121 EXPLAIN plans give the same output as the reference shell; so do 994
  CSV, 120 JSON and 366 Parquet files of upstream's `data/`, but for Zstandard, Brotli and encrypted Parquet files.
- `source/main/system_limits.loup`: the memory limit follows control groups and SLURM. Setting defaults follow the build
  options of the reference; `duckdb_extensions()` reads the `.info` files.
- Sums and averages in 128 bits no longer make objects per row. One thread is typically 4 to 6 times slower than the
  reference.

## 2026-12-25: The interface for programs (E24.10, E24.11, E24.33 to E24.36, E24.41) (cloud session)

- `source/main/db_config.loup`: `DuckDB(path, config)` and `DBConfig`, the way for a program to open a database;
  `source/main/connection.loup`: `query`, `queryWith` (values for parameters), `sendQuery` (streams), `prepare`,
  `pendingQuery`, relations, tables, functions of the program.
- `source/main/relation.loup` and `source/main/relation/`: the relation API; `table_appender.loup`: Appender and
  QueryAppender; `pending_query_result.loup`, `client_prepared_statement.loup`: queries that run step by step, prepared
  statements; `source/function/udf_function.loup`: functions and aggregates of the program (a `RowFunction` gets values,
  a `ScalarBody` whole vectors).
- A client runs one query at a time behind a lock, and a result that streams knows its query, as upstream.
- `examples/embedded` and `examples/standalone-window` show it. `duckdb_table_sample` is there (without rows, as
  upstream).
- Tests with values from C++ programs on the reference build: `tests/unit/main/{relation,appender,client_api,udf,
  db_config}_test.lpscr`; `tests/harness/embedded.loup` has what they share.
- The CSV sniffer no longer takes a cast for good that leaves a message; the temporary directory goes when the database
  closes. `test_batch_limit_filters` wants the batch limit, which upstream only takes with several threads (ask A14).
- Not yet: C API and Arrow (E27).

## 2026-12-25: Extensions, states of a client, upstream's API tests (E24.2, .4, .29, .37, .40) (cloud session)

- `source/main/extension/extension_loader.loup`, `extension_manager.loup`, `extension_callback_manager.loup`: a program
  links extensions (classes) to its database, and `LOAD` finds them by name or by the path of a library of that name.
  They add functions, types with parameters, casts, settings, secrets, parsers, planners, optimizers, operators, kinds of
  databases and callbacks. `docs/extending.md` tells how. Not there: catalogs and transactions of an extension's own.
- `tests/harness/extensions/loadable_extension_demo.loup`: upstream's demo extension in Loup, linked to the runner of
  upstream's test files, so that `test/extension/*.test` can use it. The other demo, whose optimizer sends plans over a
  socket, is not ported.
- `source/main/db_instance_cache.loup`: one instance per path (E24.4). `source/main/client_context_state.loup`: states
  registered with a connection hear of queries, transactions and tasks (E24.2). The object cache counts its memory in
  the buffer pool (E13.40, E13.48).
- The C++ tests of `test/api`, `test/logging`, `test/secrets` and some of `test/common` are in `tests/unit/main`,
  `tests/unit/logging`, `tests/unit/storage` and `tests/unit/types`. Not ported, with the reason:
  - need several threads (ask A14): `test_threads.cpp`, `test_partial_executor.cpp`, the interrupt latency of
    `test_api.cpp`, the logger of a thread in `test_logging.cpp`;
  - of Windows or its paths: `test_windows_header_compatibility.cpp`, `test_windows_unicode_path.cpp`;
  - about C++ lifetimes or allocators that Loup does not have: results used after their connection was destroyed,
    `test_custom_allocator.cpp`, `test_block_allocator_tls.cpp`, `test_insertion_order_preserving_map.cpp`;
  - need a repository of native extensions: `test_extension_setting_autoload.cpp`.

## 2026-12-25: Arrow, and extensions loaded one by one (E27.7 to E27.14, E24.29, E24.30 in part) (cloud session)

- `source/common/arrow/`: schemas, arrays and streams as objects, conversion of results (`arrow_appender.loup`), and
  `connection.context.setResultCollector(Some(ArrowCollectors(n)))` for results that are Arrow arrays from the start.
  `source/function/table/arrow.loup`: `arrow_scan`, with projection and filter pushdown to the producer. Extension
  types: UUID, HUGEINT, JSON, BIT, BIGNUM, GEOMETRY, TIME_TZ, BOOL8 and those of a program. `docs/design/arrow.md` tells
  what differs from the C interface.
- Tests: `tests/unit/arrow/` with the schemas and buffers of the reference build. The structs of the C data interface
  come with the C API (E27.15).
- The extensions of the program (json, parquet, icu, tpch, tpcds, autocomplete) can be loaded one by one:
  `database.setLoadsExtensions(false)` before opening, and then `LOAD`. A database opens with all of them unless told
  so. The runner of upstream's tests loads those that `require` names, as upstream's.
- Fixed from upstream's tests: ICU's calendar with negative microseconds, the time zone of each row in `strptime`,
  TIMESTAMPTZ inside of nested values cast to text, columns without a type under the PEG parser.
- A dropped table with a key or a foreign key gives its blocks back: two native leaks (`docs/conventions.md`: a method
  named `add`, and a call's result compared with an object).

## 2026-12-25: a C API is possible, and faster numbers (E27.15, E35) (cloud session)

- E27.15: `docs/design/c-abi.md`. Loup functions can be called from C, and can call C functions; the toolchain cannot
  make the library yet (ask A17, drafted). E27.16 to E27.26 wait for it.
- Profiles of slow queries gave ask A18 (drafted): virtual calls cost one comparison for each class that has the method,
  and `sqrt` works in integers. A backend with a binary search made joins and `GROUP BY` about 30% faster.
- `os.numbers`: square roots and products of 128 bits with one instruction. The text of a DOUBLE or FLOAT is written
  into memory without strings between (`writeReal`); 600,000 texts equal those of the reference. The sort by bytes reads
  its rows without counting references.

## 2026-12-25: queries that check themselves, and the test configurations (E35.1 to E35.5) (cloud session)

- `source/verification`: `PRAGMA enable_verification` runs each statement again as copied, serialized, parsed again,
  prepared, unoptimized, without caching operators and with external operators, and compares the rows. The expressions
  keep what the optimizer said of their values (`verificationStats`), and the executor checks it (`verify_result.loup`).
- `debug_verify_vector` gives each plan a `PhysicalVerifyVector` on top, or changes the vectors of each expression.
  `debug_verify_blocks` counts the blocks after a checkpoint and reads the metadata of unchanged tables again, and of
  single row groups (`verify_metadata.loup`).
- `tests/harness/backend/engine.loup` opens the database as the test configuration says: settings, block size, storage
  version, `initial_db`, `force_restart` (`reload.loup`), and `checkpoint_threshold` 0 as upstream's `unittest` has it.
- `test/sql` (3413 files) natively: 3320 pass; with `enable_verification.json` 3181 pass. What fails is known: ZSTD and
  encryption (asks), a test that needs threads (A14), blocks of dropped tables that a compiler leak keeps, files that
  need more than 60 seconds beside other work, and errors that are fixed in the source since that build.

## 2026-12-26: random tests, the benchmark runner, IMDB (E35.11 to E35.17) (cloud session)

- `tools/difftest` writes random queries (`loup run tools/difftest/difftest.loup -- --reference PROG --out DIR --seed N
  --count N`), runs them with our shell and the reference and shows each difference; `--show SEED` prints a query.
- `tools/fuzz` changes SQL, CSV, JSON, Parquet and database files at random and compares errors and rows of both
  shells (`--target cases|sql|csv|json|parquet|database`).
- Fixed from what they found: SQL that is not UTF-8, `Value` refuses such texts, casts of nested types without a cast,
  `mad` and quantiles of NaN, the range of `bitstring_agg`, `epoch_ms` of TIME_NS, all `\u` escapes of the JSON of
  storage, CSV sniffing of TIMESTAMPTZ with ICU, messages for damaged Parquet files (values of enums, missing fields,
  reads behind the end), more than 64 nested Thrift structs.
- A Parquet page whose compressed data is damaged but has the right size shows what was in memory, in upstream too.
- `tools/benchmark`: upstream's `.benchmark` files and its runner (`tools/benchmark/program`, not built natively yet).
  `source/lib/imdb`: the queries and tables of the join order benchmark.
- C++ tests now in `tests/unit`: those of strings, casts, HyperLogLog, type texts, ART keys, statements, reopened
  databases, memory limits, the external file cache, the storage fuzzer, table functions of a program. Not ported:
  `test_persistence.cpp`, `test_locking.cpp` (they fork), `test_sequence_crash.cpp` (not built upstream),
  `test_concurrent_prepared.cpp`, `concurrent_attach_detach.cpp` (threads, ask A14), `memoryleak/` (the native suite
  counts what is left), `serialization_test.cpp` (the bytes are compared with the reference's).
- `abs` and `list_concat` have upstream's statistics.
- `tests/compat/perf/perf.loup` (E35.18): the median times of upstream's benchmarks in both programs, and what got slower
  since an earlier table.
- `tools/leakcheck` (E35.22): what each statement of `tests/leak/statements.sql` leaves in memory. With the build of
  2026-12-25 every one of the 84 leaves something (12 strings or lists for `SELECT 42`): the next work.

## 2026-12-26: a new toolchain, and what statements leave in memory (E35.22, E35.23) (cloud session)

- The toolchain is Loup's main be28d835a (`tools/toolchain-main.txt`). Its front end needs 13.3 GB for the shell.
- Most of what a statement left in memory came from a few forms of code that the compiler does not free: ask A19
  (`status/loup-asks/A19-native-leaks-by-form.md`), rules in `docs/conventions.md`. About 320 places are rewritten and some 60 methods renamed.
  `SELECT 42` left 12 objects and leaves one string; `read_csv` 2,722 and 128; what is left is in the output of `tools/leakcheck`.
- `tools/leakcheck` shows four numbers for each statement: objects, structs, strings and lists. The last two need a
  runtime that prints them (ask A19).
- `tests/harness/memory_leaks.loup` (E35.23): upstream's memory leak tests, `PROGRAM --memory-leak-tests NAME TIMES`.
- `0.0 / 0.0` has the sign bit set natively, so `corr` and `regr_slope` printed `-nan`: `notANumber()` of
  `source/common/numeric.loup`.
- With the build of that change 74 of the 84 statements still left something, nearly all of it for two reasons: methods
  of one name (`statistics`, `sources`, `partitionStatistics`), and casts of a call's result. Both are rewritten; the
  numbers after it are not measured yet. A dropped schema is now closed, as its sets and it held each other.
- `tests/regress` (E35.14): our own test files for what the random tests and the fuzzer found, `run.loup --regress`.
- The shell shows results as they come. Chunks count towards the memory limit. Extensions load by themselves where
  upstream does it (E24.30).

## 2026-12-26: loops over numbers and texts, the last leaks of the list (E35.19, E35.22) (cloud session)

One thread, 1M rows of a memory table, times against the reference (`*` rows: files):

| Queries | Ratio before | Ratio now |
|---|---|---|
| sum, avg, min, max | 4.0 | 2.1 |
| GROUP BY 10 numbers, many numbers, texts | 5.4, 4.1, 4.4 | 2.4, 2.4, 2.3 |
| join, aggregate over a join | 3.6, 3.3 | 2.7, 2.2 |
| ORDER BY 1 key, 3 keys, with LIMIT | 3.5, 3.2, 3.0 | 2.8, 1.9, 3.0 |
| `row_number()`, a frame of 10 rows | 3.6, 1.7 | 3.3, 3.4 |
| decimals, a date range, `year(…)` | 5.3, 9.0, 1.4 | 2.2, 3.5, 5.5 |
| CTAS; COPY to CSV; read_csv* | 1.3, 1.2, 3.6 | 1.5, 1.3, 2.1 |
| COPY to Parquet, read_parquet* | 3.6, 2.9 | 3.6, 3.4 |

- What helped: loads and stores by number (`load64At`), typed loops of `source/common/vector_operations/number_loops`,
  sorting in blocks, `source/lib/fast_float` with Lemire's algorithm. Checks that cannot fail still cost much (ask A20).
- Next by the profile: `year` and its like, `upper`/`lower` and the second key of a sort (written, not in the table),
  segment trees, the dictionary of the Parquet writer, `x % constant`.
- Leaks: a trace of all 84 statements found one method name shared by two classes (`columnStatistics`) behind most of
  what was left, and about ten single places. What every statement still shows are entries of the buffer pool's
  eviction queue, which upstream keeps too.
- A CRS of a GEOMETRY column that the storage version cannot hold gives upstream's warning in the log.

## 2026-12-26: vector instructions, hash tables and 128 bits (E35.19) (cloud session)

- `os.vector_loops`, `os.table_loops` and `os.wide_loops` (docs/design/platform.md) hold the loops that took the time.
- TPC-H at scale 1, one thread, all 22 queries: 2.1 times the reference's time (4.69 s against 2.22 s), 3.9 before.
  The slowest by ratio are 11 (3.5), 15 (2.9) and 16 (2.6). The target of E35.19 is 2, at scale 10.
- All 22 give the reference's bytes with 1 and with 4 threads. Single table queries, 1M rows, ratios now: sums 2.7,
  GROUP BY 2.5, join 3.7, ORDER BY 2.2 to 3.4, `row_number()` 3.5, decimals 2.3, read_csv 1.9, Parquet 1.9 to 2.4.
- **Several threads need a patched runtime** until Loup fixes ask A14: 8 releases in `libos_core.loup` are not atomic.
  The build measured here has them atomic. With a plain toolchain, queries with `threads` over 1 can crash.
- Loup's main 1afbd51b3 fixes several leaks, but its front end runs out of memory on our program (over 13.3 GB, on the
  way from HIR to MIR), so be28d835a stays.
- `difftest`, seeds 4021 to 4920: two differences, both in errors (the place of a geometry cast, an overflow of
  TIMESTAMPTZ + INTERVAL), fixed in the source.
- **With 4 threads** the whole test/sql tree passes as with one, but for a merge that began when others had finished it
  (an error, and a hang as its lock stayed taken) and two threads that parsed the texts of views at once. Both are
  fixed. `difftest --threads N` compares with several threads: 1,200 queries over tables of several vectors give the
  same, but for which of two errors comes first.
- The sweep with one thread: 3,327 pass, 28 fail (22 of them ZSTD, brotli or encryption), 41 skipped, 17 unsupported.
- TPC-DS 1-99 at scale 1 give the reference's bytes with one thread, and with four but for query 39, whose sums of
  DOUBLE depend on the order there as in the reference.

## 2026-12-26: E35.6: plans of the older releases (cloud session)

- `tests/compat/bwc/bwc.loup` compares our results for the plans of v1.1.0, v1.2.2, v1.3.2 and v1.4.4 with those of
  the reference (8,983 test files in all). `--again` leaves out what the reference does not repeat itself, and
  `accepted.tsv` names what differs for a reason outside of the engine. Before the fixes of this note 289 files
  differed; now v1.4.4 has 2412 pass and 36 accepted, v1.3.2 2275 and 34, v1.2.2 2139 and 31, v1.1.0 1957 and 33. The
  others (23, 16, 16 and 11) wait for ZSTD and encryption, but for two that are fixed since: the message of a quantile
  that is no number, and the milliseconds of ICU, which are doubles (`tests/regress/test/icu/latest_timestamps.test`).
- Fixed by it: the texts of many cast errors (`tests/regress/test/types/cast_error_messages.test`), the type of
  `pg_timezone_names().utc_offset`, dictionary compression in memory, `INSERT INTO t(i) DEFAULT VALUES`, statements
  inside of table functions, VARIANT to JSON without a session, a zero byte behind the last column of a CSV file.
- Messages now show the named parameters of functions, the options of ATTACH and the tables of an ambiguous USING in
  upstream's order; NaN has upstream's sign.
- The other eleven releases (v1.1.1 to v1.4.3) follow.

## 2026-12-26: values of different types, a smaller program, results of a closed database (E35.10, E35.19) (cloud session)

- The test corpora outside of `test/sql` (E35.8 to E35.10): 684 pass, 3 wait for ZSTD, and one compared VARIANT values
  of different types; now DECIMAL, dates, timestamps and BIGNUM are compared as their common type
  (`tests/regress/test/variant/variant_of_different_types.test`).
- The front end of the compiler needs 13 GB for the program. `tools/codegen/enum_util.loup` now writes the names of an
  enum as one text (`common/enum_names.loup`) and leaves out what no module names, and the grammar is in longer pieces:
  3 % fewer tokens, which will show with the next build.
- A result that is in blocks of the database cannot be read after the database is closed (ManagedResultSet, E09), and
  the profiler has TOTAL_MEMORY_ALLOCATED (`main/client_buffer_manager.loup`).
- Faster: sort keys are sorted in one piece of memory (same order of equal keys as before), the partition loop of
  pdqsort, casts between integers and to DOUBLE by loops, NULLs of rows, the table of the perfect hash join.
  Measured since: end of this file.
- The options of ATTACH for encrypted databases are checked, `duckdb_databases()` shows them, and without httpfs
  nothing encrypted is written, all as upstream (`common/encryption_types.loup`, part of E13.45). Reading an encrypted
  file still waits for AES (ask A9).
- `test/sql` with one thread: 3328 pass, 27 fail (22 of them ZSTD and encryption), 41 skip, 17 unsupported.

## 2026-12-27: all older plans, leaks of whole programs, loops without jumps (E35.6, E35.19, E35.22, E35.23) (cloud session)

- E35.6: the results for the plans of all 15 releases from v1.1.0 to v1.4.4 agree with the reference, but for what waits
  for ZSTD and encryption.
- `test/sql` with one thread: 3330 pass, 25 fail (all but three of them ZSTD, brotli or encryption), 41 skip, 17
  unsupported. The other directories: 685 pass, 3 wait for ZSTD. `tests/regress`: all pass.
- TPC-H at scale 1, one thread: 1.6 times the reference's time (3.64 s against 2.22 s), from 2.1 the day before; the
  slowest by ratio are 16 (2.3) and 19 (2.0). What did it: loops without jumps (the compiler turns a small `if` into
  one), AVX2 for sums, products, the rows of a filter, hashes, the Bloom filter of a join and the ends of CSV values,
  prefetching for hash tables of more than 65,536 entries, FSST texts decoded in place.
- The leak test that scans tables stays at the same memory. What kept lists and options: a `let` without a written type
  that takes an item of a list, and a list in a `let` whose items go on to another object (docs/conventions.md, ask A19).
- **Building needs a patched front end where there are less than 13 GB of memory** (asks A16 and A21): with it the
  program takes 6.4 GB and about 35 minutes.
- **ZSTD can be read** (E14.16, E23.30, E29.5 in part, E36.19): the decoder of the runtime's package `loup.compress` is
  used for Parquet pages, `.zst` files and segments with `compression 'zstd'`. LOUP_HOME needs that package, see
  `tools/toolchain-main.txt`. Writing it waits for the package's encoder, and so do compressed temporary files.
- The 5,000 rounds of the leak tests for rollbacks and for temporary tables stay at the same memory (E35.23). What still
  leaked: a fresh string that is only passed to a virtual method, for one (docs/conventions.md, ask A19).
- **Encrypted files** (E13.45, E13.46, E23.36): databases with their log and temporary files, with AES-GCM and AES-CTR,
  and Parquet files (`PRAGMA add_parquet_key`, `encryption_config`), read and written as upstream does with its own
  cipher module: writing needs `SET force_mbedtls_unsafe = true`, for httpfs, which upstream wants for it, is not there.
  The cipher is the runtime's (`source/lib/crypto/aes.loup`, ask A9), slow and not constant-time until Loup has its
  replacement. Tests: `tests/regress/test/{storage/encrypted_files,parquet/encrypted_parquet_files}.test`.
- E21.20: a scan leaves out the files of partitions that a join does not need (DynamicFilterPushdown). E13.9: the block
  allocator (`block_allocator_memory`, `storage/block_allocator.loup`), and idle threads give unused memory back. The row
  groups of a checkpoint are written by several threads. E05.13: table references of rows in memory can be written.
- Whole-vector loops for data with NULLs, hash tables, strings of joins and groups, and sort keys (E35.19;
  `platform/host/os/{row_loops,string_loops}.lphc`). Measured with one thread at scale 1: TPC-DS 1.78 times the
  reference's time (18.3 s against 10.3 s; before 2.68), TPC-H 1.47 (before 1.6). No query of TPC-DS is above 2.9 but
  41, which takes 26 ms.
- `test/sql` with one and with four threads: 3341 pass, 14 fail (all but three ZSTD), 41 skip, 17 unsupported; the other
  directories: 687 pass, one waits for Brotli.
- Programs that render a value of any type are refused together with `loup.compress`: ask A23.
- Planning (E35.19): no enum names that nobody reads, bit sets in the join order. TPC-DS 1.41 times the reference's time
  (16.5 s against 11.6 s; 74 of the 99 queries within 2, one above 3), planning alone 2.8 (before 3.5), TPC-H 1.3 to 1.6.
- Leaks of whole programs were looked for in the compiled program instead of by running statements: lists that a call
  keeps, lists of a `return` that is not taken. The rules are in docs/conventions.md and ask A19.
- The configurations of `test/configs` (E35.7) ran with the child of 2026-12-27. What they found, now fixed: a prepared
  statement kept its files open and did not bind again; `vacuum_rebuild_indexes` made empty indexes;
  `debug_verify_vector='variant_vector'`; `PRAGMA profiling_output` with a disabled file system. Still to run:
  force_storage_restart and wal_verification, where the runner itself failed.
- Loops of vector instructions for hashes, partitions and addresses of rows (E35.19). Opening a database makes a third
  fewer instructions: descriptions of functions stay texts until `duckdb_functions()` asks, and names go into shorter
  runs of a catalog set.
- More lists and one table entry that errors kept (E35.22): a failed foreign key check kept the other table alive, and
  with it its blocks after DROP TABLE. Timestamps before 1677 as nanoseconds and in strftime as upstream's.
- **The toolchain is Loup's main f17bc6479** (`tools/toolchain-main.txt`), with patches for memory (A16, A21), the atomic
  release (A14) and two short ways of the runtime (A25). It reads fields without holding them, but a list in a field is
  copied by a loop over it, so loops over fields count (docs/conventions.md, "Reads that copy a list"). It gives the text
  of a method back twice whose first form only throws (ask A19); no method of ours has that form now.
- TPC-DS at scale 1 with one thread: 1.37 times the reference's time (14.2 s against 10.4 s, beside a build).
- The configurations force_storage_restart, wal_verification and block_verification of `test/configs` agree with plain
  `test/sql` but for `tpch/dbgen_error.test`, which needs more than one thread, and one file that ran out of address
  space beside a build.
- `type == LogicalType::VARCHAR` of upstream compares the whole type: a JSON column got the statistics, filters and sort
  keys of a text (`LogicalType.isPlainText`). `EXPLAIN` of several statements at once names them.
- Large blocks that are free are kept for the next one of their size (`platform/allocator.loup`), filters over NULLs and
  grouped extremes of HUGEINT run without calls for each row, and extensions can add encodings of CSV files.

## 2026-12-28: concurrent tests, and what the small queries spent (E00.20, E15.19, E35.19) (cloud session)

- **The runner does concurrent loops** (E00.20). Of upstream's 104 files that have one, 98 passed, 2 were skipped, and 4
  were open: `attach_concurrent_detach_mix` found a race (a database that another connection detaches while a statement
  lists it; it stays open for that statement now, and 100 runs passed), `concurrent_append_scan_blob` took far more
  memory than upstream (rows that the runner kept; to be confirmed with the next build of the runner), and
  `concurrent_checkpoint_wal_optimistic_index` and `concurrent_load_delete` pass but take 4 to 9 times as long.
- Upstream's 750 slow files are running for the first time. Found and fixed: `force_compression` took Chimp and Patas,
  the vacuum of row groups was not in `CUMULATIVE_VACUUM_TIME`, and INSERT INTO t SELECT * FROM t in a transaction with
  one thread ended with an internal error (upstream with a segmentation fault). Those that write ZSTD wait for its encoder.
- Some 150 small queries on a million rows were compared with the reference, and what called a function for each row got
  a loop: SHA and MD5 (with the processor's instructions), remainders, casts, bit operations, extremes, dates and their
  parts, `strftime`, `UNNEST`, lambdas over lists, nested values to text, `format`, `list_concat`, `ILIKE`, `time_bucket`.
  Before, some of them took 10 to 70 times the reference's time; few are above 5 now.
- TPC-DS at scale 1 with one thread: 1.29 times the reference's time (12.7 s against 9.9 s, beside a build).
- Accepted with one thread: COPY TO Parquet of a UNION ALL has another order of rows than with several (upstream too).
- The whole of `test/sql` with the runner of this morning: 3357 pass, 41 are skipped, 14 fail as before, and
  `concurrent_reads_while_altering` ran out of time beside a build; alone it passes, but in 34 s against 0.1 s. To be
  measured again with the next build of the runner, which no longer writes out rows that nobody compares.
- Design notes for casts, the ART, connections and transactions (E18.8, E17.1, E24.1, E24.2, E15.1). Whether a cast
  should keep the function that its binding chose was measured for numbers: it would not pay.
- Readers of files can leave out deleted rows (`DeleteFilter`), which the formats of data lakes need.

## 2026-12-28: races with four threads (E15.19) (cloud session)

- Child c42 (before the loops of the last part): all 57 files of tests/regress and all of test/sql but the 14 known ones;
  `force_storage_restart` and `wal_verification` show nothing but the two accepted files besides those. Of the 104 files
  with concurrent loops, run with `threads=4`, 99 passed, 2 were skipped and 3 were open. Two of these were races:
- **A log that could not be replayed** ("Conflict on tuple deletion!", `concurrent_checkpoint_deletes_insert`, about 1
  run in 100 to 300). A concurrent checkpoint makes fewer version ids of what every transaction sees. Upstream takes the
  lowest start of the active transactions for that, which can be later than the checkpoint: a row deleted after the
  checkpoint then counts as deleted for all, is written to the file, and is in the log of the next checkpoint as well.
  Ours takes the checkpoint if that is earlier (`collection_checkpoint.loup`). Upstream has the same code, so it can
  probably happen there too; 25 runs did not show it.
- **A crash in GROUP BY after a perfect hash join** (`tpch_concurrent_operations`, TPC-H 16): the hashes of a dictionary
  were kept without the lock that upstream has (`vector_hash.loup`). They are left there under a lock now.
- All TPC-H queries 10 times and all TPC-DS queries 8 times with four threads give what one thread gives, but for
  TPC-DS 39 (sums of DOUBLE in another order).
- **`ATTACH OR REPLACE` from several connections** (`concurrent_attach_or_replace`, 5 of 40 runs): the old database was
  detached before the new one had its name, so another connection could find none. Both happen in one step now
  (`DatabaseInstance.replaceDatabase`).
- **All locks of upstream were compared with ours.** Two more were missing: the statistics of GeoParquet columns, and
  the append lock of the old table in `ALTER ... TYPE` (upstream locks the new table there, which nobody else has).
- Inserting into a table with a PRIMARY KEY took five times as long as in upstream, most of it for finding the buffer of
  a node: an allocator of an ART has a table of the addresses now (`fixed_size_allocator.loup`).
- **JSON** (600,000 rows of lineitem): writing took 4.2 times and reading 3.4 to 5.3 times as long as upstream. The end
  of a text, of a line and of what needs no escape are found 16 bytes at a time (`os.string_loops`), numbers and keys
  are written without texts of Loup, and `ColumnNames` keeps which name was last at a place of the objects. The three
  points above and this one are to be measured with the next build.
- Ten runs of the 104 files with concurrent loops (child c43, `threads=4`): 1008 pass, 20 are skipped, 10 ran out of time
  (all `concurrent_checkpoint_wal_optimistic_index`), 2 fail (both the `ATTACH OR REPLACE` race above, which was fixed
  after this child was built).

## 2026-12-28: the C API (E27.16–.23) (cloud session)

- `source/main/capi/*_c.loup` has all 546 functions of `duckdb.h`. The table for extensions in C is generated from
  upstream's header (`tools/codegen/extension_api.loup`) and names the same 546.
- **All 156 cases of upstream's `test/api/capi` pass** against a finished program of ours, through a bridge outside this
  repository (`docs/design/c-abi.md`, Tests). Shipping a library still waits for ask A17.
- What these tests found: text for C has to come from the program's `malloc`; `duckdb_nparams` with parameters such as
  `$10`; the error of a close was not logged; a table function could be registered twice; the kind of an appender's
  error; the dictionary of a top-level Arrow array; the engine was not freed after `duckdb_prepared_statement_column_name`
  and after opening with a config (a field of a call's result, natively).
- The ADBC driver (E27.24–.26, `source/common/adbc/`): **all 64 cases of upstream's `test/api/adbc` pass** the same way,
  with no open handle at the end. 27 kinds of calls, ten times each, leave no object behind.
- Every database left 49 objects behind when it was closed (classes with one name, `docs/conventions.md`): fixed, to be
  confirmed by the next build.
- fuzz with SQL up to seed 80000: three differences, all fixed: the error position of names with brackets
  (`FROM a[1].b x`), `DELETE FROM t SET …`, and the message of `PRAGMA enable_profiling(name = value)`
  (`tests/regress/test/parser/refused_names.test`).


## 2026-12-28: files of extensions (E33.10, E33.11, rest of E24.31) (cloud session)

- `INSTALL` from a file or from a repository in a folder checks and copies the file, with its `.info` file, and `UPDATE
  EXTENSIONS` installs again what came from a repository; `LOAD` checks what a file was built for and who signed it, and
  only then says that this program runs no native libraries. `tests/regress/test/main/install_extension_files.test`.
- `source/lib/crypto/rsa.loup` checks the signatures (RSA with 2048 bits, PKCS #1 v1.5); upstream's test of mbedtls
  passes. The 39 keys are generated: `tools/codegen/public_keys.loup`.

## 2026-12-28: the tests of the shell without Python (E25.22) (cloud session)

- `tests/shell/recorded` has the 439 runs of the shell that upstream's 392 pytest cases make, with the reference's
  answers; `tests/shell/run.loup` does them again. Our shell writes the same bytes in 438; the one that is left is about
  the runner (`tests/shell/accepted.tsv`).

## 2026-12-28: the shell on a terminal, its speed and long sessions (E25.18–.21) (cloud session)

- **E25.18:** `tests/shell/terminal` types 33 recorded sessions into our shell on a pseudo-terminal (editing, history,
  search, completion, resizing, error marks); the screens equal those of the reference.
- **E25.19:** upstream's `pytest tools/shell/tests` runs directly with our program: 391 pass, 3 are skipped, 1 fails.
  The reference fails the same one here (`test_copy_csv_to_stderr['/dev/stderr']`).
- **E25.20:** `tests/compat/perf/shell.loup`, scale factor 1, one thread, milliseconds:

  | | reference | ours | |
  |---|---|---|---|
  | start | 29 | 35 | 120 % |
  | a million rows as a box | 3011 | 1255 | 41 % |
  | `.mode csv` of lineitem | 12479 | 8050 | 64 % |
  | `.import` of lineitem | 6167 | 7339 | 119 % |

  What helped: functions go into the catalog without a copy of their set, the tables of Unicode and of the grammar are
  decoded from memory, whole numbers, decimals, dates and short DOUBLEs of a CSV file go into the vector without a text
  between, a box is drawn line by line, and columns with a mask but no NULL are stored as whole blocks.
- **E25.21:** `tools/leakcheck/shell_session.loup` runs `tests/leak/shell_session.txt` over and over. Two leaks came out
  of it, both patterns of the native build (`docs/conventions.md`, ask A19): a tuple with a struct in it, and a field
  assigned from an `if` expression. No object, text or list stays now, whatever the number of rounds.
  The resident memory still grows by up to 8 MB in a long session and then stops: entries of buffers that are gone wait
  in the queues of the buffer pool until a queue has more than 32,768 of them, as upstream.

## 2026-12-28: generating TPC-H and TPC-DS data (E26.23, E26.24) (cloud session)

- One thread, scale factor 1, into a file, beside a build: `dbgen` 21.6 s (reference 22.2), `dsdgen` 17.5 s (22.7). The
  hashes of the eight tables that were compared are equal. Scale factor 10 is still to be measured.
- 50 rounds of both at scale factor 0.1 with `overwrite=true`, and of the functions for queries and answers, leave no
  object behind. In a database in memory `dbgen` with `overwrite=true` keeps growing, by the same amount as upstream's.

## 2026-12-28: what Helios offers and lacks, module globals (E34.1, E34.2, drafts for E34.5) (cloud session)

- `docs/design/helios.md`: every service of `os.*` against the helios repository of today, what a program has to be
  granted, and what stands in for the rest. Size and memory stop a first program (an image may have 160 KiB, ours has
  38.7 MB; a heap 576 KiB), then files past 1 MiB; a rename does not replace a file; AVX registers are not kept.
- `docs/helios-asks.md`: twelve asks as drafts, H1 to H12. **The lead files them** (GitHub issues of helios, label
  `Loup Ask`), some join asks of loup-sqlite and of Loup's web server.
- `tools/lint/thread_globals.loup`, step `lint` of `tools/ci.loup`: the 5 caches, 11 pieces of state and 6 variables of
  the interpreter's lane that stand in module globals; one that the table does not know fails.
- E34.3 depends on one question to the authors of the runtime's Helios seam: whether a thread start of a hosted program
  sets the globals to zero (ask H8). E34.4 and everything after it wait for that seam and for programs of our size.

## 2026-12-28: short lists, another race, extension operators (E15.19, E24.31, E35.4, E35.19) (cloud session)

- **E15.19:** two connections that alter the same table at the same time could crash with four threads: both wrote the
  table's compression types, and an assignment to a counted field frees the old value without a lock. They are written
  once now. The test that crashed within ten runs went through 120.
- **E35.4:** with that build (one crash aside) `force_storage_restart`, `wal_verification`, `block_verification` and four
  threads fail in no file of `test/sql` that does not fail for a known reason (one thread instead of several, the
  address space of this machine).
- **E35.19:** TPC-DS at scale factor 1 takes 1.26 times the reference's time (one thread); the slowest query by ratio is
  40 with 2.1. FSST decodes blocks of texts at once, `mode` and `histogram` count values that come again without a
  lookup, JSON is made column by column, and `UNNEST`, lambdas and list aggregates find the elements of many short lists
  in one loop.
- An extension can bring operators along: `LogicalExtensionOperator` and `OperatorExtension.readOperator`
  (`tests/unit/main/extension_test.lpscr`, not yet run natively).
- **E35.5:** `LOUP_DUCKDB_PROFILE=vector_size_512` builds with vectors of 512 rows (`tools/profiles`); built and run, see below.

## 2026-12-28: vectors of 512 rows, long runs of connections, small queries (E15.19, E24.39, E35.5, E35.24) (cloud session)

- **E35.5:** the runner built with `LOUP_DUCKDB_PROFILE=vector_size_512` goes through the 3,413 `.test` files of
  `test/sql` under upstream's `vector_size_512.json`: 3,299 pass, 100 are skipped, and the 14 that fail are those that
  fail with 2,048 rows too. The `.test_slow` files are still to be run.
- **E15.19:** ten runs with four threads of the 104 files with concurrent loops: no crash and no failure; one file ran
  out of its time once, beside a build. A runner that traps a block freed twice ran each five times and trapped none.
- **E24.39:** new rounds in `tests/harness/memory_leaks.loup`: connections (every second one closed within a
  transaction), prepared statements, results left in the middle, interrupted queries, a database opened again from the
  instance cache. 100,000 rounds of the first two and of the interrupted queries end with the memory of the 20,000th.
  Two leaks came out: a result left in the middle kept its query (a task that waits for room in the result and the
  query held each other), and each checkpoint of a table kept 80 bytes. Both are fixed and have to be seen in a build.
- **E35.24:** the runner takes `--rounds N FILE` and runs the listed test files one after the other in one process, with
  the memory after each. Not yet run.
- **E24.38:** `tools/benchmark` has upstream's benchmarks that are C++ programs too; that program is not yet built.
- **E35.19:** a query of one small table took 1.5 times the reference's time, most of it before the first row: the
  optimizer made its patterns, the parser copied the marks of its grammar and the client its properties for each query.
  They are made once now. Windows, JSON arrays of numbers and lists got faster loops. Measured: end of this file.

## 2026-12-29: Loup's main as the toolchain, functions row by row (D5, E35.5, E35.19) (cloud session)

- **Toolchain:** `tools/toolchain-main.txt` names Loup's main of 2026-12-29 (`7a73127f8`, 1.36.2 to be). Of what it
  brings:
  - *Block loops* (`for (block in data by N)`) go over a list, `bytes` or a `buffer`. Our loops over rows go over
    addresses of vectors and blocks, which they do not take, so none was replaced.
  - *SIMD:* `native.simd` is still unfinished there (loup#4669, loup#4672); our loops in `source/platform/host/os` stay.
  - *Builds in units* (`loup build --separate`) keep the objects of units that did not change (1,719 for the test
    runner, 72 MB in `.loup-cache`). Only the back end gains from it, five minutes that become one; the front end, 40
    minutes, always runs whole. The units call each other without inlining: such a program takes 2 to 2.5 times as long,
    so it is for tests, not for what is measured or shipped. After a day's changes in some thirty modules 611 of the
    1,719 units were used again.
  - Of the leaks of ask A19 one is gone (an item of a list chosen by an `if`), thirteen are still there
    (`status/loup-asks/A19-native-leaks-by-form.md`); the rules of `docs/conventions.md` stay.
- **E35.19:** loops over whole vectors, or fewer steps for each row, for: bit operators and shifts, months added to
  dates, `list()`, dates put together and cut, timestamps read and written, sort keys, ages and intervals, doubles
  to integers, `random()`, `string_agg` of short texts, signs, rounding, `date_diff`, `printf` and `format` (a constant
  format is read once), `url_encode`, maps (keys compared without a table), `hex`, `bin`, `to_base`, `flatten`,
  the least and greatest of short numbers, places in lists, distances, single JSON values, `uuid()`, window values.
  Of 210 small queries over a million rows the slowest against the reference is now `flatten`, 3.4 times (it was 5.0,
  a join with a range of rows).
- **E35.19, measured** (one thread, second run): TPC-H SF10 32.2 s, the reference 27.9 s (1.16 times, no query over 1.5);
  TPC-DS SF1 13.1 s, the reference 10.1 s (1.30 times). E26.23 at SF1: `dbgen` 18.3 s and 17.9 s, `dsdgen` 18.9 s and
  25.2 s.
- **Memory:** free blocks go back to the system when it refuses more, so a query that ran out of memory no longer makes
  the following ones fail.
- **Grammar (E35.15):** every keyword of `duckdb_keywords()` was put in place of a word in 615 statements and the answers
  compared with the reference's, 300,000 of them. It showed twenty rules that took too much, or told the wrong place:
  a CTE called `recursive`, `DEFAULT DEFAULT`, two limits, the expressions without `NOT`, `COLLATE` and `AT TIME ZONE` of
  `BETWEEN`, `POSITION`, `DEFAULT` and `PIVOT`, `FETCH FIRST`, `EXCEPT BY NAME`, names of storages of secrets, and more
  (`tests/regress/test/parser/names_like_keywords.test`).
- **E35.5:** of the 25 `.test_slow` files that failed with 512 rows when four ran at once, 5 of the first 6 pass alone.
  `copy/csv/test_copy_gzip_large_block.test_slow` had failed beside a build for want of memory; its query passes alone.
- An extension that cannot be loaded is logged and told to the callbacks, as upstream does.
- **E35.15, statements and values put together by rule** (scripts outside the repository, reference and ours side by
  side): every setting, pragma, table function and reader option with odd values; 6,875 forms of `ALTER`, `CREATE`,
  `DROP`, `COMMENT` and the like for every kind of entry; every command of the shell with 28 arguments; every scalar and
  aggregate function (20,000 calls) and every operator and cast (24,000) with odd values of every type. What it
  showed is fixed and has its test in `tests/regress`: `COPY ... (FORMAT json, ARRAY 1)` was refused, `arg_max(a, b
  ORDER BY c)` failed for most types, `list_aggr(l, 'abs')` ended the program, the defaults of `lag` and `lead`, frames
  and `= ANY` took the time zone and the JSON of the session where upstream does not, a BIGNUM went to nested types as
  a text, numbers beyond 64 bits in commands of the shell ended it. What stays: last digits of `cbrt`, `gamma`,
  `lgamma` and `tanh`, object ids, and which of two errors comes first with threads.
- **E35.24:** the test runner itself kept memory from file to file: 32 KB for each directory listed (Loup's `fs.listDir`
  and `fs.removeDir`, ask A26) and the text of every value of a result. Both are gone, as are four lists for each join
  that was written and read back under `verify_serializer`. Three rounds over the folders of `test/sql` for joins, windows,
  types and functions now end with the memory they began with.
- **E35.15, grids:** 160,000 more expressions, each function or operator with each of a list of odd values: dates and times,
  JSON documents and paths, texts, formats, numbers of all types, constant arguments. Outside the last digits of `cbrt`
  and `gamma` they showed: `date_trunc('isoyear')` of the earliest dates, the order of the errors of `date_diff`,
  `->` right before a sign (another operator to upstream's lexer), `1e` (a BIGINT), objects of a VARIANT whose names
  repeat, `substring_grapheme` that ends before the text, the precision of `round` given as a text. All fixed.
- **E35.19, later the same day.** One thread, a million rows or `lineitem` at SF1, seconds, before and after, and the
  reference's:

  | What | Before | After | Reference |
  |---|---|---|---|
  | `json_structure(j)` with `GROUP BY` | 15.0 | 1.43 | 3.93 |
  | `json_transform` of 16 members | 1.23 | 1.05 | 0.48 to 0.62 |
  | `histogram(l_orderkey, range(…))` | 0.21 | 0.05 | 0.05 |
  | `histogram` of dates | 0.36 | 0.08 | 0.10 |

  Of 276 small queries (n6) all are within 2.4 times, but for `sin`, `log10`, `ln` and `exp` (Loup's `core.math`, about
  3 times) and a product with a table of five rows.
- Written, tested alone, and to be measured in the next build: members of a VARIANT looked up without a text for each,
  DISTINCT aggregates over windows, decoding of LZ4 (4 to 6 times as fast as before) and deflate (2 times), packing of
  bits, the dictionary, differences and split bytes of the Parquet writer by the batch, states of new groups copied
  from the first one, `first()`, and texts of DOUBLE values with few decimals (19 ns for 106 ns).
- **Two faults of that work, found by the checks of the build and by the fuzz of JSON files:** a DECIMAL in a shredded
  VARIANT could not be put together, and a JSON document of more than 350 values, read from a file, could end the
  program (the room for the values did not grow by whole values). Both have tests now
  (`tests/regress/test/variant/stored_types_put_together.test`, `test_many_members` in `tests/unit/lib/yyjson_test.lpscr`).
- **E35.15:** 9,982 calls over time zones and calendars show no real difference. Difference tests with one thread up to
  seed 58420, statements up to 105950, JSON up to 82300, CSV up to 82250, Parquet up to 80950. What differs in
  damaged Parquet files is which of two GZIP errors is told.

## 2026-12-29, second half: how the time grows with the size of a statement

- **E35.19, statements with many parts.** 48 kinds of statements and 46 kinds of data, each at a size and at four times
  that size, reference and ours side by side (scripts outside the repository). What grew with the square of the size:

  | What | Before | Reference | Why |
  |---|---|---|---|
  | `INSERT … VALUES` of 1,000 rows | 5.2 s | 0.006 s | the rows were gone over for every expression of a row |
  | `concat`, `greatest`, `struct_pack` with 1,000 arguments | 0.07 to 0.14 s | 0.01 to 0.02 s | the list of arguments was copied for each |
  | `CASE` with 1,000 branches | 0.09 s | 0.02 s | its text grew by one branch at a time |
  | 1,000 aggregates without `GROUP BY` | 0.14 s | 0.03 s | the columns of all were copied for each one and each chunk |
  | statements with 1,000 named parameters | 15 times | | a name was made lower case for each comparison |
  | Parquet files with 2,000 columns | 0.86 s | 0.09 s | the list of columns was copied for each |
  | Parquet files with 4,000 row groups | 1.31 s | 0.17 s | the list of row groups was copied for each; now 0.17 s |

  All have the same cause, a list that is read out of an object or a dictionary and so copied (docs/conventions.md),
  or a text that grows in a loop. They are changed; the times are taken again with the next build.
- `RANGE` frames look for a bound from the one of the row before, in steps that grow; upstream searches the whole
  partition for the end of each frame. System views write into the columns of the result. The lists of time zones are
  made once, not for each cast of a text to `TIMESTAMPTZ`.
- **Two faults of this week's loops, found by the tests written with them** when the build that has them ran:
  `date + integer` beyond the last date gave a wrong date for "Date out of range" (the loop's answer "it overflowed" was
  read as "it is done"), and `mode()` over frames of BIGINT values counted single bytes (`widenTo64` knew no 8 bytes
  natively, though its interpreted form did). A loop with two forms needs a test with every size.
- **E35.5:** with the test runner of the 29th all 3,413 files of `test/sql` give the 14 known failures;
  `index/art/create_drop/test_art_long_keys.test_slow` and `outofcore/buffer_managed_query_result.test_slow`, which ran
  out of memory before, pass.
- **E35.19, measured again** with the build that has those changes: of the 48 kinds of statements none grows with the
  square any more where the reference does not; at 1,000 parts most take 1 to 5 times as long as in the reference, one
  0.6 (`FILTER`), the slowest 6 (`greatest`, calls inside calls). 1,000 rows of `VALUES` take 0.03 s.
- **E35.19, compressed columns.** The benchmarks of `micro/compression` showed what is slow: comparisons of numbers of 1
  and 2 bytes and of reals, bits that become bytes (Roaring), ALPRD, constant and packed numbers of 1 and 2 bytes,
  running and plain sums, run-length columns under a selection, texts of digits that become numbers, and every
  column with NULLs while it is stored (row by row in five places). All are loops now, with tests in both lanes
  (`tests/unit/platform/short_number_loops_test.lpscr`, `string_loops_test.lpscr`). The build of the evening, in
  seconds with one thread (the files that were written have the same content and the same segments as the reference's):

  | Read | Reference | Before | Now |
  |---|---|---|---|
  | BOOLEAN in Roaring, `where a is true` | 0.043 | 0.181 | 0.053 |
  | the same with NULLs | 0.056 | 0.318 | 0.061 |
  | ALPRD | 0.063 | 0.147 | 0.054 |
  | bitpacking, delta | 0.044 | 0.213 | 0.030 |
  | bitpacking, constant | 0.025 | 0.048 | 0.024 |

  Storing them takes 0.9 to 1.9 times as long as in the reference.
- Checks of that build: the leak checks are clean, all files of `tests/regress` and 455 shell sessions agree with the
  reference; the grids of dates, texts and JSON show no difference. In the grid of numbers the last digits of `cbrt`
  and `gamma` differ, and comparisons with `-x` for a BIGNUM constant of more than 12 bytes, where upstream compares
  bytes that nobody wrote (`BignumIntermediate::Negate` leaves the prefix of its string unset). One fault was found: the
  message for `PRAGMA` with the name of a table macro.
- Difference tests up to seed 59220, statements up to 108050, JSON up to 83300, CSV up to 83050, Parquet up to 81400.
- **A fault of the loops for columns with NULLs**, found by the first run of the test suite with them: `(1 << 63) - 1` for
  a mask of 63 bits ended 14 upstream tests and three of ours with "arithmetic overflow" (docs/conventions.md).
- **More that was slow:** program start and every short query over a database file (a table of all types was made to copy
  one list, 14 %), rows of constants in `VALUES`, common parts of long chains of `+` or `||` (1,000 operands: now
  quicker than the reference, whose hashes put all of them into two buckets), copies with `PARTITION_BY` (the values of
  each row were looked up; now a row goes where an earlier one of its chunk with the same bytes went: a third of the
  instructions), `length`, texts that become short lists and nested values that become texts, and every single `Value`,
  which made an empty list for the children that it does not have (125 ns, now 21).
- Checked with that build: all files of `tests/regress`, 455 shell sessions, the grids and the leak checks as before.
  Difference tests up to seed 59420, statements up to 109550, JSON up to 83500, CSV up to 83250, Parquet up to 82120.
  They found that BETWEEN is the name of a column in `rows between and 1 preceding` (the grammar has it now), and a
  Parquet file whose column has no metadata, which ended the program.
- **More loops and fewer objects** (measured: end of this file): the heaps of `max(x, n)` and `arg_max(x, y, n)`
  look once at a row that comes too late and move nothing for a key in its place; numbers that change their size
  (enums, dictionaries, run lengths) are made eight at a time; expressions, scans of column data, events and recursive
  CTEs share one empty list instead of making one for each object (a step of a recursive CTE made about 150 lists).
- The build of that night (without those changes): leak checks, `tests/regress`, 455 shell sessions and the grids as
  before; the whole of `test/sql` gives the 14 known failures. Difference tests up to seed 59670, statements up to
  110150, JSON up to 83600, CSV up to 83350, Parquet up to 82270. They found one difference: a filter over a list
  aggregate stayed above a projection, since `list_aggregate` always counted as a function that can fail.
- `tools/lint/thread_globals.loup` also counts module-level objects that a function makes (26 rows more, none wrong).
- Encrypted files work, at about 0.75 MB/s: `loup.crypto` has AES over lists only (ask A9).

## 2026-12-30: Loup's main again, loops written as instructions (D5, E35.19) (cloud session)

- **Toolchain:** `tools/toolchain-main.txt` names Loup's main of 2026-12-30 (`711dce5fd`, 1.36.3 to be). The engine and
  the shell compile unchanged. Of what it brings:
  - *Instructions by name:* its assembler knows SSE4.2, AVX2, FMA and AES (loup#3963). Our loops in
    `source/platform/host/os` stood there as bytes; 7,200 of 7,600 lines are instructions with labels now, checked block
    by block: the bytes are the same. The other 364 wait (`status/loup-asks/A18-switch-and-instructions.md`).
  - *Block loops* (`for (block in data by N) { … } tail (rest) { … }`) are read in place and without bounds checks now,
    still only over a list, `bytes` or a `buffer`. Our loops go over addresses: none was replaced.
  - *`loup.simd`* has CRC-32C, GF(2^8) and BLAKE3, none of which the engine computes over long ranges.
  - One more leak of ask A19 is gone, eleven are left; `fs.listDir` gives its buffer back, but not its list (ask A26).

## 2026-12-30: whole outputs and plans of upstream's tests compared (E35.6, E35.14) (cloud session)

The test suite checks results, and of an error or a plan mostly a fragment. Now the statements of all 4,100 upstream
`.test` files ran through both shells, one thread, and everything they print was compared: results with their headers,
whole error messages, warnings of the log; and separately the plan of every query. Left are times, random values,
identifiers of the catalog, the last digits of `gamma`, `pow` and `cbrt`, writing with ZSTD, and what is listed below.
Found and fixed:

- *Plans:* `list` and `histogram` without groups take a hash table; no IEJoin beside a materialized CTE; the estimated
  rows of an ASOF join by loops; windows above a delim join stream; `date_part('epoch', x)` and `epoch(x)` are not the
  same call. `tools/difftest` has `--plans yes`, which compares the plans of its random queries as well.
- *Numbers of connections, queries and transactions* (`current_query_id()`, the log) count like upstream's.
- *Messages:* the order of the details of an error under `errors_as_json`; a missing file that `allowed_paths` names;
  the storage of the shell's log refuses a configuration; a name in a subquery of HAVING is a column of the outer tables
  before it is an alias of the outer SELECT.
- *Values:* a limit of `equi_width_bins` that is a rounded negative zero stays `-0.0`; query 58 of
  TPC-DS as upstream's generated header has it.
- What a query collected (hash tables, sorted rows) is given back before its transaction ends, as upstream does it.

Left as they are: `COMBINE(state, wrong BLOB)` fails with another message (upstream fails while it draws the plan), and
the name of the hidden database of `read_duckdb` in an error begins with U+0080 instead of the single byte 0x80.

## 2026-12-30: files and logs of upstream's tests compared byte for byte (D4) (cloud session)

The same `.test` files ran once more with a database file (storage version v1.5.0, one thread, ZSTD off), and the
`.duckdb` files and write-ahead logs of both programs were compared. The reference takes its random fields from a seed
there and has zeros where upstream leaves memory as it was. 2,300 of 3,284 files that store anything were the same at
once. Found and fixed:

- *Log:* `ALTER` entries go through the undo buffer's format, the oldest one, so that types of casts are bound; the
  option of an index is an INTEGER; the NULL of an added column whose default is computed is a VARCHAR.
- *ALTER TABLE with `force_column_metadata_reuse`:* the next checkpoint writes only the new column of a row group; before,
  it wrote all of them again.
- *VARIANT:* a cast of an empty list counts the place of its elements, too, as upstream does.
- *Segments:* the byte that FSST leaves behind the last code; zeros between the parts of DICT_FSST, ALP, ALPRD, Chimp,
  Patas and Roaring segments, where stale memory of the process got to the file.
- `verify_serializer` writes plans for the release of `storage_compatibility_version`.

- *FSST:* pieces that differ only in the zeros at their end tie in upstream's queue; ours then replays the set and the
  queue of libstdc++, so that the same ones are chosen in the same order.
- *Old formats (v0.10.2):* zeros in the gaps of Dictionary, FSST and Uncompressed text segments that are nearly full, and
  behind the used part of an index's block that is loaded again.

With these, of the 3,284 files that store something, 3,271 are the same with v1.5.0 (59 of them but for the NULLs below)
and 3,254 with v0.10.2, where the last gaps were still open. For v0.10.2 our program was built with its random engine
seeded like the reference's, because FSST measures a random sample. All 337 test files that write files with COPY or
EXPORT were compared, too: Parquet, CSV and JSON are the same byte for byte, but for ZSTD and random values.

Not to be matched: what bit packing keeps for NULLs in the first group of a segment comes from memory that upstream
never writes, as do the padding of exported aggregate states and parts of a VARIANT; blocks that are free have old
content; last digits of `power`; table numbers in `test_alter_oid_stability`; measured times.

The numbers of the catalog's entries (`oid`) follow upstream's, too, as they are in the write-ahead log and in the
system views: functions, macros and collations are registered in upstream's order; the extensions that are linked in load
after the main database is attached; a sort looks the types of its keys up by name, which makes the entries of built-in
types that nobody has named yet. Found on the way:

- an index over a function that needs the client (JSON, `list_aggr`) is refused: "Cannot use … in this context";
- `ALTER TABLE` keeps the column names as the table spells them, also in the log;
- `-storage-version` of the shell sets the setting `storage_compatibility_version`.

New in `tests/regress`: `index_functions_without_client`, `wal_of_altered_spelling`, `order_of_functions`. In the native
build all system views, with their numbers, equal the reference's; differences that are left come from the reference's
threads (with `threads = 1` they are gone).

Statements with very many parts were compared with the reference at two sizes each, to see what grows faster than there.
Searches one by one became tables: names of parameters, columns of a scan, of DISTINCT and of grouping, shared window
arguments, equal window functions, plans that UNION branches have in common, columns of long chains of cross products.
A UNION of many branches is one node from the start, and joins do not keep the filters of every level (600 joins of equal
columns took 4 GB). With 4,000 columns such statements took 5 to 10 times as long as upstream, now 1.3 to 4.4 times.

Statements with values of every pair of types (some 60,000, and random ones) found casts and comparisons that seldom
happen: BIGNUM and JSON in a join ran until the memory was used up; the keys of a MAP that is cast to JSON are in UTC;
VARIANTs of different types, also inside lists, are compared with all casts (`ValueCasts` of `common/types/value.loup`).
New in `tests/regress`: `casts_between_rare_types`, `map_keys_with_time_zone`. The shell writes its output when upstream's
does (a full block, or before the next line is read), so an error can come before the rows of the statement in front of it.

Random statements of more kinds were compared with the reference, and libraries on their own. Without a difference now:
the compressors for Snappy, LZ4 and deflate (1,600 inputs), RE2 (220,000 patterns), `format`/`printf`, dates with time
zones, geometry texts, nested types as texts, expressions of random functions and operators (30,000), and 36,500
statements with PIVOT, UNPIVOT, QUALIFY, grouping sets, ASOF and LATERAL joins, recursive CTEs, ON CONFLICT, MERGE,
RETURNING and star expressions. Found on the way and mended:

- casts to a UNION look up the casts of its members in upstream's order, `JSON[]` among them;
- LAG and LEAD take any offset; `reservoir_quantile` puts NaN where std::nth_element does (`standardNthElement`);
- the sign of NaN in Kahan sums and covariances follows the order in which upstream's additions are compiled;
- a cast to JSON stays one when the expression gets a collation.

New in `tests/regress`: `union_members_of_json`, `nan_order_and_far_offsets`, `collate_json`.

More random sessions, each compared with the reference: DDL (170,000 statements), COPY, partitioned writes, ATTACH and
settings with odd values; whole database files and logs byte by byte after inserts, updates, deletes, ALTER, checkpoints
and a recovery from a cut log (some 800 sessions; bytes that upstream leaves unset are found by running the reference
twice with other memory contents); three connections with transactions that conflict (440 sessions, 2,700 failed
commits); window functions with any frame, JSON functions, ICU time zones and calendars, prepared statements and macros;
EXPLAIN in every format with optimizers switched off. Mended:

- ADD COLUMN refuses a name that a table made by a query has; a volatile CHECK is computed twice; options of COPY and
  read_csv that upstream does not check fail as they do there; `write_buffer_row_group_memory_limit` is a size;
- the blocks of an index that is restored from the log, and the last block of long texts, held bytes of other blocks;
- `fill()` computes in the type of the values, so far ends wrap as upstream's do;
- `typeof` and `can_cast_implicitly` leave a parameter without a type, so what is wrong next to them is found;
- a CSV file with nothing but a byte order mark, next to other files, ended the program;
- TIMESTAMP_S columns with NULLs could not be written to Parquet when they had many different values;
- the sign of NaN in covariances and Kahan sums is upstream's, whose loops with and without NULLs add in other orders.

Left as it is: `chinese` and `dangi` in one process (upstream's ICU mixes up their caches). The last byte of a UTF-16
file of odd length is not looked at here; upstream reads one byte past the end.
New in `tests/regress`: `add_column_to_table_of_query`, `volatile_check`, `odd_options`, `odd_values`,
`fill_at_the_ends_of_the_types`, `functions_of_types`, `only_a_byte_order_mark`, `long_line_after_skipped_rows`,
`signs_of_nan`, `seconds_with_nulls`.

Also compared: profiles in every format with their settings; the proposals of `sql_auto_complete` (150,000); many files
at once with differing columns, hive partitions and filters (11,000 statements); every CSV file of upstream's data with
buffers a few bytes longer than its longest line; the output modes of the shell with random results (278,000 lines).
Mended: a phase without its own metric has no name in a profile; an unknown column in `hive_types` is reported in
upstream's order; a STRUCT with fewer fields in the files that are left ended the program; a damaged Parquet page with
fewer than 0 values; an empty piece in the coloured footer of a box.
New in `tests/regress`: `phases_without_a_name`, `unknown_hive_types`, `fields_missing_in_the_file_left`.

Values that are equal but look different, and single functions, were compared too: 0.0 and -0.0, NaN with either sign,
`1 month` and `30 days` in every aggregate, quantile, window and join; statements under small memory limits; `.dump`;
and 285,000 calls of the JSON functions with random documents and paths. Mended: quantiles take the one of several
equal values that std::nth_element puts there, and give NaN the sign of the higher neighbour; a covariance of two
different NaNs has upstream's sign; a STRUCT whose names differ in case only (`json_transform` makes them) is refused
where it becomes a text, in the shell as well.
New in `tests/regress`: `median_of_two_zeros`, `median_between_nans`, `covariance_of_nans`, `nan_in_windows`,
`names_that_differ_in_case`.

Speed: 220 queries, one thread each, over a table of a million rows (CPU time against the reference). Functions that
took more than twice as long were rewritten:

- `greatest`, `least`, `coalesce` and `CASE` work on whole vectors; `levenshtein` counts 64 characters at a time;
  `jaro_similarity`, `hex`, `strftime`, `strptime` and substrings of plain text have loops of their own;
- the JSON reader opens and closes nested containers in its loop; the shortest digits of a DOUBLE are made in one
  loop;
- the CSV reader looks at 16 bytes at a time for the end of a value; RE2's one-pass search (`lib/re2/onepass.loup`)
  finds the groups of simple patterns;
- the segment trees of window aggregates combine their states in one loop; `ntile` computes the tiles once per
  partition.

Left above twice the reference's time: `power`, `exp`, `atan2`, `ln` and `sin` (the runtime's `core.math`, ask A5),
functions that read a JSON text for each row (2 to 3 times), and `json_serialize_sql`.

Small statements (thousands of them, each on a few rows) took three times as long as in the reference. What they cost
is spread over planning, optimizing and parsing; now it is 2 to 3 times. The grammar's matcher keeps its numbers in raw
memory (`common.raw_numbers`), rows of VALUES are moved instead of copied, rules that cannot match an expression are
passed over by its class, and settings that binding asks for with each expression are looked up once.

Files that other programs write: 1,300 Parquet files from pyarrow (every type it has, nested ones, all encodings, pages
of both versions, INT96, bloom filters, page indexes) and 1,400 sets of such files with columns that differ, through
`union_by_name`, hive folders and filters: the same results, errors and metadata as upstream. 4,000 of these files with
one to five changed bytes: sizes and places in damaged headers now count as upstream's unsigned numbers do, and an INT96
out of range wraps. What still differs there reads a byte of leftover memory behind a page upstream. 18,000 changes of
tables with keys and indexes of up to three columns, with transactions, checkpoints and reopened files: no difference.
New in `tests/regress`: `bar_and_byte_sizes`.

SQL of other projects, run through both programs: SQLite's sqllogictest collection (4.9 million statements of 413
files), the regression tests of PostgreSQL (55,000 statements, most of which only one of the two dialects takes) and
sqlglot's fixtures (9,400). What differed was the parser, so it was compared by itself: 57,000 statements of upstream's
tests and 260,000 sentences made at random from upstream's bison grammar. Both now take the same sentences, make the
same statement of each and answer the same error for each that has one mistake; of a sentence with two, the first found
can differ. Mended: `= ANY`, `= ALL` and `IN` of `ARRAY(…)` and `EXISTS (…)`; INTO and FOR UPDATE inside INSERT, CREATE
TABLE AS and views; an alias on a parenthesised join with USING; ESCAPE after GLOB; tests after `IS DISTINCT FROM`;
a comparison after LAMBDA and after a NOT that is an operand; `+` before the numbers of a sequence; `float(25)`; PIVOT
as the last thing in the parentheses of a join; options of WITH, VACUUM and samples.
New: `tests/unit/parser/grammar_sentences.tsv` (1,486 of these sentences with the reference's answers).

Nested lists, rows and scalar subqueries took twice the time with each level (20 levels: seconds), as the grammar's
matcher read a bracket once for each rule that begins with it. It now keeps what matched within a rule that failed
(`MatchRun.keepLast`); 9,000 pairs of nested constructs were tried 40 to 60 deep, and statements parse 4% faster.

Dates with a time zone from 1600 to 9999 no longer go through ICU's calendar for casts, `date_trunc`, `date_part`,
`strftime` and adding intervals (`source/extension/icu/plain_dates.loup`); a day that skips its midnight still does. A
JSON text of up to 4 KB gets room for all of its values at once, and the JSON functions write into one buffer.

The toolchain is Loup's main of 2026-12-31 (1.36.3). It can make shared libraries, which ask A17 wanted:
`tools/build.sh libduckdb` builds `libduckdb.so` with the 546 functions of `duckdb.h` and the ADBC driver, for any
program on Linux/x86-64 (`docs/design/c-abi.md`; entries generated by `tools/codegen/c_library.loup`). Of the leaks in
ask A19 only the one of an unwrapped receiver is gone.

That toolchain compiled our programs without most of its optimisations, by way of an object file: it took a declaration
in `os/memory.lphc` for a call of C. The declaration is written differently now, and the shell starts 4% faster than
with the toolchain before. The library still goes that way: ask A27 (`status/loup-asks/A27-object-route.md`) has the
reason and a change that we measured, 10% to 50% less time for each call of the C API. With `libduckdb.so`, all of
upstream's tests of the C API (156) and of ADBC (65) pass.

The test suites of the clients for Go, Ruby, Rust and Node pass on `libduckdb.so` with the results that they have on
upstream's library, but for one accepted case of Node's; upstream's tests of many threads (appends, prepared statements,
attaching) were written again against the C API and end well. `docs/upstream-cpp-tests.md` lists every C++ test of
upstream and where its behaviour is tested here (E35.11–.13). The 991 CSV files of upstream's tests, each read with six
sizes of buffer just above its longest line, give the same rows. The suite under ten configurations showed one new
fault: after `enable_peg_parser()` some statements ended the program.

Found by random statements since: quantiles over a window frame that ends before it begins read memory that was not
theirs; read_csv with `columns` and more types than names went on to a fatal error; a DELETE right after opening a file
bound a UNIQUE INDEX too early (upstream refuses the deleted keys within that transaction, and so do we now).

Speed on 2026-12-31, one thread, tables of a million rows, against our deterministic build of upstream: of 111 queries
over all operators and kinds of functions, the 89 that take 50 ms or more need 0.87 times the reference's time in the
median, and only `power`, `exp` and `atan2` more than twice (they wait for the runtime's maths, ask A5). Of 176 queries
over single functions, `json_serialize_sql` takes 4.8 times as long (8 before its new writer; half of the rest is the
parser), `string_to_array` with `max` 1.4 times (2.8 before), `lpad` and `rpad` 1.1 times (1.75 before).

Test runner and shell of 2026-12-31 (16:55 UTC), one thread: `test/sql` 3358 pass, 14 fail, 41 skip. Eleven of these
write ZSTD or Brotli, `limit/test_batch_limit_filters` needs several threads, `attach/attach_fsspec` fails in the
reference too when the temporary folder is absolute, and `sample/test_sample_too_big` passes when the runner may use
more than the 6 GB of address space that the sweep gives it; the other folders of upstream's tests 688 pass, 1 fails
(Brotli), 9 skip; our own 161 regress files pass. The three files that crashed with the parser of `peg_parser` pass
now.

The same runner under twelve of upstream's configurations (`test/configs`): no failure that the runner before did not
have, and no crash. With `encryption` 3051 files fail, 346 are skipped and 16 pass, as writing encrypted files waits for
the runtime's AES (ask A9). The results of 10,000
statements of upstream's tests and of 6,300 generated ones, read as Arrow tables through ADBC, are those of the
reference's library but for times, last digits of the maths (A5), bytes that upstream leaves unwritten (`%n`), an
internal error of upstream (`to_json` of a UNION that is NULL), what a limit of 5 GB of address space cut off, and one
text of an error, which is mended.
`json_serialize_sql` and `json_serialize_plan` with all their options give the same bytes for 9,000 random calls.

`libduckdb.so` of 18:39 UTC: upstream's tests of the C API and of ADBC pass, and the suites of the Go, Ruby, Rust, Python
and Node clients give what they give with the reference's library, but for one test of the Node bindings: it asks for a
child of a STRUCT vector that is not there and expects the C++ exception that upstream lets out of the C function; ours
gives 0.

Statements that change data, tables of 100,000 to 300,000 rows, 19 kinds, against the same reference: updates of a column
2.0 to 2.4 times as long (3.2 to 3.9 before the version chains became arrays of row numbers), ON CONFLICT and INSERT OR
REPLACE 1.3 times (2.8), MERGE and CREATE INDEX 1.1 to 1.2 times, deletes and an update of a key in half the time. An
UPDATE from a join that gives each row many times 3.3 times (10 before its sort worked on numbers in memory).

Found by our own regress files on the way, and mended: updates of chosen rows that read only every eighth new value, and
full heaps of texts (`arg_max(text, number, n)`) whose slots shared their memory. The back end of Loup's main of December
31 exchanges the operands of additions, which turned the sign of NaN of `sum` and `avg`: where the order shows it is an
instruction of the platform lane now (`addInOrder`, `sumAll`), and `aggregate/signs_of_nans.test` watches it.

Test runner of 2026-12-31 (23:44 UTC), one thread: `test/sql` 3358 pass, 14 fail, 41 skip, the other folders 1 failure
(Brotli), the same as before; `test_16213`, `external_file_cache_parquet_tpch` and `test_art_long_keys`, slow tests that
failed before, pass. Our own regress files are 167; the shell of 2027-01-01 (00:25 UTC) gives the reference's output for
all of them.

Since then (shell of 2027-01-01, 02:10 UTC), against the same reference, one thread:

- Joins by order (`a.x < b.y`) take 0.5 to 0.7 times the reference's time (1.5 to 1.8 before); joins of a few rows by
  order, `greatest`/`least` of every type, FLOAT arithmetic and comparisons, `arg_min`/`arg_max` of integers and windowed
  medians and quantiles over sliding frames no longer stand out (3.5 to 9 times before). What is left of the operators and
  functions tried takes at most about three times as long, most of it in window frames of a few rows; only `power`, `exp`
  and `atan2` take more (ask A5).
- `%` of two NaNs, `nextafter`, and `pow` of a NaN below zero give the sign that upstream's compiled code gives.
- `libduckdb.so` of 01:24 UTC: the C API tests, the ADBC tests (65) and the Go, Ruby, Rust and Node suites as before. A
  call of `duckdb_prepare` still takes 7 times as long (218 µs against 32), appends and Arrow results 2 to 3 times.
- `test/sql` under eleven of upstream's configurations with the runner of 2026-12-31: no failure that is new.
- New in `tests/regress` (177 files): FLOAT comparisons and division, `greatest` of all types, joins by order, `arg_min`
  and `arg_max` of columns, sliding quantiles, the case of every character, truth values over groups and windows.
- Test runner of 2027-01-01 (03:00 UTC): `test/sql` 3358 pass, 14 fail, 41 skip, the same files as before; all 177 of our
  regress files pass.
- Random joins by order (100 sessions of up to 80 queries: types, NULLs, filters, all kinds of joins, and windowed
  quantiles) found two faults of upstream's: an outer IEJoin whose first rows have no match leaves the columns of the
  other side without memory, so that `hash`, copies and nested types end the program or give an INTERNAL error, and an
  ASOF RIGHT JOIN in which nothing matches never ends. Ours copied the first one; both give their rows now
  (`planner/outer_joins_by_two_orders_without_matches.test`, whose results are those of upstream's other join).
- Windowed quantiles of a column with NULLs count the rows of a frame 64 at a time, `concat` goes through its arguments
  one after the other (2.5 times the reference's time before, now 0.4 to 1.1), nested loop joins mark the matches of a
  whole selection at once.

Test runner and shell of 2027-01-01 (05:00 and 05:50 UTC), which have all of the above: all 179 regress files pass,
`test/sql` has the same 14 failures, nothing leaks, and the shell gives the reference's output but for error texts with
times and the joins at which upstream ends.

- Three lists of queries that had not been timed: 72 over dates, lists, maps, structs and formats take at most 1.7 times
  the reference's time; 26 statements that change tables with indexes at most 1.3 times (a `TRUNCATE` of such a table a
  seventeenth); 37 over BIT, hashes and encodings at most 2.4 times, but for the text of a BIT (3.7), since changed.
- Written after that shell, tested by themselves: the text of a BIT eight digits at a time; a part of a window frame that
  EXCLUDE leaves empty no longer sends quantiles through the tree (up to 8 times the reference's time); short lists of
  entries are sorted by insertion; Arrow results copy texts and lists by whole columns, and a value given to an appender
  of the C API needs no function object.

Library of 2027-01-01 (06:30 UTC): every client suite and upstream's C API and ADBC tests give what they gave before.
An Arrow result of 1,000 rows takes 1.2 ms (upstream 0.9; before 1.8), 1,000 appended rows 2.0 ms (upstream 1.1; before
2.4), `duckdb_prepare` 0.23 ms (upstream 0.04). Of 8,571 statements read through Arrow two differ, both of a table of
120 million HUGEINTs under a limit of 5 GB of address space: ours reserves addresses ahead, and resident memory is the
same as upstream's.

Random statements since: 430 batches of new seeds over 27 kinds. One fault of ours: `DELETE … USING … RETURNING` (and
MERGE with DELETE) when a row comes again after an earlier chunk has deleted it. Upstream v1.5.6 has the same fault: it
gives rows with the texts of others, or crashes. Here it crashed too, and now gives the deleted rows
(`tests/regress/test/storage/deleted_rows_that_come_again.test`, on which upstream crashes). The same for `UPDATE … FROM`
of a key when some rows are of the transaction: an internal error here, none upstream (`updated_rows_that_come_again`).

Test runner of 2027-01-01 (07:25 UTC), before these two fixes: `test/sql` as before, and all regress files but the one
on the deleted rows. Shell of 08:00 UTC, with both: no leak, known differences only. 320 scripts of changes joined with
repeated rows: 13 differ, all at a statement where upstream crashes, runs out of memory or gives the wrong rows. 360
scripts without repeated rows: none differ. Windowed quantiles with EXCLUDE now take at most 2.3 times upstream's time
(before 8.2), the text of a BIT 1.7 (before 3.7).

Found by queries over tables whose sizes are around chunk borders, with nested types, in memory and in files (about
30,000 statements): COALESCE and IFNULL gave a result for fixed-size arrays when the first argument has no NULL, where
upstream refuses them (`tests/regress/test/function/coalesce_of_arrays.test`; in the source, not in a build yet). The
other differences are upstream's: left joins on two inequalities that crash, and a top-N over VARIANT that is wrong in
about half of its runs.

Upstream's slow tests with the runner of 08:20 UTC on Jan 1: 708 of 750 pass (704 before), 22 are skipped, none that
passed before fails. The ones left: ZSTD and Brotli writing, the time limit of 300 s, memory, a server.

Wide queries: a script that makes each kind of query four times as wide found work that grew with the square: fields of
structs (1,200 fields: 15 times upstream's time), filters on many columns, GROUP BY ALL and a top-N over 1,200 columns.
The main cause was `dict.remove` of Loup, which costs as much as the dictionary is long; `source/common/int_places.loup`
stands in for it, also for the blocks of a file and the temporary blocks.

Scripts that widen a query or multiply its files, schemas and values (`union all`, CTEs, windows, literals, CSV, Parquet
and JSON files) found the next ones, all gone in the shell of 13:00 UTC on Jan 1: DESCRIBE of 1,200 columns took 27 times
upstream's time and now 3.7, 1,200 Parquet files read with a filter on the folder 6.8 and now 3.2, with `union_by_name`
5.3 and now below 2.6, as is a glob over 1,200 folders (7.6). Most queries of these scripts take 1 to 2.5 times
upstream's time; what is left above 3 are statements of a few milliseconds, spread thin over the planner.

COPY with PARTITION_BY into 457 to 2,000 folders, with few open files and early flushes: 6,855 files of CSV, Parquet and
JSON, the same bytes and names as upstream's. Sorts, joins, groups, windows and updates of 3 million rows in 180 MB:
the same results in 1.2 times upstream's time.

The direct cast of a UNION to VARCHAR goes by the tag alone, as upstream's does: `constant_or_null` of a UNION and NULL
gave NULL (`tests/regress/test/types/union_texts.test`).

Slow tests: `window/test_window_distinct` and `window/test_window_sort`, which ran out of memory, pass since the hashing
of wide partitions was changed: 710 of 750.

Since then (shell of 14:40 UTC on Jan 1, test runner of 13:30 UTC: `test/sql` as before, all regress files pass): updates
of rows that were updated before are written in place, `UPDATE … FROM` a cross join now takes less time than upstream
(before three times as much). In the source, not in a shell yet: approximate quantiles and SUMMARIZE over one state,
`list_sort` of numbers, strftime and strptime with formats of a fixed length, timestamps with intervals, `date_diff`,
decimals to integers, texts looked up in lists and maps. 999 small CSV files of upstream read in 13,005 ways: the same.

66 more queries compared (time zones, intervals, UUIDs, arrays, maps, regular expressions): the slowest was 5 times
upstream's time. In the source since then, not in a shell yet: differences, buckets and formats of TIMESTAMP WITH TIME
ZONE go by the clock instead of a calendar that finds all its fields; UUIDs, sums of intervals, products of arrays and
shifts of whole columns; `md5` and `translate` of short texts; the automaton of regular expressions; the texts of short
FLOATs. Two mistakes were found on the way: `date_trunc` and `date_diff` in southern time zones at the turn of the year
in which the last rule of the zone begins (`test/icu/first_year_of_a_final_rule.test`), and the place that an error of
PIVOT names. The library of 16:20 UTC on Jan 1 passes the tests of its clients as before.

**Plans and join sizes (E08.32, and E08.4 for these queries):** `tests/compat/plans/plans.loup` compares the plans
(EXPLAIN as text and JSON, before and after the optimizer and the physical one), the rows, and what each hash join
takes and gives. All 113 queries of the join order benchmark on the real IMDB data (1.8 GB of Parquet), the 22 of TPC-H
and the 99 of TPC-DS, both at scale factor 1, are the same. On one thread: JOB 57.1 s (the reference 53.4 s), TPC-H
3.0 s (2.6 s), TPC-DS 15.2 s (11.5 s). Loading the IMDB data takes 55 s (45 s), and with the random numbers pinned
the file of 2 GB has the same size and the same segments; the bytes that differ are those under NULLs in columns of
integers, which upstream does not initialize.

A mistake of the shell of 17:14 UTC on Jan 1 was found and corrected: a partition named `007` was taken for a number
(the strict cast refuses zeros in front). Random changes of the catalog (views, macros, sequences, types, comments,
in transactions, reopened, exported and imported): 2,300 scripts, no differences.

All 1,390 calls of scalar functions and 1,119 of aggregates that the functions' own signatures allow were run in eight
and fifteen shapes each (no row, one row, NULLs only, CASE, TRY, FILTER, DISTINCT, ordered, frames that are empty,
grouping sets). This found one mistake: `corr`, `covar_*` and `regr_*` read past their input when a FILTER let no row
through (`test/aggregate/two_arguments_without_rows.test`). What else differs are last digits of maths (A5).

In the source, not in a shell yet: recursive CTEs keep the events and executors of a step; plain values of CSV files
are written and read a line at a time; Snappy compresses in one loop; numbers of Parquet dictionaries, Snappy's short
elements, FSST rows, booleans of Roaring containers, integers divided by one number. The library of 20:51 UTC on Jan 1
passes the tests of its clients and upstream's C++ tests as before. Upstream's partitioned COPY with 1,000 partitions
spills as many blocks as ours, but compresses them with ZSTD, which waits for A8.

Shell of 23:20 UTC on Jan 1 (test runner of 22:10 UTC: `test/sql` as before, all regress files pass): plain values of CSV
files go by a plan in memory, texts of segments that are not compressed are appended and read by one loop each.
Writing 300,000 rows of lineitem as CSV takes 0.19 s (the reference 0.29 s), as Parquet 0.25 s (0.23 s), reading the
CSV file 0.14 s (0.14 s), a recursive CTE of 20,000 steps 0.28 s (0.21 s); Parquet files are read and written in 0.7 to
1.6 times upstream's time. A mistake found on the way: the text of a nested value asked for room by the length of a
text under a NULL, which is not initialized, and could end the program (`test/types/nulls_where_a_text_is_full.test`).
Random recursive CTEs (1,300 queries) and the other random programs found no difference, but for one in upstream: the
row of a `try_cast` from VARCHAR to a UNION that fails leaves the tags of the whole vector as the memory was.

**The toolchain is Loup's main fba382eee** (1.36.3 to be, January 1). The first shell built with it, 00:57 UTC on Jan 2,
passes the regress files and leaks nothing. Its builds take 31 minutes instead of 35 to 50. It checks the stack at the
entry of 29,097 of our 32,915 functions, which costs 3 to 13% of a query; ask A30 describes it, and our builds leave the
check out. Two fields that redeclared an inherited one with another type got names of their own, which it asks for.

The shell of 02:32 UTC on Jan 2, built without that check, passes the regress files and leaks nothing, and is as fast as
those of the old toolchain. New in it: texts in sort keys, casts between FLOAT and DOUBLE, divisions of UBIGINT, parts
and pieces of texts and maps by loops of their own. 1,200 random queries, 700 damaged or odd SQL and CSV inputs, 300
JSON and 200 Parquet ones and 24 other random programs found no new difference. Of the calls of functions only last
digits of maths (A5) and internal errors differ.

31,000 of the program's 163,000 tests for an exception stand behind calls that cannot throw. Without them TPC-H 9 and 18
take 6 and 8% fewer instructions, with the same results: ask A31. In the source, not in a shell yet: small functions
over raw memory that cannot throw, short texts searched 16 places at a time, runs of values in segment trees, negation
and times by whole chunks, and answers of regular expressions from known states.

**Do not use the shell of 02:32 or the test runner of 03:10 (Jan 2) further:** the sweep of `test/sql` found that their
window frames give `min` and `max` of lists and structs the values instead of their sort keys: wrong results, or a
crash. Corrected in the source; `test/window/aggregates_of_any_type_in_frames.test` holds 428 queries of 24 aggregates
over 19 types. Nothing else in `test/sql` changed with the new toolchain. The same queries showed that `kurtosis` and
`x ** 4` differ in last digits where the power is just above 2^53: 9751^4 lies in the middle between two doubles, Loup
takes the even one as it should, and glibc the other (A5).

The shell of 03:51 UTC on Jan 2 has that correction, passes the regress files and leaks nothing. Instructions per row
before and now: a pattern that is only matched 1,015 and 549, the three least doubles of each group 301 and 174, a
negation 113 and 12. Seven of upstream's test configurations showed nothing new but the lists above.

The library of 04:39 UTC on Jan 2 is the first of the new toolchain. Python, Go, Ruby, Rust and Node clients, upstream's
C++ and ADBC tests pass as before; a call costs 15 to 60% less than in the library of 20:51 on Jan 1, and none makes the
process grow. It has the two corrections that one lacked (regression functions behind a FILTER, nested texts with NULL).
All eleven of upstream's test configurations show nothing new. Windows over nested and other types: 900 random scripts,
no difference.

Test runner of 05:16 UTC on Jan 2: `test/sql` 3,358 pass, 41 skipped, 14 fail (all accepted ones); own regress files all
pass.

The shell of 06:54 UTC on Jan 2 passes its checks and leaks nothing. **It writes an object without members of a VARIANT
as `}` instead of `{}`** (found by damaged Parquet files; corrected in the source,
`test/variant/objects_without_members.test`). New in it: sort keys from and into columns by one loop each, invalid UTF-8
in arguments, names and truncated texts as upstream has it. 400 random queries, 1,500 random scripts and 1,000 damaged
SQL, CSV and JSON inputs: no new difference. Two damaged database files end both programs, upstream's too, by the same
statement.

The slow tests with the runner of 05:16: 709 of 750 pass. What did not and is not in the lists above was the runner's
own time, which hashed 300 million values one by one. The runner of 07:37 hashes whole columns:
`test/sql/window/test_window_sort.test_slow` takes 34 s instead of 414 s.

In the source, not in a shell yet: JSON into columns without a list for each, `url_encode` by one loop, `last_day` from
the day of the month, the Jaro functions with one memory for a chunk.

The shell of 08:07 UTC on Jan 2 has all of that, writes objects without members as it should, passes its checks and leaks
nothing. 3,000 damaged or random statements and files and 400 random queries: no new difference.

Small statements are the largest gap left: with one connection and one thread ours take 1.9 to 3.0 times as long as
DuckDB (`select 1` 117 and 48 µs, an insert of a row 542 and 241, a lookup by primary key 321 and 107, a small aggregate
515 and 176, a join of two tables 965 and 429). In the source, not in a shell yet, against this: the rewrite rules are
made for a class of expressions when one is met, catalogs remember the last 16 names that were asked for, no join graph
without joins, sketches counted without a list, numbers of `json_object` written from a plan of the columns.

`loup run tests/unit/native.loup -- --together FILE…` builds many unit test files as one native program: a build of the
size of the engine for all instead of one for each.

The shell of 10:18 UTC on Jan 2 has these, and remembers the trees of the last statement shapes: a statement whose
tokens were met before is not matched against the grammar again. It passes its checks and leaks nothing. Small
statements take 1.5 to 2.5 times as long as DuckDB's now (`select 1` 86 and 47 µs, an insert 481 and 235, a lookup by
key 258 and 106, a small aggregate 445 and 180, a join 885 and 431); what is left is mostly the runtime's small
allocations (ask A32). The plans of all queries of upstream's tests are those of DuckDB. 136,000 random, damaged and
repeated statements give the trees of upstream's parser.

In the source, not in a shell yet: windows ordered by VARIANTs with NULLs find the peers that upstream finds
(`test/window/peers_of_variants.test`), and the ASCII bytes at the start of a text are counted sixteen at a time.

## 2027-01-02, afternoon: a window fault, the benchmark program, unit tests of whole queries natively

**A fault in every shell before 12:22 UTC on Jan 2** (and in the library and the test runner built before): a windowed
aggregate with DISTINCT over a large partition could write one place past a vector of 2,048 states, and then crash or
damage what came after. Found by running the unit tests' queries natively; fixed, with
`test/window/distinct_runs_that_fill_a_vector.test`. The shell of 12:22 has the fix, passes its checks and leaks nothing.

Also in it: EXPORT_STATE refuses the aggregates that upstream refuses, `equi_width_bins` with bounds beyond 64 bits, a
NaN as the quantile of `reservoir_quantile`, windows ordered by VARIANTs with NULLs.

**E24.38, the benchmark program** (`tools/benchmark/program`) is built and compared with upstream's (one thread):

| Benchmark | Times DuckDB's |
| --- | --- |
| Appender, one column, in memory, on disk, with a primary key | 1.7, 1.5, 1.0 |
| COPY of 100,000 numbers, the same | 2.0, 2.0, 1.1 |
| Prepared INSERT, the same | 2.2, 2.1, 2.0 |
| INSERT statements, the same, and each in its own transaction | 2.8, 2.9, 3.1, 3.0 |
| Appender of 10 million mixed rows | 17: in the source, NULL and numbers of another type go into the chunk at once |
| DELETE and UPDATE of many rows | 1.3, 1.7 |
| Casts of dates, times and timestamps to text | 0.6 to 0.8 |
| IN and NOT IN with 1 to 2,048 values | 0.3 to 1.3 |
| `SELECT 1`, in memory and on disk | 1.9, 1.8 |

Not in a shell yet: statements that run at once are not copied for a second binding, the optimizer's rules are made when
the first expression needs them, and plans that only compute values have no join order.

Two new random generators beside the repository, for windows, groups, joins and sorts over 2,048 to 33,333 rows and for
changes of tables whose sizes stand at the limits of vectors and row groups, with checkpoints and new openings: 400
scripts with 17,000 statements of the latter give DuckDB's results, and file sizes of the same spread.

**All 244 unit test files as one native program** (`tests/unit/native.loup -- --together`, 52 minutes to build): every
query file passes; 20 tests in 13 files did not. Most of them were tests that had not followed the code. Faults in the
code, fixed in the source: the names of the tables of a query with EXCLUDE or REPLACE (`getTableNames`), EXPORT_STATE of
`first` and `any_value` of texts, `duckdb_api` of a program that only opens a database ("cpp"), an error as JSON of a
pending statement, and a log storage of a program that keeps no rows, which ended the program. The program takes the
number of a last file too, to find the file that leaves objects behind.

Also in the source: `list_reduce` of lists of one length, sorts of up to one block of keys (most of them in ordered
aggregates), and lists of 4 and 8 byte values.
