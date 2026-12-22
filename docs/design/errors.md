# Errors (E02.8)

Upstream throws `duckdb::Exception` with a type, a message and a map of extra information, and turns it into an
`ErrorData` at the client. It carries all of that as one JSON text inside `what()`. Here:

- **One class per upstream class**, all under `DuckDBException` (`source/common/exception.loup`), which has `kind`
  (`EXCEPTION_...`, upstream's `ExceptionType`), `message` without a prefix, `position` (byte in the query, or -1),
  `subtype` and `details` (the other entries of upstream's map). No JSON is written or parsed on the way.
- **`errorOf(e)`** (`source/common/error_data.loup`) is `ErrorData(const std::exception &)`: it gives the text with its
  prefix ("Binder Error: ..."). An exception of the Loup runtime counts as a `std::exception`: "Invalid Error: ...".
- **Rethrowing** is `ErrorData.raise(prepended)`. It throws a plain `DuckDBException` of the same `kind`, as upstream
  does, so code that catches by class sees it no longer: decide by `kind` where upstream decides by type.
- **Order of the extra information.** `errors_as_json` prints an `unordered_map` that was copied through several others.
  `ErrorData` computes the same order (`common/unordered_order.loup`), one round for each catch and `raise`: catch and
  raise where upstream does, not more often.
- **What an error ends**: `invalidatesTransaction(kind)` and `invalidatesDatabase(kind)`. `isExecutionError(kind)` are
  the errors `TRY()` turns into NULL. The client context (E09) decides with them; nothing below it does.
- **Where upstream returns instead of throwing** (`TryCast`, `string *error_message`) the port returns too: an exception
  per row is slow. Such a function gives a number or a bool and leaves the message to the caller.
- **Threads.** An exception never leaves a thread: the task that fails stores its `ErrorData` in the executor (E10), as
  upstream does. `RunningThread` swallows what still gets out.
- **Native rules.** Bind an object to a name before a call that can throw (docs/conventions.md); per-row loops call the
  throwing function only after they saw the bad value, so that the loop itself makes no objects.
- **Not ported**: the stack trace that upstream prints under an INTERNAL error.
