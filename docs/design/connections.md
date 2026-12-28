# Databases, connections and results (E24.1, E24.2)

Upstream ties these together with `shared_ptr` and `weak_ptr`. Loup counts references and never collects a cycle, so
some of the pointers are cut by whoever ends the thing.

## Who holds whom

| Object | Holds | Cut by |
| --- | --- | --- |
| `DuckDB` | the `DatabaseInstance` | its `close()`, once every connection is closed; the last one to leave if a `DBInstanceCache` gave it out |
| `DatabaseInstance` | attached databases, buffer pool, scheduler, functions, log | `close()` |
| `Connection` | the `ClientContext` | `close()` |
| `ClientContext` | the instance, its transaction, prepared statements, the active query, the database `temp` | `close()` |
| `TransactionContext` | the `ClientContext` | `ClientContext.close()` sets the field with it to None |
| a materialized result | its rows and types only | nobody: it outlives its connection |
| a pending or streaming result | a `ClientQuery`: the context and the number of its query | see below |

- **The active query.** The context has one `ActiveQuery` at most, with a number that counts up. A result knows that
  number. The next query, or the end of this one, makes `isActive()` false, which is upstream's comparison with
  `active_query->open_result`. Then a pending result and a streaming one say "Attempting to execute an unsuccessful or
  closed pending query result".
- **Closing a connection** tells the callbacks of extensions, ends the active query, rolls the transaction back,
  forgets the prepared statements and the registered states, and closes `temp`, in this order.
- **Closing a database** ends the threads first, then releases the attached databases, then closes the secrets, the
  system database, the log and the temporary directory.
- **An object that needs closing** has a method for it that is called in a `finally`; `finalize()` is only for memory,
  files and pins.

## One query at a time

- `guard` is upstream's `context_lock`. Whoever starts, continues or ends a query has it. A result takes it for each
  call through its `ClientQuery`.
- `interrupted` is an `AtomicWord` of `ClientContextBase`, so another thread or a signal handler sets it without the
  lock. It is asked between chunks (`pipeline_executor.loup`), by the optimizer, sorts, globs and `sleep_ms`; it ends
  as an `InterruptException`. The clean-up before the next query clears it (`initialCleanup`).
- A client that runs a query itself (`PendingQueryResult.executeTask`) does one task for each call, and waits on the
  scheduler when all tasks are blocked or with other threads.
- `ClientContextState` has upstream's callbacks as methods that do nothing. Extensions register a subclass by name in
  `states`; its order is that of the names' hash table, as upstream's.
