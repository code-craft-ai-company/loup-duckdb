# The sqllogictest runner (E00.10)

The Loup runner that runs upstream's test files (`third_party/duckdb-1.5.6/test`, 4,870 files) in place, against
loup-duckdb and, for its own validation, against the reference build. It ports `test/sqlite/` (4,509 lines of C++)
and replaces Catch (`third_party/catch`): the runner is its own driver and reporter.

Code: `tests/harness/sqllogictest/` (imported as `sqllogictest.<module>`; `tools/env.sh` puts `tests/harness` on
`LOUPPATH`). The engine interface is `tests/harness/sqllogictest/backend.loup`.

## 1. The observation the design rests on

A test file's control flow never depends on what a query returns. Loops and `foreach` iterate over literals and
the runner's token sets (`<compression>`, `<all_types_columns>`, ...); `skipif`/`onlyif` test the engine name or a
loop variable (`onlyif col=union` before `continue`); `mode`, `halt`, `hash-threshold`, `set` and `tags` are read
from the file. Only three things come from the engine, and none of them branches:

- a statement's or query's outcome, which decides the verdict (the first failure ends the file);
- `require`, which either lets the file go on or skips the rest of it;
- `restart`'s force-reload check (CanRestart), which the engine side decides.

So the runner works in two phases:

1. **Expand**: read and tokenize the file (E00.11), apply substitutions (E00.13), unroll loops (E00.19), drop what
   skipif/onlyif/mode exclude (E00.18), and produce a list of `EngineCommand`s, each with its source line, plus a
   parallel list of the expectations to check (statement ok/error/maybe, query header, expected values, labels).
2. **Run and compare**: hand the commands to a `Backend`, which yields one `Outcome` per command in order. The
   runner compares each outcome as it arrives (E00.14-E00.17) and closes the stream at the first failure, a
   `Missing` requirement, or an ignored error message (`HTTP`, `Unable to connect`), exactly where upstream stops.

## 2. The engine interface

`backend.loup` defines it; `stub_backend.loup` implements it for the runner's own unit tests.

| Type | What it is | Upstream |
|---|---|---|
| `EngineCommand` | `Open`, `Query` (named connection, SQL), `Require`, `Restart`, `Reconnect`, `Sleep`, `Unzip`, `Concurrent` | `LoadDatabase`, `Command::ExecuteQuery`, `CheckRequire`, `Restart`, `Reconnect`, ... |
| `Outcome` | `Ran(QueryOutcome)`, `Done`, `Missing(reason)`, `ConcurrentRan(iteration, failure)`, `Crashed(detail)` | |
| `QueryOutcome` | column names, column types, row-major values cast to VARCHAR by the engine (`None` is NULL), or an `EngineError` | `MaterializedQueryResult` as `result_helper.cpp` reads it |
| `EngineError` | kind (ExceptionTypeToString), message (what `statement error` matches), text (the result's `ToString()`, what `<REGEX>:` matches) | `ErrorData` |
| `FileContext` | file path, per-file test directory, config options, `originalSqliteTest` (floats and decimals cast to BIGINT) | `SQLLogicTestRunner` fields |
| `Backend.run(ctx, commands)` | returns an `OutcomeStream` (`next()`, `close()`) | |

The engine does the VARCHAR cast, not the runner: upstream renders each value with
`Value::CastAs(VARCHAR).ToString()` (and the BIGINT cast for the sqlite tests), so the rendering of every type is
the engine's own and is tested by these files too. The runner then applies upstream's rules on top (NULL,
`(empty)`, booleans as 1/0, `\0` for NUL bytes), and computes hashes (MD5, E00.46) and sort modes (E00.16).

## 3. The two backends

**In-process loup-duckdb (E24)**, `tests/harness/backend/engine.loup`. Runs each command when its outcome is asked
for, on the E24 Connection API: a `DuckDB` instance opened with the file's config, connections by name created on
first use, `Query` with FORCE_MATERIALIZED as upstream does, `Restart` keeping what upstream keeps. Nothing runs
past the first failure.

**Reference build (E00.28)**, `tests/harness/backend/reference.loup`, used to validate the runner before the engine
exists. No C++ is written for it (D12: everything loup-duckdb needs is Loup code; the reference build is
upstream's own, unchanged, and only ever runs on a development host). A Loup program cannot link the C++ library
(D2: no FFI), and in Loup 1.36.1 the only native way to run a process is the prelude's `exec(argv)`: run it, wait,
capture its output and exit code. A native program that calls any of `io.proc`'s processes, even plain
`io.proc.run`, is refused by name: they are not in the libOS profile (loup#2443, Loup decision D4; Loup's `main`
defines them on Linux since L7.1a, not yet released; ask A11). Under `loup run` all of `io.proc` works. Probed on 2026-12-20 with a native libOS program: `exec` (also of `executablePath()`, the runner
itself), `env(name)`, the `io.fs` calls and `/usr/bin/timeout` as a wrapper all work; `system.env.get` and
`system.env.cwd` do not build. So the reference backend drives upstream's own binaries:

- **verdicts** come from upstream's `unittest`, run per file (the E00.8 baseline): pass, skip with its reason, or
  fail. They are the target for both the runner and the engine;
- **outcomes**, for checking the runner's statement and query logic, cannot come from the reference `duckdb`
  CLI. Studied on 2026-12-20 (tools/shell, v1.5.6) and set aside: errors go to stderr with nothing that ties them
  to a command (the `.log` command opens a file nothing writes to, and an error-raising marker statement would
  abort the test's open transaction); no row mode reports column types, which the runner needs for its numeric
  and boolean comparisons (result_helper.cpp casts both sides to the column's type, through the engine, only when
  the strings differ, so a batch run cannot do it afterwards); and the CLI has one connection and no restart;
- so outcomes are recorded from upstream's own runner instead (E00.49): in `mode output_result`
  (sqllogic_test_logger.cpp OutputResult) it prints, for every query, the column names, the types and every value
  rendered through the engine's VARCHAR cast. Copies of the test files with that mode switched on are run by the
  reference build from its own copy of the source tree (`$LOUP_DUCKDB_SCRATCH/reference/src-deterministic`, never
  `third_party/`), and the result is stored as data. A replay backend (`tests/harness/backend/reference.loup`) serves
  those outcomes to the runner. The numeric comparison, which needs the engine's casts, is approximated there in
  Loup (integers and decimals exactly, FLOAT and DOUBLE under ApproxEqual); the Loup engine does it exactly. Files with concurrent loops cannot be replayed (the Loup engine runs them, each iteration in a thread): their threads
  print interleaved (a header, then another thread's header, then a result), so a result cannot be tied to its
  command. They are checked on the Loup engine only.

The runner is checked twice: its statement, query and comparison logic against the replayed outcomes (unit
fixtures first, then whole directories), and its verdicts on the Loup engine against the baseline once E24 runs
files, where every difference is triaged as a runner or an engine bug. The replay reads only files, so it works
anywhere Loup runs (Helios is all Loup, D12).

## 4. Processes and isolation

One process per test file, as upstream's `run_tests_one_by_one.py` does, so a crash or hang in one file does not
end the run. `tests/harness/run.loup` (E00.27) runs N files at a time, each file in a thread that calls
`exec([runner, --file, path, ...])` and waits. The child writes its verdict as one JSON line.

Timeouts and memory caps come from `io.proc`: `start` with `ProcOptions.cwd`, `env`, `timeoutMs` (the child is
killed and `TimeoutError` raised) and `memoryLimit`. Probed on 1.36.1 under `loup run`: all of them work, and
`kill` answers 137. A script runs N children at once by starting N and polling them (`spawnBlocking` runs inline
under `loup run`). Natively, 1.36.1 has only `exec`, so until ask A11 is shipped (E36.39):

- `run.loup` and the recorder (E00.8, E00.49) are scripts and use `io.proc`;
- each native child also starts a watchdog thread that ends the process (`exit`) after the file's time limit,
  with a `timeout` verdict written first, so a hang in the Loup engine is reported by the child itself.

Concurrent loops (E00.20) run inside the child, on threads with fresh connections, as upstream does.

## 5. Where things live

| Module | Item | Ports |
|---|---|---|
| `sqllogictest/backend.loup` | E00.10 | the engine interface |
| `sqllogictest/parser.loup` | E00.11 | `sqllogic_parser.cpp` |
| `sqllogictest/discover.loup` | E00.12 | `test_sqllogictest.cpp`, `unittest.cpp` |
| `sqllogictest/env.loup` | E00.13 | `test_helpers.cpp`, `test_config.cpp` |
| `sqllogictest/statement.loup`, `query.loup`, `compare.loup` | E00.14-E00.17 | `sqllogic_command.cpp`, `result_helper.cpp` |
| `sqllogictest/expand.loup` | E00.18, E00.19, E00.21 | `sqllogic_test_runner.cpp` (ExecuteFile) |
| `sqllogictest/concurrent.loup`, `lifecycle.loup` | E00.20, E00.22 | `sqllogic_command.cpp` |
| `sqllogictest/logger.loup` | E00.26 | `sqllogic_test_logger.cpp` |
| `backend/engine.loup`, `backend/reference.loup` | E24, E00.28 | |
| `run.loup`, `run_child.loup`, `child/` | E00.27; `--check` is E00.28 | `scripts/run_tests_one_by_one.py` |

## 6. Open points for review

1. Settled 2026-12-20: no C++ reference driver (D12). Verdicts come from upstream's own `unittest`, outcomes from
   its runner's `output_result` mode, replayed from a recording (section 3); the `duckdb` CLI was studied and set
   aside.
2. Settled 2026-12-20: processes through `io.proc` (section 4). Scripts use it now; native programs and Helios
   wait for ask A11 (`status/loup-asks/A11-native-processes.md`, E36.39).
