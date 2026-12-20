"""E34 Helios port: platform backend, CLI and the suite on Helios (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E34', "title": 'E34 Helios port: platform backend, CLI and the suite on Helios',
    "start": '2028-03-06', "end": '2028-11-30',
    "segments": [
        {"key": 'E34.s1', "title": 'Design, build profile and Helios asks', "items": [
            ('E34.1', 'Design: mapping the platform layer onto Helios user programs', T, 'p1',
             'Loup: source/platform/helios/. '
             'A design note from helios/CLAUDE.md and helios/specs/USERSPACE.md. loup-duckdb on Helios is a '
             'host.native-class user program over the Helios platform target and the Layer-5 runtime (runtime.* '
             'over the capability syscall ABI). Map each source/platform service (E01): files through the VFS and '
             'HeliosFS reached only through namespace capabilities (no ambient paths: the database directory, '
             'temp_directory, the test tree and DATA_DIR must be granted at launch), the heap, threads, clocks, '
             'entropy, argv/env/cwd, and the structured console with its PTY adapter for the shell. List per '
             'service what exists, what is missing (asks, E34.5) and the workaround. '
             'Depends on: E01. '
             'Done when: the note is reviewed and the capability matrix of E01 has a Helios column.'),
            ('E34.2', 'Thread hosts: the globals rule audit and lint', T, 'p1',
             'Loup: tools/lint/thread_globals.py. '
             'On Helios the Loup toolchain zero-initialises every module global in the @entry prologue and a '
             'ring-3 thread starts at the process entry, so starting a TaskScheduler worker resets every module '
             'global of the process (USERSPACE.md, the globals rule for thread hosts). Inventory every module '
             '`var` in source/ (function registries, settings tables, caches, the default allocator, '
             'logging), and add a lint like Helios\'s check-user-tools.py T6 that fails on a new one. The '
             'Tier-2 Loup ask (an @entry attribute or image-initialised globals) is tracked with Helios. '
             'Depends on: E34.1. '
             'Done when: the inventory is complete and the lint runs in CI.'),
            ('E34.3', 'If the globals ask is not delivered: module state in a heap-anchored context', F, 'p3',
             'Loup: source/platform/helios/process_state.loup. '
             'If the Tier-2 Loup ask is declined or late: move every module global found by E34.2 into one '
             'heap-allocated process state reached through a word the runtime keeps per process (the pattern '
             'Helios\'s hsh uses), or into caches whose zero means "recompute"; the host build keeps plain '
             'globals behind the same accessor. '
             'Depends on: E34.2. '
             'Done when: a 16-thread TPC-H Q1 run on Helios gives the host answer.'),
            ('E34.4', 'Helios build profile', T, 'p1',
             'Loup: build/helios. '
             'Build profile for the engine, the shell and the sqllogictest runner on the Helios platform target '
             'with the llbe toolchain (Helios ships no clang or C compiler): no libc, no C imports, statically '
             'linked extensions (D7); package layout under /pkg with a manifest that requests the capabilities '
             'of E34.1. '
             'Depends on: E34.1. '
             'Done when: the build links and a test entry point boots under QEMU.'),
            ('E34.5', 'Helios asks: file and track', T, 'p1',
             'Loup: docs/helios-asks.md. '
             'File what the platform layer needs and Helios lacks as GitHub issues in the helios repository '
             'labelled `Loup Ask` (not through Link-AI), and track them with its asks report: byte-range or '
             'whole-file advisory locks (DuckDB takes F_SETLK read/write locks on database files), durable sync '
             'of file data and of directory entries after rename, positional reads and writes on files over '
             '4 GiB, truncate, physical memory and CPU count queries, a monotonic clock with microsecond '
             'resolution, an entropy source, a configured time zone, and console interrupt delivery. '
             'Depends on: E34.1. '
             'Done when: every ask is answered or has a p3 workaround item here.'),
        ]},
        {"key": 'E34.s2', "title": 'Helios platform backend', "items": [
            ('E34.6', 'Helios backend: files and directories', F, 'p1',
             'Loup: source/platform/helios/file_system.loup. '
             'The E01 FileSystem on Helios: open with create/truncate/append flags, pread and pwrite, file size '
             'and modification time, truncate, sync, remove, rename, mkdir and directory listing for glob, '
             'paths resolved inside the granted namespace capabilities, home directory for ~/.duckdbrc and the '
             'default temp_directory (<db>.tmp) inside the granted directory, and the reference error messages '
             'for missing files and permission failures. '
             'Depends on: E34.4, E01. '
             'Done when: the platform unit tests (E01) pass on Helios.'),
            ('E34.7', 'Helios backend: file locking', F, 'p1',
             'Loup: source/platform/helios/file_lock.loup. '
             'The read and write locks DuckDB takes on database files (shared for READ_ONLY attach, exclusive '
             'otherwise) with the reference "Could not set lock on file" error naming the conflicting holder, on '
             'the Helios lock primitive from E34.5. '
             'Depends on: E34.6. '
             'Done when: two processes attaching one database on Helios behave as on the host.'),
            ('E34.8', 'If the Helios ask for file locks is declined: lock files', F, 'p3',
             'Loup: source/platform/helios/file_lock.loup. '
             'If the Helios ask for file locks is declined: an exclusive-create lock file next to the database '
             'holding the owner\'s process id, with stale-lock recovery when that process no longer exists; '
             'shared readers documented as unsupported on Helios. '
             'Depends on: E34.7. '
             'Done when: the two-process test of E34.7 gives the reference result for writers.'),
            ('E34.9', 'Helios backend: memory', F, 'p1',
             'Loup: source/platform/helios/memory.loup. '
             'The E01 allocator on the Helios heap: large aligned block allocations for the buffer manager (block '
             'size 256 KiB by default), release of freed memory to the kernel (the reference trims through its '
             'allocator), the physical memory query behind the default memory_limit (80 percent of RAM) and the '
             'out-of-memory error path. '
             'Depends on: E34.4, E01. '
             'Done when: a query that spills under memory_limit=\'100MB\' runs on Helios and memory returns '
             'to the baseline after it.'),
            ('E34.10', 'Helios backend: threads and synchronization', F, 'p1',
             'Loup: source/platform/helios/threads.loup. '
             'Worker threads for the TaskScheduler on the Helios scheduler, mutexes, condition variables, the '
             'lightweight semaphore, sleep and yield, thread ids, and the CPU count behind the default threads '
             'setting; respecting E34.2 or E34.3 for every thread start. '
             'Depends on: E34.2, E01. '
             'Done when: the parallel tests of tests/unit/platform pass on Helios with 1, 4 and 16 threads.'),
            ('E34.11', 'Helios backend: clocks, time zone, entropy and environment', F, 'p1',
             'Loup: source/platform/helios/system.loup. '
             'Wall clock for current_timestamp and file times, a monotonic clock for the profiler and progress '
             'bar, the default TimeZone (Helios has no /etc/localtime: a configured zone or UTC, used by E31), '
             'entropy for random(), uuid() and crypto (E33), argv, environment variables (HOME, TZ, DuckDB '
             'variables), exit codes and interrupt delivery to the running query. '
             'Depends on: E34.4, E01. '
             'Done when: the clock and entropy unit tests pass on Helios and SET TimeZone works without a '
             'host zone.'),
        ]},
        {"key": 'E34.s3', "title": 'The product on Helios', "items": [
            ('E34.12', 'duckdb CLI on the Helios console', F, 'p1',
             'Loup: source/tools/shell/platform_helios.loup. '
             'The E25 shell on the structured console through its PTY adapter: raw mode for the line editor, '
             'window size for the renderers, colour support, Ctrl-C interrupting the query, no pager and no '
             '.shell/.system (the reference errors when unavailable), ~/.duckdb_history in the granted home. '
             'Depends on: E25, E34.s2. '
             'Done when: an interactive session on Helios creates a database, runs TPC-H Q1 and recalls it '
             'from history.'),
            ('E34.13', 'Test tree and data on a HeliosFS image; runner on Helios', T, 'p1',
             'Loup: tools/helios/mkimage.py. '
             'A script that builds a HeliosFS image holding third_party/duckdb-1.5.6/test, data/ and the runner, '
             'and a launch manifest granting the test tree read-only, DATA_DIR, and a writable __TEST_DIR__; '
             'results are copied back to the host scoreboard (E00). '
             'Depends on: E34.4, E34.6. '
             'Done when: a single test file runs on Helios under QEMU and reports to the scoreboard.'),
            ('E34.14', 'sqllogictest suite on Helios', T, 'p1',
             'Loup: tests/harness. '
             'The full test/sql suite and the other corpora in the default configuration on Helios. '
             'Depends on: E34.13, E35. '
             'Tests: test/sql/. '
             'Done when: the pass list on Helios equals the host\'s (scoreboard Helios column) apart from '
             'tests needing capabilities Helios lacks, each listed with its ask.'),
            ('E34.15', 'Shell tests against the Helios shell', T, 'p2',
             'Loup: tools/helios/shell_bridge.py. '
             'Run the pytest shell tests on the host with --shell-binary pointing at a bridge that drives the '
             'duckdb shell inside QEMU over the serial console. '
             'Depends on: E34.12, E34.13. '
             'Tests: tools/shell/tests/. '
             'Done when: the host pass list of tools/shell/tests is reached on Helios.'),
            ('E34.16', 'Durability and file interchange between Helios and the host', T, 'p1',
             'Loup: tests/compat/helios. '
             'Database, WAL, CSV, JSON and Parquet files written on Helios open in the host reference build and '
             'the reverse; QEMU is killed during checkpoints and commits and the database must reopen with every '
             'committed transaction (checks sync semantics on HeliosFS). '
             'Depends on: E34.14. '
             'Tests: test/sql/storage/wal/. '
             'Done when: the E13 compatibility corpus round-trips and 100 kill-restart cycles lose no committed '
             'data.'),
            ('E34.17', 'Performance and leak check on Helios', T, 'p3',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'TPC-H SF1 on Helios against loup-duckdb on the host on the same hardware, and the E35 native leak '
             'check run inside a Helios session. '
             'Depends on: E34.14, E35. '
             'Tests: benchmark/tpch/sf1/. '
             'Done when: recorded in tests/compat/perf with a written analysis of gaps over 1.5x, and zero '
             'leaked bytes.'),
        ]},
    ],
}
