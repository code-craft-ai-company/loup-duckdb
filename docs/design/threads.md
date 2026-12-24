# Threads (E01.10)

Tried natively on 2026-12-22 (Loup 1.36.1, libOS lane): four threads made with `Thread.spawnWith` allocate objects,
share one object and count with `Atomic[int]` without losing a count or leaking, and wait for a word of raw memory
with the kernel's futex. So the port uses real threads as upstream does, with these equivalents:

| Upstream | Here |
|---|---|
| `std::thread` | `Thread.spawnWith`, behind `source/platform/thread.loup` |
| `std::mutex`, `lock_guard` | `Lock`: a word of raw memory, `acquire()` and `release()`; released in a `finally` |
| `shared_mutex` | `SharedLock` |
| `std::condition_variable`, `LightweightSemaphore` | `Signal` (`wait`, `waitFor`, `notifyOne`, `notifyAll`) and `Semaphore` |
| `atomic<T>` | `AtomicWord`, a word of raw memory with `load`, `store`, `add`, `compareExchange` |
| `thread_local` | state that the task passes along (`ThreadContext`, local states); there are no thread-local variables |
| `concurrentqueue` | a list under a `Lock` in the scheduler (E09) |

- **Sharing objects.** Reference counts are atomic, so handing objects to a thread is safe; writing a field of a
  shared object is not, unless a `Lock` protects it. Loup refuses to capture an object in a thread's closure unless
  its class is `Sendable`, which allows no plain `var` field. The one place that starts threads hands over a
  `Sendable` box with the object inside. Everything beyond that is upstream's discipline: the same data has the same
  lock.
- **Open until Loup fixes it (ask A14):** some releases of a list or dict with objects in it are not atomic, so threads
  that only read the same `list` field of a shared object can free it. Programs with more than one worker thread are
  only reliable with a runtime that has the fix; `tests/unit/parallel/pipelines_test.lpscr` shows whether it has.
- **Lists and strings are values.** A list in a shared object is replaced or changed under the lock of that object.
- **Errors.** A task catches what it throws and hands it to the executor (upstream's `ErrorManager` path, E09). A
  thread body never lets an exception out: it would end the thread and lose the error.
- **The interpreter** has one thread: a body runs where it is started. Code that has to wait for another thread
  cannot run there, so the scheduler works with `threads=1` in the unit tests, as in upstream's DUCKDB_NO_THREADS build.
- **Helios** has to offer threads, atomic operations on words and wait/wake on a word (input to E34).
