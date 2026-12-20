"""E16 DML and DDL execution (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E16', "title": 'E16 DML and DDL execution',
    "start": '2027-06-21', "end": '2027-11-26',
    "segments": [
        {"key": 'E16.s1', "title": 'INSERT and upsert', "items": [
            ('E16.1', 'INSERT operator and its plan: column mapping, defaults, parallel append, CTAS', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_insert.cpp, src/execution/physical_plan/plan_insert.cpp, '
             'src/include/duckdb/execution/operator/persistent/physical_insert.hpp. '
             'Loup: source/execution/operator/persistent/physical_insert.loup, '
             'source/execution/physical_plan/plan_insert.loup. '
             'Column mapping (BY NAME, BY POSITION, DEFAULT VALUES, defaults and generated columns), sequential '
             'insert into the transaction-local storage, parallel insert with optimistic row-group writes when '
             'insertion order need not be kept, CREATE TABLE AS inserting into the new table, the row count or '
             'RETURNING rows as the source. Constraint errors come from storage (E13) and must keep the '
             'reference\'s text. ON CONFLICT handling in the same file is E16.3. '
             'Depends on: E09.s5, E13, E15. '
             'Tests: test/sql/insert (17), test/sql/returning/returning_insert.test, test/sql/create/create_as.test. '
             'Done when: these pass unchanged.'),
            ('E16.2', 'Batch insert: order-preserving parallel insert with optimistic writes', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_batch_insert.cpp, '
             'src/include/duckdb/execution/operator/persistent/batch_memory_manager.hpp, '
             'src/include/duckdb/execution/operator/persistent/batch_task_manager.hpp. '
             'Loup: source/execution/operator/persistent/physical_batch_insert.loup, '
             'source/execution/operator/persistent/batch_memory_manager.loup. '
             'Per-batch row-group collections written optimistically, merge tasks that combine small batches in '
             'batch order (CollectionMerger), the batch memory manager that throttles sinks when unflushed batches '
             'exceed their share of memory (also used by batch COPY in E21), final append in order. '
             'Depends on: E16.1, E09.s5. '
             'Tests: test/sql/insert/insert_non_order_preserving.test_slow, test/sql/append, '
             'test/sql/parallelism/interquery/concurrent_batch_append.test_slow, '
             'test/sql/parallelism/interquery/concurrent_batch_append_pk.test_slow. '
             'Done when: these pass unchanged and row order of a batch-inserted table matches the reference.'),
            ('E16.3', 'ON CONFLICT DO NOTHING / DO UPDATE and INSERT OR REPLACE', F, 'p1',
             'Upstream: src/common/types/conflict_manager.cpp, src/common/types/conflict_info.cpp. '
             'Loup: source/common/types/conflict_manager.loup, '
             'source/execution/operator/persistent/physical_insert.loup. '
             'OnConflictHandling in physical_insert.cpp: find conflicts against transaction-local and global '
             'indexes (E17) through the ConflictManager, reject two rows of one command hitting the same key '
             '(CheckDistinctness, "ON CONFLICT DO UPDATE can not update the same row twice in the same command"), '
             'evaluate DO UPDATE SET with excluded.* and the WHERE condition, update in place or delete and '
             're-insert when indexed columns change, DO NOTHING counting skipped rows. '
             'Depends on: E16.1, E17. '
             'Tests: test/sql/upsert (46), test/sql/upsert/insert_or_replace, test/sql/upsert/postgres. '
             'Done when: test/sql/upsert passes unchanged.'),
        ]},
        {"key": 'E16.s2', "title": 'UPDATE, DELETE, RETURNING and MERGE', "items": [
            ('E16.4', 'UPDATE operator', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_update.cpp, src/execution/physical_plan/plan_update.cpp. '
             'Loup: source/execution/operator/persistent/physical_update.loup. '
             'In-place updates through storage (update segments, E13), updates touching indexed columns done as '
             'delete plus insert, DEFAULT in SET, the error when one row is updated twice by an UPDATE ... FROM '
             'join, RETURNING. '
             'Depends on: E13, E15, E17. '
             'Tests: test/sql/update (35), test/sql/returning/returning_update.test. '
             'Done when: these pass unchanged.'),
            ('E16.5', 'DELETE operator and TRUNCATE', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_delete.cpp, src/execution/physical_plan/plan_delete.cpp. '
             'Loup: source/execution/operator/persistent/physical_delete.loup. '
             'Delete by row id (local and global storage), DELETE USING with duplicate matches deleting once, '
             'index entries removed, RETURNING fetching the deleted rows first, TRUNCATE as an unconditional '
             'delete. '
             'Depends on: E13, E15, E17. '
             'Tests: test/sql/delete (22), test/sql/returning/returning_delete.test, '
             'test/sql/returning/returning_delete_same_transaction.test. '
             'Done when: these pass unchanged.'),
            ('E16.6', 'RETURNING for INSERT, UPDATE, DELETE and MERGE', F, 'p2',
             'Each DML operator\'s source emits the affected rows, projected by the RETURNING list (binder in E07); '
             'large results stream through a ColumnDataCollection. '
             'Depends on: E16.1, E16.4, E16.5, E16.7. '
             'Tests: test/sql/returning (7), test/sql/merge/merge_into_returning.test, test/sql/upsert/upsert_returning.test. '
             'Done when: these pass unchanged.'),
            ('E16.7', 'MERGE INTO', F, 'p1',
             'Upstream: src/execution/operator/persistent/physical_merge_into.cpp, '
             'src/execution/physical_plan/plan_merge_into.cpp. Loup: '
             'source/execution/operator/persistent/physical_merge_into.loup. Actions per WHEN MATCHED / NOT '
             'MATCHED [BY SOURCE | BY TARGET] with conditions evaluated in order, routing rows to embedded '
             'insert, update and delete operators, the error when a target row matches more than one source '
             'row, INSERT * and UPDATE SET *, RETURNING with merge_action. The binder part is shared with E07. '
             'Depends on: E16.1, E16.4, E16.5, E07. Tests: test/sql/merge (22). Done when: test/sql/merge '
             'passes unchanged.'),
        ]},
        {"key": 'E16.s3', "title": 'Constraints', "items": [
            ('E16.8', 'NOT NULL and CHECK constraints', F, 'p1',
             'Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/. Constraint objects (with E05) and their enforcement on append '
             'and update through the storage DataTable verification (E13): "NOT NULL constraint failed: t.c", '
             'CHECK errors naming the expression, CHECK only re-evaluated for updates touching its columns. '
             'Depends on: E05, E13. Tests: test/sql/constraints/test_not_null.test, '
             'test/sql/constraints/check, test/sql/constraints/test_constraint_with_updates.test. Done when: '
             'these pass unchanged.'),
            ('E16.9', 'PRIMARY KEY and UNIQUE constraints', F, 'p1',
             'Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/unique_constraint.loup. Index-backed (E17): duplicates within '
             'one chunk, against transaction-local rows and against committed rows, conflicts across '
             'concurrent transactions, NULLs allowed in UNIQUE, the reference\'s "Duplicate key ... violates '
             'primary key constraint" texts. Depends on: E17, E15, E05. Tests: '
             'test/sql/constraints/primarykey, test/sql/constraints/unique. Done when: both directories pass '
             'unchanged.'),
            ('E16.10', 'FOREIGN KEY constraints', F, 'p1',
             'Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup (constraint verification); source/parser/constraints/foreign_key_constraint.loup. Append checks against the '
             'referenced key index, delete and update checks against referencing rows (including '
             'transaction-local ones), self-referencing and cross-schema keys, the restrictions on ALTER and '
             'DROP of referenced tables, eager constraint checking. Depends on: E16.9, E06, E05. Tests: '
             'test/sql/constraints/foreignkey (25). Done when: the directory passes unchanged.'),
        ]},
        {"key": 'E16.s4', "title": 'Schema operators', "items": [
            ('E16.11', 'CREATE operators: table, schema, view, sequence, type, macro', F, 'p1',
             'Upstream: src/execution/operator/schema/physical_create_table.cpp, '
             'src/execution/operator/schema/physical_create_schema.cpp, '
             'src/execution/operator/schema/physical_create_view.cpp, '
             'src/execution/operator/schema/physical_create_sequence.cpp, '
             'src/execution/operator/schema/physical_create_type.cpp, '
             'src/execution/operator/schema/physical_create_function.cpp, src/execution/physical_plan/plan_create.cpp, '
             'src/execution/physical_plan/plan_create_table.cpp. '
             'Loup: source/execution/operator/schema/. '
             'Thin operators over the catalog (E06): IF NOT EXISTS and OR REPLACE semantics, CREATE TYPE ... AS '
             'ENUM (SELECT ...) collecting distinct non-NULL strings in order as a sink, CTAS planned as insert or '
             'batch insert into the new table. '
             'Depends on: E06, E16.1, E16.2. '
             'Tests: test/sql/create (16), test/sql/catalog/test_if_not_exists.test, test/sql/catalog/view. '
             'Done when: test/sql/create passes unchanged.'),
            ('E16.12', 'ALTER operator and ALTER info objects', F, 'p1',
             'Upstream: src/execution/operator/schema/physical_alter.cpp. Loup: '
             'source/execution/operator/schema/physical_alter.loup. The AlterInfo family (rename, '
             'add/drop/alter column, set default, add primary key, set/drop not null, partitioned/sorted by, '
             'nested field changes) with Copy, ToString and serialization, executed through the catalog (E06) '
             'and table rewrites in storage (E13). Depends on: E05, E06, E13. Tests: test/sql/alter (107). '
             'Done when: test/sql/alter passes unchanged.'),
            ('E16.13', 'DROP, ATTACH and DETACH operators', F, 'p1',
             'Upstream: src/execution/operator/schema/physical_drop.cpp, '
             'src/execution/operator/schema/physical_attach.cpp, '
             'src/execution/operator/schema/physical_detach.cpp. Loup: source/execution/operator/schema/. DROP '
             'of every catalog entry kind (CASCADE through the dependency manager, DROP SECRET via E24), '
             'ATTACH with its options (TYPE, READ_ONLY, STORAGE_VERSION, ENCRYPTION_KEY, BLOCK_SIZE, IF NOT '
             'EXISTS, OR REPLACE) and DETACH, calling the database manager (E13, E24). Depends on: E06, E13, '
             'E24, E09. Tests: test/sql/catalog/drop_create_rollback.test, test/sql/attach. Done when: these '
             'pass unchanged (test/sql/attach with E13).'),
            ('E16.14', 'Sequences: CREATE/ALTER SEQUENCE, nextval and currval', F, 'p1',
             'Upstream: src/function/scalar/sequence/nextval.cpp. Loup: '
             'source/function/scalar/sequence/nextval.loup. Sequence state under a lock, cycle and bounds '
             'errors, usage logged to the WAL and replayed (byte-compatible), currval before nextval errors, '
             'nextval in defaults. Depends on: E06, E13, E18. Tests: test/sql/catalog/sequence. Done when: the '
             'directory passes unchanged.'),
        ]},
        {"key": 'E16.s5', "title": 'Tests, sweeps and performance', "items": [
            ('E16.15', 'Unit tests for the conflict manager and DML sinks', T, 'p2',
             'Loup: tests/unit/execution/conflict_manager_test.lpscr, tests/unit/execution/dml_test.lpscr. '
             'Conflict registration and lookup, distinctness checks, batch merge ordering, the batch memory '
             'manager\'s throttling. '
             'Depends on: E16.2, E16.3. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E16.16', 'test/sql/insert, update, delete, returning and append pass unchanged', T, 'p1',
             'Tests: test/sql/insert (17), test/sql/update (35), test/sql/delete (22), test/sql/returning (7), '
             'test/sql/append (1). '
             'Done when: all 82 files pass unchanged.'),
            ('E16.17', 'test/sql/upsert, merge and constraints pass unchanged', T, 'p1',
             'Depends on: E17. '
             'Tests: test/sql/upsert (46), test/sql/merge (22), test/sql/constraints (50). '
             'Done when: all 118 files pass unchanged.'),
            ('E16.18', 'Performance: bulk insert, update, upsert and delete within 2x of the reference', T, 'p2',
             'Depends on: E35. '
             'Tests: benchmark/micro/update, benchmark/ingestion, benchmark/micro/index/insert. '
             'Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.'),
            ('E16.19', 'Native leak check of DML', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Long loops of INSERT, UPDATE, DELETE, upsert and MERGE with commits and rollbacks, and parallel '
             'batch inserts cancelled midway. '
             'Depends on: E35. '
             'Done when: memory is flat over the run.'),
        ]},
    ],
}
