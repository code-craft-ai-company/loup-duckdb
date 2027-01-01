# Tests

| Directory | Contents | How it runs |
| --- | --- | --- |
| `unit/` | Loup unit tests (`*_test.lpscr`, arg-less `func test_*()`) | `tools/test.sh` |
| `harness/` | the Loup sqllogictest runner (epic E00; port of upstream `test/sqlite`) | runs upstream test files in place |
| `harness/run.loup` | the suite, one process per file | `loup run tests/harness/run.loup -- --engine loup [SPEC]` |
| `regress/` | our own `.test` files: what the random tests and the fuzzer found (E35.14) | `loup run tests/harness/run.loup -- --regress` |
| `compat/` | the reference's verdicts, ours (`results.tsv`) and dated scoreboards | `loup run tests/compat/scoreboard.loup --` |
| `compat/perf/` | how long upstream's benchmarks take, ours and the reference | `loup run tests/compat/perf/perf.loup -- --reference PROGRAM benchmark/micro` |
| `compat/plans/` | plans, rows and join sizes of TPC-H, TPC-DS and the join order benchmark, ours and the reference (E08.4, E08.32) | `loup run tests/compat/plans/plans.loup -- --reference PROGRAM --database FILE --make tpch:1 tpch` |
| `compat/bwc/` | plans that older releases of DuckDB wrote, run here | `loup run tests/compat/bwc/bwc.loup -- --recorded DIR --version vX.Y.Z` |
| `shell/` | upstream's 392 tests of the shell, recorded with the reference (E25.22) | `loup run tests/shell/run.loup -- --work NEWDIR` |
| `shell/terminal/` | the line editor on a pseudo-terminal: 33 sessions recorded with the reference (E25.18) | `cd tests/shell/terminal; loup build --runtime libos -o ../../../build/terminal`, then `build/terminal --ours build/duckdb --work NEWDIR` |
| `compat/perf/shell.loup` | how long the shell takes to start, to draw, to export and to import (E25.20) | `loup run tests/compat/perf/shell.loup -- --reference PROGRAM` |
| `leak/shell_session.txt` | the statements of a long session of the shell, which must leave nothing behind (E25.21) | `loup run tools/leakcheck/shell_session.loup` |
| `leak/` | statements whose memory is counted | `loup run tools/leakcheck/leakcheck.loup --` |
| `harness/memory_leaks.loup` | upstream's memory leak tests, and rounds of connections, statements, interrupted queries and reopened databases (E24.39); with `--rounds N` a list of test files in one process (E35.24) | the test program: `PROGRAM --memory-leak-tests "*" 10000 DIR` |

`loup run tools/ci.loup --` runs everything: build, generated modules, unit tests (interpreted, and those of the
platform layer natively too), and the suite against the last scoreboard. It is what the state of main means (E00.4).

The upstream suite is `third_party/duckdb-1.5.6/test` (4,870 `.test`/`.test_slow` files), with its data in
`third_party/duckdb-1.5.6/data`. It is never copied or edited: `tools/fetch-upstream.sh` fails if the clone has
local changes.

A file of `regress/` must pass on the reference too: `cd tests/regress`, then upstream's `unittest --test-dir $PWD
"test/…"`.

`compat/bwc/bwc.loup` compares what our engine gives for the plans of an older release with what the reference gave.
`--again DIR` names a second run of the reference: lines in which it differs from itself are left out.
`compat/bwc/accepted.tsv` lists the tests that still differ for a reason outside of the engine, with the reason.

`shell/recorded` has every run of the shell that upstream's pytest files make (`tools/shell/tests`): what goes in and
what the reference wrote. `shell/run.loup` does them again with our shell and compares the bytes; its header describes
the format. The recording was made by running pytest with a program in place of the shell that passed everything on to
the reference.
