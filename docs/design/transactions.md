# Transactions (E15.1)

- **Ids.** Start and commit times count up from 2 together, ids of transactions from `TRANSACTION_ID_START`
  (4611686018427388000), so one comparison tells a committed version from one that is not. A version is seen when it
  is below the start time or is the own id. `TransactionData(startTime, transactionId)` has them the other way round
  than upstream's constructor.
- **The undo buffer** is a list of objects (`UndoEntry`: catalog entry, append, delete, update, sequence) instead of
  tagged bytes. Commit, revert, rollback, clean-up and the write to the log are methods of an entry, called in
  upstream's order (rollback goes backwards). `size` is what the entry takes upstream, for the estimates that decide
  on a checkpoint.
- **Updates.** Only the values and row numbers of an `UpdateInfo` are bytes, in blocks of the buffer manager
  (`UndoBufferAllocator`). The chain goes from the newest to the oldest with `next`. There is no way back: the undo
  entry has the `UpdateTarget`, which looks for the version in its chain. `version` is an `AtomicWord`, as readers
  look at it while a commit writes it.
- **Inserts and deletes** have one id for all 2,048 rows of a vector or one for each (`chunk_info.loup`), in segments
  that the buffer manager counts. Which rows a transaction sees is a loop over those numbers (`rowsByVersion`).
- **Clean-up.** A committed transaction with changes stays in `recentlyCommitted` until no active one is older than
  its commit. It is cleaned up outside of the transaction lock, one `CleanupInfo` after the other in their order.

## Order of the locks

- **Start:** `startLock` (not for a read-only transaction), then `transactionLock`.
- **The checkpoint lock of the database** is shared by every transaction that writes, from its first change on. A
  commit that is due for a checkpoint only tries to make its key exclusive (`tryUpgrade`), as it has `transactionLock`
  then; it never waits for it. FORCE CHECKPOINT tries again and again with `startLock` held, so that no writer can
  start.
- **Commit:** `transactionLock`; if there is something to log, it is given back, `logLock` is taken, and then
  `transactionLock` again. So `logLock` always comes before `transactionLock`.
- **Catalog:** the `writeLock` of the catalog, then the lock of a set.
- **Clean-up** runs after `transactionLock` is given back, under `cleanupLock`. `queueLock` is held for a push or a
  pop only; the push happens with `transactionLock` held.
- Every table has a checkpoint lock of its own too (`DataTableInfo`), and an `appendLock`.
