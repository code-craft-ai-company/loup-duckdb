"""E01 Platform layer: one OS interface, host backend now, Helios later (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E01', "title": 'E01 Platform layer: one OS interface, host backend now, Helios later',
    "start": '2026-12-28', "end": '2027-03-26',
    "segments": [
        {"key": 'E01.s1', "title": 'Platform interface and the file-system stack', "items": [
            ('E01.1', 'Design: the source/platform interface', T, 'p1',
             'Upstream: src/include/duckdb/common/file_system.hpp, src/include/duckdb/common/local_file_system.hpp, '
             'src/include/duckdb/common/thread.hpp, src/include/duckdb/common/allocator.hpp. Loup: '
             'source/platform/platform.loup, source/platform/host/, source/platform/helios/. One interface for '
             'everything upstream takes from the OS (D2): open/read/write/pread/pwrite/truncate/fsync/stat, '
             'advisory file locks, directories and listing, memory, threads, mutexes and condition variables, '
             'clocks, entropy, environment, working directory, resource limits. Includes the error model: '
             'upstream IO Error texts embed strerror() strings, which must stay glibc\'s exact text on every '
             'backend, so the layer carries its own errno-to-message table. Done when: reviewed, and the FileSystem '
             'port (E01.2) compiles against it.'),
            ('E01.2', 'FileSystem base class and FileHandle', F, 'p1',
             'Upstream: src/common/file_system.cpp, src/include/duckdb/common/file_open_flags.hpp, '
             'src/include/duckdb/common/file_opener.hpp, src/include/duckdb/common/open_file_info.hpp. Loup: '
             'source/common/file_system.loup. The virtual FileSystem API as a Loup class hierarchy: open flags '
             '(read, write, create, create-new, append, direct I/O, lock modes, compression, null-if-not-exists), '
             'FileHandle read/write/seek/ReadLine, JoinPath, ExtractName/BaseName/Extension, ExpandPath with ~ '
             'and the home directory setting, CreateDirectoriesRecursive, HasGlob and Glob dispatch, sub-system '
             'registration, IsRemoteFile. The Windows branches (about 180 lines) are dropped. Depends on: E02.s2. '
             'Tests: test/sql/copy/csv/csv_home_directory.test. Done when: unit tests cover every helper with '
             'upstream\'s outputs.'),
            ('E01.3', 'Path model', F, 'p2',
             'Upstream: src/common/path.cpp, src/include/duckdb/common/path.hpp. Loup: source/common/path.loup. '
             'Path parsing into scheme, drive, UNC, segments; normalisation of . and ..; Join and Parent; URI '
             'schemes (file://, s3:// kept as opaque prefixes); AddSuffixToPath. Done when: unit tests with '
             'upstream\'s cases pass, including the file:// forms.'),
            ('E01.4', 'Host backend: POSIX file operations', F, 'p1',
             'Upstream: src/common/local_file_system.cpp. Loup: source/platform/host/local_file_system.loup. Part '
             '1 of the file (its first 835 lines; the Windows branch, lines 836-1441, is dropped): open with '
             'O_CLOEXEC and optional O_DIRECT, read/write loops with pread/pwrite, short-read and EINTR handling, '
             'Trim via fallocate punch-hole, Truncate, FileSync (fdatasync / F_FULLFSYNC), stat into '
             'FileMetadata, the version tag (mtime and size), IsPrivateFile for secrets (0600), exclusive and '
             'shared fcntl locks with the lock-holder message (pid and process name from /proc) and IO Error texts '
             'equal to upstream\'s. Depends on: E01.1. Tests: test/sql/storage/storage_enable_external_access.test, '
             'test/sql/attach. Done when: platform unit tests pass and two processes contend for one .duckdb file '
             'with the reference\'s message.'),
            ('E01.5', 'Host backend: directories, listing, glob and canonical paths', F, 'p1',
             'Upstream: src/common/local_file_system.cpp. Loup: source/platform/host/local_file_system.loup. Part '
             '2 of the file (lines 1443-1844): DirectoryExists, CreateDirectory, recursive RemoveDirectory, '
             'MoveFile, ListFiles with the directory flag, Glob with *, ?, [..], ** crawling (only one ** per '
             'pattern, symlinks not followed in a crawl), results in sorted order, CanonicalizePath and '
             'MakePathAbsolute, IsPipe and FileExists. Depends on: E01.4. Tests: test/sql/copy/csv/glob, '
             'test/sql/table_function/read_text_and_blob.test. Done when: these tests produce the reference\'s '
             'file lists in the reference\'s order.'),
            ('E01.6', 'VirtualFileSystem: protocol dispatch and compressed files', F, 'p1',
             'Upstream: src/common/virtual_file_system.cpp, src/include/duckdb/common/virtual_file_system.hpp. '
             'Loup: source/common/virtual_file_system.loup. Dispatch to the sub-system whose CanHandleFile '
             'accepts the path, else the local file system; compression chosen by flag or auto-detected from the '
             'extension (.gz, .zst) and wrapped by the compressed file systems (E02.s6); disabled_filesystems; '
             'the file-open logging hook; error text for unknown protocols with the extension hint. Tests: '
             'test/sql/settings/test_disabled_file_systems.test, '
             'test/sql/settings/test_disabled_local_filesystem_metadata.test, '
             'test/sql/settings/test_disabled_local_filesystem_secrets.test. Done when: these pass unchanged.'),
            ('E01.7', 'OpenerFileSystem and external-access control', F, 'p1',
             'Upstream: src/common/opener_file_system.cpp, src/include/duckdb/common/opener_file_system.hpp. '
             'Loup: source/common/opener_file_system.loup. Every engine file access goes through the opener: '
             'enable_external_access, allowed_directories and allowed_paths (prefix rules after '
             "canonicalisation), the Permission Error texts, and the client context's file opener supplying "
             'settings and the logger. Depends on: E24. Tests: test/sql/settings/allowed_directories.test, '
             'test/sql/settings/allowed_paths.test, test/sql/settings/test_external_access_metadata.test, '
             'test/sql/settings/test_external_access_secrets.test. Done when: these pass unchanged.'),
        ]},
        {"key": 'E01.s2', "title": 'Memory, threads, time and environment', "items": [
            ('E01.8', 'Design: memory and the allocator in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/allocator.hpp, src/include/duckdb/common/enums/memory_tag.hpp. '
             'Loup: docs/design/memory.md. DuckDB allocates raw, aligned byte buffers through an Allocator with '
             'per-tag accounting (memory_limit is enforced by the buffer manager, E13), while Loup objects are '
             'reference counted. Decide how raw buffers are represented (runtime byte buffers with typed views, '
             'shared with E03\'s vector design), who frees them, how allocation failure becomes an Out of Memory '
             'Error with upstream\'s text, and how memory used by Loup objects outside the buffer pool is '
             'accounted. Done when: the note is reviewed together with E03.s1.'),
            ('E01.9', 'Allocator', F, 'p1',
             'Upstream: src/common/allocator/allocator.cpp, src/common/allocator/allocator_standard.cpp, '
             'src/common/allocator/allocator_jemalloc.cpp, third_party/jemalloc. Loup: '
             'source/platform/allocator.loup. Allocate, reallocate and free raw buffers through the platform '
             'layer, with private data for debug tracking; allocator_jemalloc.cpp and third_party/jemalloc are '
             'dropped (Loup has its own allocator); the settings allocator_flush_threshold, '
             'allocator_bulk_deallocation_flush_threshold and allocator_background_threads keep their values and '
             'call the platform\'s trim/flush hooks, no-ops where the runtime has none. Depends on: E01.8. Tests: '
             'test/sql/pragma/test_memory_limit.test, test/sql/settings/block_allocator_memory.test. Done when: '
             'these pass and duckdb_memory() reports.'),
            ('E01.10', 'Design: threading model', T, 'p1',
             'Upstream: src/include/duckdb/common/thread.hpp, src/include/duckdb/common/mutex.hpp, '
             'src/include/duckdb/common/atomic.hpp. Loup: docs/design/threads.md. DuckDB uses std::thread, '
             'std::mutex, condition variables, atomics, lock-free queues (third_party/concurrentqueue, replaced in '
             'E09) and thread_local state. Decide the Loup equivalents on the libOS lane and freestanding; which '
             'objects may be shared between threads under Loup\'s reference counting; how a worker panic becomes an '
             'error of the query; and what Helios must offer (input to E34). Done when: the note is reviewed and a '
             'prototype runs N workers on a shared queue.'),
            ('E01.11', 'Threads, mutexes, condition variables and sleep', F, 'p1',
             'Upstream: src/common/thread_util.cpp, src/include/duckdb/common/thread.hpp, '
             'src/include/duckdb/common/mutex.hpp, src/include/duckdb/common/atomic.hpp. Loup: '
             'source/platform/thread.loup. Thread start and join, thread ids and their string form, mutex, '
             'shared (reader-writer) mutex, condition variables with timeout, semaphores for the task scheduler, '
             'atomics, SleepMs that wakes up on query interruption (100 ms slices) and SleepMicroSeconds; the '
             'threads=1 build behaviour. Depends on: E01.10. Done when: a platform unit test runs N workers with '
             'the primitives the scheduler (E09) needs, and test/sql/settings/setting_threads.test passes.'),
            ('E01.12', 'Resource limits: cgroups, memory, disk and CPU count', F, 'p2',
             'Upstream: src/common/cgroups.cpp, src/include/duckdb/common/cgroups.hpp, src/common/file_system.cpp. '
             'Loup: source/platform/host/resources.loup. cgroup v1 and v2 memory limits and CPU quota, '
             'GetAvailableMemory (physical memory or the cgroup limit), GetAvailableDiskSpace, the number of '
             'hardware threads; they drive the defaults of memory_limit (80% of available memory) and threads, '
             'and the runner\'s require ram / disk_space. Done when: SELECT current_setting(\'memory_limit\'), '
             'current_setting(\'threads\') match the reference on the same host, inside and outside a cgroup.'),
            ('E01.13', 'Clocks, entropy and environment', F, 'p2',
             'Upstream: src/include/duckdb/common/chrono.hpp. Loup: source/platform/time.loup, '
             'source/platform/env.loup. Wall clock in microseconds (current_timestamp, transaction start '
             'time), a monotonic clock for the profiler and timeouts, the entropy source that seeds '
             "RandomEngine and UUID generation, getenv (HOME, TZ, DUCKDB_* variables, the runner's env), the "
             'working directory and its change. Depends on: E02 (owns the shared files). Done when: platform '
             'unit tests pass and test/sql/function/numeric/test_random.test passes.'),
            ('E01.14', 'Stack traces, debug symbols and Windows leftovers', T, 'p3',
             'Upstream: src/common/stacktrace.cpp, src/include/duckdb/common/stacktrace.hpp, src/common/symbols.cpp, '
             'src/common/windows_util.cpp, src/include/duckdb/common/windows_util.hpp, '
             'src/include/duckdb/common/winapi.hpp, src/include/duckdb/common/windows.hpp, '
             'src/include/duckdb/common/windows_undefs.hpp, src/include/duckdb/common/dl.hpp. Loup: '
             'source/platform/stacktrace.loup. Internal errors carry a Loup backtrace where the runtime offers one '
             '(the text is never compared by tests); symbols.cpp exists only for LLDB and is dropped; the Windows '
             'files are dropped (no Windows target); dl.hpp is dropped (static extensions, D7). Done when: an '
             'internal error prints a backtrace on the host.'),
        ]},
        {"key": 'E01.s3', "title": 'Tests, measurement and the Helios capability list', "items": [
            ('E01.15', 'Platform unit tests', T, 'p2',
             'Loup: tests/unit/platform/. Every primitive of the interface, written so the same tests run on the '
             'Helios backend later (E34): files (short reads, large offsets, locks between two handles, fsync, '
             'truncate), directories and glob ordering, threads and condition variables, clocks and entropy, the '
             'errno message table. Done when: green on the host in CI.'),
            ('E01.16', 'File-system behaviour suites pass unchanged', T, 'p2',
             'Tests: test/sql/settings/allowed_directories.test, test/sql/settings/allowed_paths.test, '
             'test/sql/settings/test_disabled_file_systems.test, test/sql/copy/csv/glob, '
             'test/sql/copy/csv/test_copy_gzip.test, test/sql/storage/storage_enable_external_access.test. The SQL '
             'files whose behaviour is mostly the platform layer, run as a group so file-system regressions show '
             'up apart from the formats. Depends on: E21, E24. Done when: all pass under the Loup runner as on the '
             'reference.'),
            ('E01.17', 'I/O performance against the reference', T, 'p3',
             'Loup: tools/bench/io. Sequential 1 GiB write and read, 4 KiB random pread over a .duckdb-sized file, '
             'and directory listing of 10,000 files, against the reference duckdb CLI doing the '
             'same reads and writes through SQL (read_blob, COPY ... TO, glob) on the same disk, no C++ (D12); plus benchmark/csv/read.benchmark end to end. Depends on: E35. Done when: '
             'raw I/O is within 1.1x of the reference and the CSV benchmark shows no platform-layer hot spot in a '
             'profile.'),
            ('E01.18', 'Native leak check of the platform layer', T, 'p3',
             'Loup: tests/unit/platform/. A million open/read/close cycles, 10,000 thread start/join cycles and '
             'a million mutex/condition-variable round trips hold steady memory and file-descriptor counts under '
             'tools/leakcheck. Depends on: E35. Done when: no growth is reported.'),
            ('E01.19', 'Helios backend stub and capability matrix', T, 'p2',
             'Loup: source/platform/helios/, docs/platform-capabilities.md. source/platform/helios compiles with '
             'explicit not-implemented stubs; the matrix lists what each primitive needs from Helios (files and '
             'locks, threads, clocks, entropy, memory limits). Input to E34. Done when: the matrix is reviewed.'),
        ]},
    ],
}
