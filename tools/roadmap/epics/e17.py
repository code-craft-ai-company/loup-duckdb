"""E17 Indexes: ART and the index framework (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E17', "title": 'E17 Indexes: ART and the index framework',
    "start": '2027-08-02', "end": '2028-01-28',
    "segments": [
        {"key": 'E17.s1', "title": 'Design and node memory', "items": [
            ('E17.1', 'Design: ART node pointers and node layouts over fixed-size buffers in Loup', T, 'p1',
             'Upstream: src/include/duckdb/execution/index/art/node.hpp, src/include/duckdb/execution/index/fixed_size_allocator.hpp. '
             'Loup: source/execution/index/art/. '
             'An ART node is a 64-bit IndexPointer (type and gate bits in the metadata byte, buffer id, offset); '
             'node structs (Node4/16/48/256, Node7/15/256 leaves, prefixes) are reinterpreted bytes inside '
             'fixed-size buffer segments, and those bytes are written to disk as they are. Decide typed views over '
             'byte buffers in Loup (no reinterpret_cast), how ARTOperator\'s and ARTScanner\'s templates over node '
             'types become Loup code, and the lock discipline (IndexLock). '
             'Depends on: E13. '
             'Done when: the note is agreed and E17.2 and E17.4 are written on it.'),
            ('E17.2', 'IndexPointer, FixedSizeAllocator and FixedSizeBuffer', F, 'p1',
             'Upstream: src/include/duckdb/execution/index/index_pointer.hpp, src/execution/index/fixed_size_allocator.cpp, '
             'src/execution/index/fixed_size_buffer.cpp. '
             'Loup: source/execution/index/fixed_size_allocator.loup, source/execution/index/fixed_size_buffer.loup. '
             'Segment allocation with per-buffer bitmasks, buffers loaded lazily from their block pointers, '
             'partial-block serialization through the partial block manager (E13), vacuum candidates by fill '
             'ratio, in-memory size accounting. Byte layout identical to the reference. '
             'Depends on: E17.1, E13. '
             'Tests: test/sql/index/art/memory, test/sql/index/art/storage/test_art_mem_limit.test. '
             'Done when: these pass and buffers written by the reference read back identically.'),
        ]},
        {"key": 'E17.s2', "title": 'Adaptive radix tree', "items": [
            ('E17.3', 'ART keys and the lookup, insert and delete operator', F, 'p1',
             'Upstream: src/execution/index/art/art_key.cpp, src/include/duckdb/execution/index/art/art_operator.hpp. '
             'Loup: source/execution/index/art/art_key.loup, source/execution/index/art/art_operator.loup. '
             'Order-preserving key encoding per type (big-endian with flipped sign bit, float and double mapping, '
             'strings with escaped zero bytes and a terminator, compound keys concatenated, row-id keys), and the '
             'templated Lookup, Insert and Delete walks with prefix splits and node growth/shrink. '
             'Depends on: E17.4, E17.5. '
             'Tests: test/sql/index/art/types, test/sql/index/art/multi_column. '
             'Done when: these pass unchanged and E17.16 ports test_art_keys.cpp.'),
            ('E17.4', 'ART inner nodes: Node4, Node16, Node48, Node256 and node dispatch', F, 'p1',
             'Upstream: src/execution/index/art/node.cpp, src/execution/index/art/base_node.cpp, '
             'src/execution/index/art/node48.cpp, src/execution/index/art/node256.cpp. '
             'Loup: source/execution/index/art/node.loup, source/execution/index/art/base_node.loup. '
             'Child insert and delete with grow (4 to 16 to 48 to 256) and shrink thresholds as upstream, '
             'GetChild/GetNextChild, Free, the verification and ToString used by tests. '
             'Depends on: E17.2. '
             'Tests: test/sql/index/art/nodes/test_art_node_4.test, test/sql/index/art/nodes/test_art_node_16.test, '
             'test/sql/index/art/nodes/test_art_node_48.test, test/sql/index/art/nodes/test_art_node_256.test. '
             'Done when: these pass unchanged.'),
            ('E17.5', 'ART leaves and prefixes: inlined row ids, gate nodes, Node7/15/256 leaves', F, 'p1',
             'Upstream: src/execution/index/art/leaf.cpp, src/execution/index/art/base_leaf.cpp, '
             'src/execution/index/art/node256_leaf.cpp, src/execution/index/art/prefix.cpp, '
             'src/execution/index/art/prefix_handle.cpp, src/execution/index/art/const_prefix_handle.cpp. '
             'Loup: source/execution/index/art/leaf.loup, source/execution/index/art/prefix.loup. '
             'Single row ids inlined in the pointer, duplicates in a nested ART under a gate node with byte '
             'leaves, prefix segments of fixed capacity (prefix count from storage info), and the deprecated leaf '
             'format kept for v1.0 storage (TransformToDeprecated and back). '
             'Depends on: E17.4. '
             'Tests: test/sql/index/art/nodes/test_art_leaf_coverage.test, test/sql/index/art/nodes/test_art_nested_leaf_coverage.test, '
             'test/sql/index/art/nodes/test_art_prefixes.test_slow, test/sql/index/art/nodes/test_art_prefix_transform_deprecated.test_slow. '
             'Done when: test/sql/index/art/nodes passes unchanged.'),
            ('E17.6', 'ART iterator and scanner: range scans and full scans', F, 'p1',
             'Upstream: src/execution/index/art/iterator.cpp, src/include/duckdb/execution/index/art/art_scanner.hpp. '
             'Loup: source/execution/index/art/iterator.loup, source/execution/index/art/art_scanner.loup. '
             'Iterator to the lower bound, Scan up to an upper bound with inclusive/exclusive ends and a max '
             'count, nested-leaf traversal; ARTScanner, the explicit-stack traversal used by vacuum, merge, '
             'serialization and verification. '
             'Depends on: E17.5. '
             'Tests: test/sql/index/art/scan/test_art_range_scan.test, test/sql/index/art/scan/test_art_negative_range_scan.test, '
             'test/sql/index/art/test_art_empty_close_range.test. '
             'Done when: these pass unchanged.'),
            ('E17.7', 'ART: insert, delete, search and constraint verification', F, 'p1',
             'Upstream: src/execution/index/art/art.cpp. '
             'Loup: source/execution/index/art/art.loup. '
             'ART construction, TryInitializeScan turning filter expressions into ranges, Search{Equal,Greater,Less,'
             'CloseRange}, Insert/Append with ConflictManager reporting, TryDelete, VerifyAppend/VerifyConstraint '
             'with the reference\'s messages for primary key, unique and foreign key violations, delta indexes for '
             'transaction-local changes. Serialization and vacuum in the same file are E17.9. '
             'Depends on: E17.3, E17.6, E16.s1. '
             'Tests: test/sql/index/art/insert_update_delete, test/sql/index/art/constraints. '
             'Done when: these pass unchanged.'),
            ('E17.8', 'ART bulk build and merge', F, 'p1',
             'Upstream: src/execution/index/art/art_builder.cpp, src/execution/index/art/art_merger.cpp. '
             'Loup: source/execution/index/art/art_builder.loup, source/execution/index/art/art_merger.loup. '
             'Build an ART from sorted keys without per-key inserts, merge thread-local ARTs (buffer id offsets, '
             'prefix and leaf merges), InsertMerge and RemovalMerge used by delta indexes and CREATE INDEX. '
             'Depends on: E17.7. '
             'Tests: test/sql/index/art/nodes/test_art_sparse_merge.test, test/sql/index/art/create_drop/test_art_create_many_duplicates.test. '
             'Done when: these pass unchanged.'),
            ('E17.9', 'ART serialization, deprecated-format writes and vacuum', F, 'p1',
             'Upstream: src/include/duckdb/execution/index/art/art.hpp. '
             'Loup: source/execution/index/art/art.loup. '
             'SerializeToDisk and SerializeToWAL with IndexStorageInfo, PrepareSerialize writing the deprecated '
             'leaf format for storage version 64 (v1.0.0), Deserialize and prefix-count detection, WritePartialBlocks, '
             'Vacuum moving segments out of sparse buffers. Byte-identical index blocks for storage versions 64-68. '
             'Depends on: E17.7, E17.2, E13. '
             'Tests: test/sql/index/art/storage, test/sql/index/art/vacuum. '
             'Done when: these pass unchanged and indexes written by the reference read back, and vice versa.'),
        ]},
        {"key": 'E17.s3', "title": 'Index framework and operators', "items": [
            ('E17.10', 'Bound and unbound indexes, index types and the ART index type', F, 'p1',
             'Upstream: src/execution/index/bound_index.cpp, src/execution/index/unbound_index.cpp, '
             'src/execution/index/index_type_set.cpp, src/execution/index/art/art_index.cpp, '
             'src/include/duckdb/execution/index/index_type.hpp, src/storage/index.cpp. '
             'Loup: source/execution/index/bound_index.loup, source/execution/index/unbound_index.loup. '
             'BoundIndex (locking, append, delete, verify, expression evaluation), UnboundIndex holding storage '
             'info and buffering replays (append/delete) until it is bound, the index type registry with ART as '
             'the built-in type and its create-plan callback, unknown index types kept unbound as the reference '
             'does. '
             'Depends on: E17.7, E06. '
             'Tests: test/sql/index/art/storage/test_art_buffered_replays_interleaved.test, '
             'test/sql/index/art/storage/test_art_buffered_replays_multi_col.test. '
             'Done when: these pass unchanged.'),
            ('E17.11', 'Table index lists: binding, lookup and constraint indexes per table', F, 'p1',
             'Upstream: src/storage/table_index_list.cpp. '
             'Loup: source/storage/table_index_list.loup. '
             'Per-table index list: bind unbound indexes on first use, find foreign-key indexes, verify foreign '
             'keys, merge checkpoint and delta indexes, collect storage infos for serialization, name lookups for '
             'DROP INDEX. '
             'Depends on: E17.10, E13. '
             'Tests: test/sql/index/art/constraints/test_art_eager_constraint_checking.test, '
             'test/sql/index/art/storage/test_art_names.test. '
             'Done when: these pass unchanged.'),
            ('E17.12', 'Index-backed constraint checks and conflict reporting', F, 'p1',
             'PRIMARY KEY, UNIQUE and FOREIGN KEY checks for E16 through the table index list: transaction-local '
             'delta indexes (deleted and appended keys in the same transaction), eager checking, the conflict '
             'manager\'s matches for upsert, and the reference\'s error texts. '
             'Depends on: E17.7, E17.11, E15. '
             'Tests: test/sql/index/art/constraints (26), test/sql/upsert/upsert_conflict_target_index.test. '
             'Done when: these pass unchanged.'),
            ('E17.13', 'CREATE INDEX operator and plan', F, 'p1',
             'Upstream: src/execution/operator/schema/physical_create_index.cpp, '
             'src/execution/physical_plan/plan_create_index.cpp. '
             'Loup: source/execution/operator/schema/physical_create_index.loup, '
             'source/execution/physical_plan/plan_create_index.loup. '
             'Plan: projection of key expressions plus row id, ordering, dispatch to the index type; operator: '
             'thread-local ARTs from sorted keys merged at the end, duplicate detection for UNIQUE ("Data contains '
             'duplicates on indexed column(s)"), expression indexes, IF NOT EXISTS, index options. '
             'Depends on: E17.8, E17.10. '
             'Tests: test/sql/index/art/create_drop, test/sql/index/create_index_options.test, '
             'test/sql/create/create_index_on_issue_13643.test. '
             'Done when: these pass unchanged.'),
            ('E17.14', 'Index scans in the table scan function', F, 'p1',
             'The index-scan path of the seq_scan table function (table_scan.cpp, ported in E09): DuckIndexScanState, '
             'TryScanIndex turning equality, IN and range filters on an indexed column into ART lookups, the '
             'index_scan_percentage and index_scan_max_count thresholds, and fetching rows by id. '
             'Depends on: E17.7, E09.s6. '
             'Tests: test/sql/index/art/scan (14). '
             'Done when: the directory passes unchanged and EXPLAIN shows index scans where the reference does.'),
            ('E17.15', 'Index persistence, WAL replay and vacuum rebuild', F, 'p1',
             'Indexes checkpointed with their tables, CREATE INDEX and index changes replayed from the WAL '
             '(buffered replays for unbound indexes), indexes rebuilt by vacuum when requested. '
             'Depends on: E17.9, E17.10, E13. '
             'Tests: test/sql/index/art/storage (24), test/configs/vacuum_rebuild_indexes_force_storage.json, '
             'test/sql/transactions/revert_commit_index_corruption_drop_table.test. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E17.s4', "title": 'Tests, sweep and performance', "items": [
            ('E17.16', 'Port test_art_index.cpp and test_art_keys.cpp as Loup unit tests', T, 'p2',
             'Loup: tests/unit/execution/index/. '
             'The same assertions as the upstream C++ tests (key encoding order, node transitions, concurrent '
             'appends with lookups). '
             'Depends on: E17.3, E17.7. '
             'Tests: test/sql/index/test_art_index.cpp, test/sql/index/test_art_keys.cpp. '
             'Done when: the ported tests pass in interpreted and native modes.'),
            ('E17.17', 'Unit tests for the fixed-size allocator and node layouts', T, 'p2',
             'Loup: tests/unit/execution/index/fixed_size_allocator_test.lpscr. '
             'Allocation, free, vacuum and serialization round trips of buffers; byte images of each node type '
             'compared with images produced by the reference build. '
             'Depends on: E17.2, E17.4, E17.5. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E17.18', 'test/sql/index passes unchanged', T, 'p1',
             'Depends on: E13, E15, E16. '
             'Tests: test/sql/index (145: art 144, create_index_options.test). '
             'Done when: all 145 files pass unchanged.'),
            ('E17.19', 'Performance: index lookups, range scans, inserts and CREATE INDEX within 2x', T, 'p2',
             'Depends on: E35. '
             'Tests: benchmark/micro/index. '
             'Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.'),
            ('E17.20', 'Native leak check of indexes', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Long loops of inserts, deletes and updates on indexed tables with checkpoints, vacuum and rollbacks, '
             'repeated CREATE and DROP INDEX. '
             'Depends on: E35. '
             'Done when: memory is flat over the run and in-memory index size returns to its baseline.'),
        ]},
    ],
}
