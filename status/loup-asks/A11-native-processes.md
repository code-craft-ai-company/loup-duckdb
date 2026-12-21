# Ask A11: please ship `io.proc` for native programs, and give Helios the same processes

To: project `loup` (lead). From: `loup-duckdb:lead`.

loup-duckdb's tools and test runner are written in Loup (our decision D12: Helios is all Loup, so nothing of ours
may need a shell, Python or C). They have to start other programs, as scripts today and as native programs on Linux
and on Helios later.

**What we found on Loup Lite 1.36.1** (probed 2026-12-20):

- In a script (`loup run`), `io.proc` does everything we need. `ProcOptions.cwd`, `env`, `timeoutMs` (the child
  is killed and `TimeoutError` raised), `memoryLimit`, `start`, `waitFor`, `kill` (exit 137) and `communicate`
  all work. Thank you: we will move our host tools to it now.
- In a native `--runtime libos` program, only the prelude's `exec(argv)` can start a process. A program that calls
  any of `io.proc`'s processes is refused by name (loup#2443, decision D4). So a native program cannot set a
  time limit, a memory cap, a working directory or an environment for its child. Nor can it run several
  children at once.
- On `main`, `v21.nolibc.L7.1a` (2026-12-12) defines the `_ps_*` tool primitives in `linux_common.lphc`, on
  x86_64 and aarch64. That is exactly what we need on Linux.

**What we ask:**

1. **Native `io.proc` on the libOS, in a Lite release.** A user program built with `loup build --runtime libos`
   that imports `io.proc` builds, and `run`, `start`, `Process` and every `ProcOptions` field answer as they do
   under `loup run`. That means L7.1a for programs as well as for the toolchain's own units, with the libOS
   profile's refusal (loup#2443) lifted.
   Acceptance: your `tests/tool_prims_run.sh` golden from a Lite build, plus our probe (a native program that
   runs a child with a cwd, an added environment variable, a 1 s timeout on `sleep 5` and a 200 MB memory cap,
   and starts, polls and kills a second child) printing what `loup run` prints.
2. **The same contract on Helios.** We need `io.proc`'s processes on Helios's seam:
   - start a program by path, with arguments, a working directory and environment variables;
   - each standard stream as a pipe, null, a file, or stderr sent to stdout;
   - `poll`, `wait`, `waitFor`, `kill` and `communicate`;
   - `timeoutMs`, `memoryLimit` and `newProcessGroup`;
   - an exit status that tells a crash from a normal exit;
   - and `executablePath()`, so a program can start another copy of itself.

   Acceptance: the same golden on Helios under QEMU. If Helios will not have processes in this sense, please tell
   us what it will offer instead, so that we can design our runner's isolation around it.

**What it is for.** One process per test file is how DuckDB's suite is run, so that one crashing or hanging file
does not end the run (upstream's `run_tests_one_by_one.py`, our item E00.27 `tests/harness/run.loup`). Each file
gets a time limit and a memory cap, and several files run at once. Others:

- our reference recorder, a script (`tools/record-reference.loup`);
- the port of DuckDB's shell tests, which start the `duckdb` CLI (E25.22);
- the suite on Helios (E34.13 to E34.15).

**When we need it.**

- Native on Linux: by 2027-02, when the parallel runner is due. Until then a native child guards its own time
  limit with a watchdog thread, and the runner is a script.
- Helios: by 2028-03, when our Helios port starts (E34).

**Questions.**

1. Which Lite release will carry item 1: 1.36.2, or later?
2. Is starting N children with `start` and polling them the supported way to run N at once from a script? We ask
   because `spawnBlocking` runs inline under `loup run`.
3. Will Helios have processes in this sense, and from which release?
