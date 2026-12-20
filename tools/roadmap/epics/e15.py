"""E15 Transactions and MVCC (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E15', "title": 'E15 Transactions and MVCC',
    "start": '2027-06-07', "end": '2027-11-12',
    "segments": [
        {"key": 'E15.s1', "title": 'Design and transaction lifecycle', "items": [
            ('E15.1', 'Design: MVCC version chains, undo buffer and locking in Loup', T, 'p1',
             'Upstream: src/include/duckdb/transaction/duck_transaction.hpp, src/include/duckdb/transaction/undo_buffer.hpp, '
             'src/include/duckdb/storage/table/chunk_info.hpp. Loup: source/transaction/. Transaction ids start at 2^62 and '
             'commit ids count up from 0, version chains (UpdateInfo lists, ChunkVectorInfo inserted/deleted arrays) are '
             'reached from undo buffer entries by raw pointer and read concurrently with atomics. Decide the Loup '
             'representation (arena-allocated entries and typed handles, or owned nodes with weak back references), the '
             'atomic and memory-order guarantees needed, and the lock order (start-transaction lock, checkpoint lock, '
             'table append lock, segment locks) so that E13 and E15 agree. Depends on: E01, E13.s1. Done when: the design '
             'is reviewed and a prototype version chain passes concurrent reader/writer unit tests in tests/unit/transaction.'),
            ('E15.2', 'Transaction, TransactionManager and TransactionContext', F, 'p1',
             'Upstream: src/transaction/transaction.cpp, src/transaction/transaction_manager.cpp, '
             'src/transaction/transaction_context.cpp, src/include/duckdb/transaction/transaction_data.hpp. Loup: '
             'source/transaction/transaction_context.loup. Auto-commit per statement, BEGIN/COMMIT/ROLLBACK and ABORT, '
             'invalidated transactions after an error, and the exact errors ("cannot start a transaction within a '
             'transaction", "failed to commit: no transaction active", "Current transaction is aborted"). Depends on: E15.1, '
             'E24. Tests: test/sql/transactions/test_basic_transactions.test, test/sql/transactions/transaction_errors.test, '
             'test/sql/transactions/test_transaction_abort.test, test/sql/transactions/aborted_transaction_commit.test. Done '
             'when: the tests pass unchanged.'),
            ('E15.3', 'MetaTransaction across attached databases', F, 'p1',
             'Upstream: src/transaction/meta_transaction.cpp. Loup: source/transaction/meta_transaction.loup. One '
             'transaction per attached database started lazily, commit in reverse start order, the single-writer rule '
             '("Attempting to write to database ... in a transaction that has already modified database ..."), read-only '
             'transactions and their errors, and the referenced-database tracking. Depends on: E15.2, E13.s8. Tests: '
             'test/sql/transactions/test_read_only_transactions.test, test/sql/attach/attach_transactionality.test, '
             'test/sql/attach/attach_read_only_transaction.test, test/sql/attach/attach_modify_multiple_databases.test. '
             'Done when: the tests pass unchanged.'),
            ('E15.4', 'DuckTransactionManager: start, commit, rollback and cleanup', F, 'p1',
             'Upstream: src/transaction/duck_transaction_manager.cpp, '
             'src/include/duckdb/transaction/duck_transaction_manager.hpp. Loup: '
             'source/transaction/duck_transaction_manager.loup. Start timestamps and ids, the lowest active start and id, '
             'commit-id assignment under the transaction lock, the decision to checkpoint at commit (WAL size over '
             'checkpoint_threshold, no other transactions, no conflicts) and its fallbacks, old transactions kept until no '
             'reader can see them, and cleanup in commit order. Depends on: E15.2, E13.s7. Tests: '
             'test/sql/transactions/test_multi_version.test, test/sql/transactions/test_interleaved_versions.test, '
             'test/sql/storage/checkpoint/test_checkpoint_failure_delayed_commit.test. Done when: the tests pass unchanged.'),
            ('E15.5', 'DuckTransaction: recording changes and writing them at commit', F, 'p1',
             'Upstream: src/transaction/duck_transaction.cpp. Loup: source/transaction/duck_transaction.loup. PushCatalogEntry, '
             'PushAppend, PushDelete, PushUpdate and sequence usage into the undo buffer, modified-table tracking, local '
             'storage ownership, WriteToWAL through the commit state, Commit/Rollback/Cleanup, and the storage commit state '
             'that undoes a WAL write when commit fails. Depends on: E15.4, E15.6. Tests: '
             'test/sql/transactions/test_transaction_functionality.test, test/sql/storage/test_large_commits.test. Done '
             'when: the tests pass unchanged.'),
            ('E15.6', 'Undo buffer and its allocator', F, 'p1',
             'Upstream: src/transaction/undo_buffer.cpp, src/transaction/undo_buffer_allocator.cpp, '
             'src/include/duckdb/transaction/append_info.hpp, src/include/duckdb/transaction/delete_info.hpp, '
             'src/include/duckdb/transaction/update_info.hpp. Loup: source/transaction/undo_buffer.loup. Typed entries '
             '(catalog entry, insert, delete, update, sequence value, attached database) in buffer-managed slabs, iterated '
             'forward for commit and cleanup and backward for rollback, and the change statistics used by the checkpoint '
             'decision. Depends on: E15.1, E13.s2. Tests: test/sql/transactions/test_index_huge_aborted_append.test. Done '
             'when: unit tests in tests/unit/transaction pass and the test passes unchanged.'),
            ('E15.7', 'Commit, rollback and cleanup states', F, 'p1',
             'Upstream: src/transaction/commit_state.cpp, src/transaction/rollback_state.cpp, src/transaction/cleanup_state.cpp. '
             'Loup: source/transaction/commit_state.loup. Committing each undo entry (stamping commit ids on catalog entries, '
             'inserts, deletes and updates, writing catalog changes to the WAL in order, the "Failed to alter table" '
             'check), rolling back in reverse, and cleanup that frees version info and index entries once invisible. '
             'Depends on: E15.6, E06. Tests: test/sql/transactions/test_transaction_local_data.test, '
             'test/sql/transactions/rollback_drop_table_with_delete.test. Done when: the tests pass unchanged.'),
        ]},
        {"key": 'E15.s2', "title": 'Versions and transaction-local storage', "items": [
            ('E15.8', 'Chunk version info and row visibility', F, 'p1',
             'Upstream: src/storage/table/chunk_info.cpp. Loup: source/storage/table/chunk_info.loup. ChunkConstantInfo and '
             'ChunkVectorInfo with inserted and deleted ids per row, the visibility rules for a transaction (committed '
             'before start, or own id), committed-only reads for checkpoints, "Conflict on tuple deletion!", and the '
             'serialized delete format (constant or vector entries) persisted in row group delete pointers. Depends on: '
             'E15.1, E13.s5. Tests: test/sql/transactions/count_star_transactions.test, '
             'test/sql/transactions/transaction_insert_mixed_deletes.test, test/sql/transactions/test_null_version.test. Done '
             'when: the tests pass unchanged and persisted deletes are byte-compatible with the reference DuckDB v1.5.6 for '
             'storage versions 64-68, checked by round-tripping files both ways.'),
            ('E15.9', 'RowVersionManager and persisted deletes', F, 'p1',
             'Upstream: src/storage/table/row_version_manager.cpp. Loup: source/storage/table/row_version_manager.loup. '
             'Per-row-group version info keyed by vector, append/commit/revert of insert versions, delete vectors written '
             'to metadata blocks on checkpoint and reused when unchanged, and cleanup of fully committed vectors. Depends '
             'on: E15.8, E13.s3. Tests: test/sql/transactions/min_max_deletes.test, test/sql/transactions/min_max_updates.test, '
             'test/sql/storage/delete/test_unchanged_deletes.test. Done when: the tests pass unchanged and delete metadata '
             'is byte-compatible with the reference DuckDB v1.5.6 for storage versions 64-68, checked by round-tripping '
             'files both ways.'),
            ('E15.10', 'Transaction-local storage', F, 'p1',
             'Upstream: src/storage/local_storage.cpp, src/include/duckdb/transaction/local_storage.hpp. Loup: '
             'source/storage/local_storage.loup. Uncommitted appends kept in a local row group collection with local '
             'indexes, updates and deletes of local rows, flushing large appends through optimistic writes, local ALTER '
             '(add/drop column, change type), and merging into the table at commit with the constraint checks. Depends '
             'on: E15.5, E13.s5, E17. Tests: test/sql/transactions/test_transaction_local_add.test, '
             'test/sql/transactions/test_transaction_local_alter_type.test, test/sql/transactions/test_transaction_local_drop.test, '
             'test/sql/transactions/test_transaction_local_unique.test, test/sql/transactions/test_index_transaction_local.test. '
             'Done when: the tests pass unchanged.'),
            ('E15.11', 'Storage lock and checkpoint lock', F, 'p1',
             'Upstream: src/storage/storage_lock.cpp, src/include/duckdb/storage/storage_lock.hpp. Loup: '
             'source/storage/storage_lock.loup. Shared/exclusive locks with TryGetExclusiveLock and TryUpgradeCheckpointLock '
             'used for the checkpoint lock and per-table append locks. Depends on: E15.1, E01. Tests: '
             'test/sql/attach/attach_checkpoint_deadlock.test_slow, test/sql/attach/attach_force_checkpoint_deadlock.test_slow. '
             'Done when: the tests pass unchanged and a stress test in tests/unit/transaction shows no deadlock.'),
        ]},
        {"key": 'E15.s3', "title": 'Conflicts, rollback and concurrency', "items": [
            ('E15.12', 'Write-write conflict detection', F, 'p1',
             'Upstream: src/include/duckdb/transaction/update_info.hpp. Loup: source/transaction/. The conflict checks spread '
             'over update segments, chunk info, the catalog set and DataTable (E13, E06), checked end to end: '
             '"Conflict on update!", "Conflict on tuple deletion!", "Catalog write-write conflict on create/alter", and '
             '"Transaction conflict: attempting to insert into table", raised at the same statement as the reference. '
             'Depends on: E15.8, E13.s4, E06. Tests: test/sql/transactions/conflict_drop_then_delete.test, '
             'test/sql/transactions/conflict_rename_append.test, test/sql/transactions/test_create_drop_conflict.test, '
             'test/sql/transactions/test_from_update_conflict.test, '
             'test/sql/transactions/test_alter_sequence_ownership_conflict.test. Done when: the tests pass unchanged.'),
            ('E15.13', 'Transactional DDL and catalog rollback', F, 'p1',
             'Upstream: src/include/duckdb/transaction/transaction.hpp. Loup: source/transaction/. DROP, ALTER and CREATE '
             'inside a transaction rolled back with their data, indexes and dependent objects, stacked schema changes, and '
             'drop-then-delete interleavings. Depends on: E15.7, E06. Tests: test/sql/transactions/rollback_drop.test, '
             'test/sql/transactions/rollback_drop_table.test, test/sql/transactions/rollback_drop_index.test, '
             'test/sql/transactions/test_stacked_schema_change.test, test/sql/catalog/drop_create_rollback.test. Done when: '
             'the tests pass unchanged.'),
            ('E15.14', 'Index versioning inside transactions', F, 'p2',
             'Upstream: src/include/duckdb/transaction/delete_info.hpp. Loup: source/transaction/. Pending inserts, deletes '
             'and updates of indexed rows (deleted rows kept in the ART until cleanup), aborted appends removed from indexes, '
             'and versioned lookups, together with E17. Depends on: E15.10, E17. Tests: '
             'test/sql/transactions/test_index_pending_delete.test, test/sql/transactions/test_index_pending_update.test, '
             'test/sql/transactions/test_index_versioned_deletes.test, test/sql/transactions/test_index_rollback_flushed_data.test, '
             'test/sql/transactions/revert_commit_index_corruption_drop_table.test. Done when: the tests pass unchanged.'),
            ('E15.15', 'Statement atomicity and the multi-statement preprocessor', F, 'p2',
             'Upstream: src/transaction/transaction_context.cpp. Loup: source/transaction/transaction_context.loup. A '
             'statement that expands into several (COPY FROM DATABASE, PIVOT, PRAGMA) runs in one transaction and rolls '
             'back as a whole, also after BEGIN and with chained statements, respecting the invalidation policy. Depends on: '
             'E15.2, E24. Tests: test/sql/transactions/statement-preprocessor. Done when: the 10 files pass unchanged.'),
            ('E15.16', 'Checkpoints alongside running transactions', F, 'p1',
             'Upstream: src/include/duckdb/transaction/duck_transaction_manager.hpp. Loup: source/transaction/. A checkpoint '
             'runs while readers continue and blocks writers only at the start, transactions commit into .wal.checkpoint '
             'meanwhile, automatic checkpoints are skipped when other transactions are active, and shutdown with running '
             'transactions loses nothing committed. Depends on: E15.4, E15.11, E13.s7. Tests: '
             'test/sql/attach/attach_concurrent_checkpoint.test_slow, test/sql/storage/concurrent_wal, '
             'test/sql/storage/multiple_clients_checkpoint_pending_updates.test, '
             'test/sql/storage/shutdown_running_transaction_updates.test. Done when: the tests pass unchanged.'),
        ]},
        {"key": 'E15.s4', "title": 'Verification, sweeps and performance', "items": [
            ('E15.17', 'Unit tests for MVCC and the undo buffer', T, 'p1',
             'Upstream: src/include/duckdb/transaction/undo_buffer_allocator.hpp. Loup: tests/unit/transaction/. A '
             'visibility matrix (insert/delete/update by committed, aborted, own and concurrent transactions at every '
             'start time), undo buffer commit/rollback/cleanup order, lowest-active-id cleanup, and multi-threaded '
             'append/delete/update races with invariant checks. Depends on: E15.s1, E15.s2. Tests: '
             'test/sql/transactions/test_multi_version_large.test. Done when: every case passes natively on the libOS lane, '
             'repeated 1,000 times without failure.'),
            ('E15.18', 'Sweep: test/sql/transactions (70 files) passes unchanged', T, 'p1',
             'Loup: tests/harness. Including types (3) and statement-preprocessor (10). Depends on: E15.s1, E15.s2, E15.s3. '
             'Tests: test/sql/transactions. Done when: every file the reference passes also passes.'),
            ('E15.19', 'Concurrency sweep: every concurrentloop/concurrentforeach file, repeated', T, 'p2',
             'Loup: tests/harness. The 100 files in test/sql that use concurrentloop or concurrentforeach (25 of them in '
             'transactions, storage and attach) run ten times in a row with threads above 1. Depends on: E15.18, E09. '
             'Tests: test/sql/storage/concurrent_table_insertion.test_slow, '
             'test/sql/transactions/rollback_drop_table_with_delete_concurrent.test. Done when: ten consecutive runs pass '
             'with no failure, hang or crash.'),
            ('E15.20', 'Performance and leak check of transactional workloads', T, 'p2',
             'Loup: tools/bench. Run benchmark/tpch/delete/delete_lineitem_half.benchmark, benchmark/tpch/upsert and '
             'benchmark/micro/update against the reference, and the transaction loops of '
             'test/sql/transactions/test_multi_version_large.test and '
             'test/sql/storage/test_large_interleaved_transactions.test_slow under the E35 leak checker. Depends on: '
             'E15.18, E35. Tests: test/sql/storage/test_large_interleaved_updates_deletes.test_slow. Done when: each '
             'benchmark is within 2x of reference DuckDB v1.5.6 (proposed factor) on the same machine and thread count, '
             'and no undo buffer, version info or local storage is leaked.'),
        ]},
    ],
}
