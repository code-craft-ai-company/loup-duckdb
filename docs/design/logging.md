# Logging

Upstream: `src/logging`, `src/function/table/system/{logging_utils,duckdb_log,duckdb_log_contexts}.cpp` and
`src/function/scalar/system/{write_log,parse_log_message}.cpp`. Here: `source/logging/` and the same paths under
`source/function`.

## The parts

- `logger.loup` has the abstract `Logger` and imports nothing, so that files, contexts and settings can hold one.
- `log_manager.loup` has the configuration, the storage and the logger of the database. `ManagedLogger` is upstream's
  ThreadSafeLogger and MutableLogger in one; when nothing is to be logged a connection gets a `NopLogger`.
- `log_storage.loup` has the storages: memory, the terminal, and files (one file, or a folder with entries and
  contexts apart when `normalize` is set).
- `log_types.loup` has the types and what their messages look like.
- `operator_log.loup` stands for the operator in hash tables and Parquet readers and writers, which upstream gives the
  operator itself.

## Who has which logger

- A connection has a `LoggerSlot`, shared with its file opener. A query begins with a new logger, which has the numbers
  of the connection, the transaction and the query, and ends with one that has only the connection's.
- A thread of a pipeline has a logger with its own number (`ClientContextBase.threadLogger`).
- The storage layer logs with the logger of the database, `StorageSettings.logger`.
- A file takes the logger of the connection if that wants messages of type `FileSystem`, else the one of the database.
  The log's own files are opened with `FILE_FLAGS_DISABLE_LOGGING`.

## No circles

Memory is freed by counting owners, so nothing may own itself in a circle. The log manager has the plain file system;
`DatabaseInstance.ownFiles` is the same with an opener that knows the log manager only. The manager and the logger of
the database own each other until `LogManager.close()`, the last thing that the end of a database does.

## Quirks that are kept

- The types `Checkpoint` and `Transaction` are not known to `enable_logging`, as upstream does not register them; their
  messages show at level DEBUG when all types are logged.
- `GetData` of a hash join has no parameters: upstream writes it when the plan is gone.
- A text needs quotes if it has a comma, even in the lines for the terminal, which have tabs between their columns.
- The number of a thread is the thread's own; upstream has the processor that it runs on.
