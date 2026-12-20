"""E13 Storage engine: byte-compatible .duckdb files, WAL, buffers (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

# Byte compatibility in this epic means: a file written by the reference DuckDB v1.5.6 build opens in loup-duckdb and
# a file written by loup-duckdb opens in the reference, for the named storage version(s), and a deterministic
# single-threaded workload gives identical bytes once the random fields are pinned (see E13.55).
RT = ('Done when: byte compatibility with the reference DuckDB v1.5.6 for storage versions 64-68 (serialization '
      'versions 1-7), checked by round-tripping files both ways with tools/storage-diff (E13.55), and the named tests pass '
      'unchanged.')

EPIC = {
    "key": 'E13', "title": 'E13 Storage engine: byte-compatible .duckdb files, WAL, buffers',
    "start": '2027-05-03', "end": '2027-12-31',
    "segments": [
        {"key": 'E13.s1', "title": 'Loup design and storage format foundations', "items": [
            ('E13.1', 'Design: byte buffers, pinned blocks and memory ownership in Loup', T, 'p1',
             'Upstream: src/include/duckdb/storage/buffer/buffer_handle.hpp, src/include/duckdb/storage/buffer/block_handle.hpp, '
             'src/include/duckdb/storage/buffer_manager.hpp. Loup: source/storage/buffer/. Decide how a pinned block '
             '(BufferHandle over a FileBuffer) is exposed to Loup code: a bounds-checked byte view whose lifetime is tied to '
             'the pin, little-endian unaligned Load/Store helpers, and no raw pointers that outlive an unpin. Decide how '
             'BlockHandle weak references from the eviction queue map onto Loup reference counting, and how memory comes '
             'from the platform allocator (no libc). Write it up in specs/ with a prototype of BufferHandle and '
             'MemoryStream over a pinned block. Depends on: E01, E02, E03. Done when: the design is reviewed and the prototype passes its unit tests in '
             'tests/unit/storage natively on the libOS lane.'),
            ('E13.2', 'Design: storage class hierarchies, segment trees and concurrency in Loup', T, 'p1',
             'Upstream: src/include/duckdb/storage/table/column_data.hpp, src/include/duckdb/storage/table/row_group.hpp, '
             'src/include/duckdb/storage/table/row_group_collection.hpp. Loup: source/storage/table/. Map the virtual '
             'ColumnData hierarchy (standard, validity, list, array, struct, variant, geo, row id) and the CheckpointWriter/'
             'TableDataWriter/RowGroupWriter hierarchies onto Loup (closed sum types or interfaces), shared_ptr ownership of '
             'RowGroup and ColumnData inside collections that are swapped on ALTER, lazily loaded segment trees guarded by '
             'segment locks, and the threading model of checkpoint tasks and parallel scans on the E09 scheduler. Depends on: '
             'E01, E09. Done when: the design is reviewed and a lazily loading segment tree prototype passes concurrent '
             'unit tests in tests/unit/storage.'),
            ('E13.3', 'Storage constants and version tables (generated from version_map.json)', F, 'p1',
             'Upstream: src/storage/storage_info.cpp, src/storage/version_map.json. Loup: source/storage/storage_info.loup. '
             'The storage and serialization version tables are generated from version_map.json (the E00 generator, as '
             'scripts/generate_storage_info.py does upstream): storage versions 64-68 readable, 64 written by default, '
             'serialization versions 1-7 with default 1. GetStorageVersionName, GetSerializationVersion, '
             'GetSerializationCandidates, GetDuckDBVersions, block allocation size checks (power of two, 16 KiB to 256 KiB) '
             'and block header size checks, with the reference error texts. Depends on: E00, E02. Tests: '
             'test/sql/storage/storage_versions.test, test/sql/storage/storage_version_65.test, '
             'test/sql/attach/attach_storage_version.test. Done when: the generated tables equal the upstream ones entry for '
             'entry and the tests pass unchanged.'),
            ('E13.4', 'Main header, database headers and file creation/loading', F, 'p1',
             'Upstream: src/storage/single_file_block_manager.cpp, src/storage/magic_bytes.cpp, '
             'src/include/duckdb/storage/magic_bytes.hpp. Loup: source/storage/single_file_block_manager.loup. The 4096-byte '
             'main header (checksum, DUCK magic at offset 8, version number, 4 flags, 32-byte library version and source id '
             'strings, encryption metadata, 16-byte db identifier, canary, IV, tag, zero-filled when unencrypted) and the two '
             'alternating database headers at 4096 and 8192 (iteration, meta block, free list, block count, block alloc size, '
             'vector size, serialization compatibility, which is absent and taken as 1 for version 64). The db identifier is '
             'random from version 67 on. Unsupported-version and not-a-DuckDB-file errors must match. Depends on: E01, E02. '
             'Tests: test/sql/storage/test_store_integers.test, test/sql/storage/test_empty_shutdown.test, '
             'test/sql/storage/unicode_filename.test, test/sql/storage/checkpoint_abort_before_header.test_slow, '
             'test/sql/attach/attach_custom_block_size.test. ' + RT),
            ('E13.5', 'Block I/O, block checksums, free list and file truncation', F, 'p1',
             'Upstream: src/storage/single_file_block_manager.cpp, src/storage/block.cpp. Loup: '
             'source/storage/single_file_block_manager.loup. Blocks start at 3*4096, each with an 8-byte checksum header '
             '(src/common/checksum.cpp, bit-exact) over block_alloc_size minus the header. Free-list and multi-use block '
             'bookkeeping (MarkBlockAsModified, reference counts, free blocks reused in ascending order), the free list written '
             'to metadata blocks, TrimFreeBlocks and Truncate of trailing free blocks, ReadBlocks batching and Prefetch, '
             'VerifyBlocks under block_verification. The corrupt-checksum error text must match. Depends on: E13.4, E02. Tests: '
             'test/sql/storage/checkpoint_abort_after_free_list.test_slow, '
             'test/sql/storage/checkpoint_abort_before_truncate.test_slow, test/sql/storage/reclaim_space, '
             'test/sql/storage/test_checksum.cpp, test/configs/block_verification.json. ' + RT),
        ]},
        {"key": 'E13.s2', "title": 'Buffer management and memory', "items": [
            ('E13.6', 'Blocks, block handles and the BlockManager interface', F, 'p1',
             'Upstream: src/storage/buffer/block_handle.cpp, src/storage/buffer/buffer_handle.cpp, '
             'src/storage/buffer/block_manager.cpp, src/storage/buffer/buffer_pool_reservation.cpp, '
             'src/include/duckdb/storage/block.hpp, src/include/duckdb/storage/block_manager.hpp, '
             'src/include/duckdb/storage/in_memory_block_manager.hpp, src/include/duckdb/storage/database_size.hpp. Loup: '
             'source/storage/buffer/. BlockHandle states (loaded, unloaded), pin counts, MANAGED/BLOCK/TINY buffer types, '
             'RegisterBlock and ConvertToPersistent, memory reservations per handle, and the in-memory block manager that '
             'never writes. Depends on: E13.1, E02. Done when: unit tests in tests/unit/storage pass and blocks round-trip through pin, '
             'unpin, evict and reload.'),
            ('E13.7', 'Buffer pool and eviction queues', F, 'p1',
             'Upstream: src/storage/buffer/buffer_pool.cpp. Loup: source/storage/buffer/buffer_pool.loup. One eviction queue '
             'per FileBufferType with sequence numbers, dead-node purging (the purge queue thresholds), memory_limit '
             'enforcement with EvictBlocks, per-tag memory accounting for duckdb_memory(), and the exact Out of Memory Error '
             'texts. Depends on: E13.6, E01. Tests: test/sql/storage/test_eviction_queue_and_memory_blocks.test_slow, '
             'test/sql/storage/test_purge_queue.test_slow, test/sql/pragma/test_memory_limit.test, '
             'test/api/test_buffer_pool_eviction.cpp. Done when: the tests pass unchanged and memory use stays under '
             'memory_limit on the out-of-core suite.'),
            ('E13.8', 'StandardBufferManager', F, 'p1',
             'Upstream: src/storage/standard_buffer_manager.cpp, src/storage/buffer_manager.cpp. Loup: '
             'source/storage/standard_buffer_manager.loup. Allocate, Pin, Unpin, ReAllocate, temporary (spillable) buffers '
             'written to and read from the temporary file manager, small-buffer handling, max_memory and '
             'temp_directory settings, encrypted temporary buffers, and the GetMemoryUsageInfo view. Depends on: E13.7, '
             'E13.10. Tests: test/sql/storage/buffer_manager, test/sql/storage/buffer_manager.test_slow, '
             'test/sql/storage/buffer_manager_temp_dir.test, test/sql/storage/test_buffer_manager.cpp. Done when: the tests '
             'pass unchanged.'),
            ('E13.9', 'Block allocator and arena allocator', F, 'p1',
             'Upstream: src/storage/block_allocator.cpp, src/storage/arena_allocator.cpp, '
             'src/include/duckdb/common/arena_containers/. Loup: source/storage/block_allocator.loup. The block allocator '
             'that hands out block-sized buffers from a reserved virtual range with thread-local caches and periodic flush to '
             'the OS (block_allocator_memory setting), and the arena allocator with chunk growth and arena containers. Uses '
             'the platform layer for virtual memory reservation. Depends on: E01. Tests: '
             'test/configs/block_allocator_100mib.json, test/api/test_block_allocator_tls.cpp. Done when: the suite passes '
             'under block_allocator_100mib.json and the allocator unit tests pass.'),
            ('E13.10', 'Temporary file manager and spilling to disk', F, 'p1',
             'Upstream: src/storage/temporary_file_manager.cpp, src/include/duckdb/storage/buffer/temporary_file_information.hpp. '
             'Loup: source/storage/temporary_file_manager.loup. Temporary files of size-classed slots (32 KiB to 224 KiB and '
             'full blocks), adaptive zstd compression of spilled buffers with the level search (Depends on ask A3), '
             'encryption of temporary files, max_temp_directory_size and its error text, cleanup on shutdown, and '
             'duckdb_temporary_files(). Temporary files are private to one process, so they need not be byte-identical. '
             'Depends on: E13.8, E01, E29. Tests: test/sql/storage/temp_directory, test/sql/outofcore, '
             'test/sql/storage/buffer_manager/larger_than_memory_aggregate.test_slow. Done when: the tests pass unchanged.'),
            ('E13.11', 'Temporary memory manager', F, 'p1',
             'Upstream: src/storage/temporary_memory_manager.cpp. Loup: source/storage/temporary_memory_manager.loup. '
             'Memory reservations that hash join, aggregate, sort and window states request and give back, with the '
             'fair-share optimisation over the active states and the minimum reservation rules. Depends on: E13.8. Tests: '
             'test/common/test_temporary_memory_manager.cpp, test/sql/outofcore/out_of_core_hash_join.test_slow, '
             'test/sql/outofcore/out_of_core_aggregation.test_slow. Done when: the unit test port passes and the out-of-core '
             'tests pass unchanged.'),
            ('E13.12', 'Temporary files uncompressed until the codec package\'s zstd lands', F, 'p2',
             'Upstream: src/storage/temporary_file_manager.cpp. Loup: source/storage/temporary_file_manager.loup. Until '
             'the codec package\'s zstd (ask A8, accepted in E36.24) is reachable, write temporary buffers uncompressed. The format is '
             'process-private, so this is allowed. E29.16 then switches to zstd. Depends on: E13.10. Tests: '
             'test/sql/storage/temp_directory. Done when: the temp_directory and outofcore tests pass without the codec.'),
        ]},
        {"key": 'E13.s3', "title": 'Metadata and partial blocks', "items": [
            ('E13.13', 'Metadata manager, reader and writer', F, 'p1',
             'Upstream: src/storage/metadata/metadata_manager.cpp, src/storage/metadata/metadata_reader.cpp, '
             'src/storage/metadata/metadata_writer.cpp. Loup: source/storage/metadata/. Metadata blocks of 64 sub-blocks, '
             'MetaBlockPointer (56-bit block id, 8-bit index, offset), sub-block chains with next pointers, free sub-block '
             'tracking written in the free list, zero-filled leftover bytes, block relocation (ConvertToTransient) and '
             'pragma_metadata_info. Depends on: E13.5, E02. Tests: test/sql/storage/metadata, '
             'test/sql/pragma/test_metadata_info.test, test/sql/storage/relocate_metadata.test_slow. ' + RT),
            ('E13.14', 'Partial block manager', F, 'p1',
             'Upstream: src/storage/partial_block_manager.cpp, src/include/duckdb/storage/partial_block_manager.hpp. Loup: '
             'source/storage/partial_block_manager.loup. Packing several small segments into one block (the max_partial_block '
             'and fill-ratio rules), uninitialized regions and free space zeroed before the write exactly as upstream, '
             'merging partial blocks, and flushing on checkpoint end. Depends on: E13.13. Tests: '
             'test/sql/storage/partial_blocks, test/sql/storage/compact_block_size. ' + RT),
            ('E13.15', 'Per-column metadata blocks and metadata reuse', F, 'p1',
             'Upstream: src/storage/table/per_column_metadata_blocks.cpp. Loup: '
             'source/storage/table/per_column_metadata_blocks.loup. The serialization-version-6 layout that writes each '
             'column of a row group to its own metadata chain so unchanged columns and tables keep their metadata across '
             'checkpoints. Older serialization versions keep the single-chain layout. Depends on: E13.13, E13.25. Tests: '
             'test/sql/storage/metadata/full_table_metadata_reuse_v7.test, '
             'test/sql/storage/metadata/partial_column_metadata_reuse_v7.test, '
             'test/sql/storage/metadata/partial_column_metadata_reuse_drop_column.test. ' + RT),
        ]},
        {"key": 'E13.s4', "title": 'Column data and segments', "items": [
            ('E13.16', 'Segment trees and column segments', F, 'p1',
             'Upstream: src/storage/table/column_segment.cpp, src/storage/data_pointer.cpp, '
             'src/include/duckdb/storage/table/segment_tree.hpp, src/include/duckdb/storage/table/segment_base.hpp, '
             'src/include/duckdb/storage/table/segment_lock.hpp, src/include/duckdb/storage/table/column_segment_tree.hpp, '
             'src/include/duckdb/storage/table/row_group_segment_tree.hpp. Loup: source/storage/table/column_segment.loup. The '
             'lazily loaded segment tree with binary search by row, transient and persistent column segments, '
             'ConvertToPersistent, segment state (overflow block ids) and DataPointer serialization. Depends on: E13.2, '
             'E13.6. Tests: test/sql/storage/storage_exceeds_single_block.test, test/sql/storage/test_unaligned_scan.test, '
             'test/sql/storage/issue3789_node_segment_tree.test. ' + RT),
            ('E13.17', 'ColumnData base: append, scan, fetch and persistence', F, 'p1',
             'Upstream: src/storage/table/column_data.cpp. Loup: source/storage/table/column_data.loup. Per-column append '
             'states, vector-by-vector scans with skip and partial scans, FetchRow, filter pushdown into segments, '
             'statistics merging, update dispatch to update segments, PersistentColumnData serialization (data pointers, '
             'statistics, child columns) and the "Cannot create index with outstanding updates" check. Depends on: E13.16, '
             'E14. Tests: test/sql/storage/test_storage_scan.test, test/sql/storage/storage_types.test, '
             'test/sql/storage/test_store_nulls_strings.test. ' + RT),
            ('E13.18', 'Standard, validity and row-id column data', F, 'p1',
             'Upstream: src/storage/table/standard_column_data.cpp, src/storage/table/validity_column_data.cpp, '
             'src/storage/table/row_id_column_data.cpp. Loup: source/storage/table/standard_column_data.loup. A standard '
             'column is its data plus a validity child, row-id columns are virtual and never stored. Depends on: E13.17. '
             'Tests: test/sql/storage/types/test_hugeint_storage.test, test/sql/storage/types/test_interval_storage.test, '
             'test/sql/storage/types/test_bit_storage.test, test/sql/storage/null_byte_storage.test. ' + RT),
            ('E13.19', 'List, array and struct column data', F, 'p1',
             'Upstream: src/storage/table/list_column_data.cpp, src/storage/table/array_column_data.cpp, '
             'src/storage/table/struct_column_data.cpp. Loup: source/storage/table/list_column_data.loup. Lists store u64 '
             'offsets plus a child column, arrays a fixed-size child, structs one column per field plus validity, with '
             'struct field pushdown (only the scanned children are read). Depends on: E13.18. Tests: '
             'test/sql/storage/types/list, test/sql/storage/types/struct, test/sql/storage/types/map, '
             'test/sql/storage/nested, test/sql/storage/issue7582_list_storage.test, test/sql/storage/filter_pushdown_struct.test. '
             + RT),
            ('E13.20', 'VARIANT column data', F, 'p2',
             'Upstream: src/storage/table/variant_column_data.cpp, src/include/duckdb/storage/table/variant_column_data.hpp. '
             'Loup: source/storage/table/variant_column_data.loup. VARIANT stored as its unshredded struct representation '
             'plus optional shredded sub-columns, scans that reassemble values, and lookups of shredded fields for '
             'variant_extract pushdown. Depends on: E13.19, E03. Tests: test/sql/storage/types/variant, '
             'test/configs/variant_vector.json. ' + RT),
            ('E13.21', 'VARIANT shredding and unshredding on checkpoint', F, 'p2',
             'Upstream: src/storage/table/variant/variant_shredding.cpp, src/storage/table/variant/variant_unshredding.cpp. '
             'Loup: source/storage/table/variant/. Choosing the shredded layout from the collected shredding statistics, '
             'writing typed sub-columns, and unshredding back for scans and ALTER. The chosen layout must be the reference\'s '
             'for byte compatibility. Depends on: E13.20, E14. Tests: test/sql/storage/types/variant/append_shredded.test, '
             'test/sql/storage/types/variant/variant_case_sensitive_fields_shredded.test, '
             'test/sql/storage/types/variant/variant_extract_stats.test. ' + RT),
            ('E13.22', 'GEOMETRY column data', F, 'p2',
             'Upstream: src/storage/table/geo_column_data.cpp. Loup: source/storage/table/geo_column_data.loup. GEOMETRY '
             'stored as WKB with shredding into specialised point/line/polygon layouts on checkpoint, and below '
             'serialization version 7 rewritten as the legacy spatial GEOMETRY blob type. Depends on: E13.19, E03. Tests: '
             'test/sql/types/geo/geometry_persist.test, test/sql/types/geo/geometry_persist_wal.test, '
             'test/sql/types/geo/geometry_shred.test, test/sql/types/geo/geometry_storage_version.test. ' + RT),
            ('E13.23', 'Update segments', F, 'p1',
             'Upstream: src/storage/table/update_segment.cpp. Loup: source/storage/table/update_segment.loup. '
             'Per-vector UpdateInfo version chains with per-type fetch, merge and rollback functions, '
             'committed and uncommitted reads, update statistics, the "Conflict on update!" check, and cleanup '
             'when the lowest active transaction passes. Depends on: E13.17, E15. Tests: '
             'test/sql/storage/update, test/sql/storage/mix. Done when: the tests pass unchanged, including '
             'under test/configs/force_storage.json.'),
            ('E13.24', 'Overflow strings written to disk', F, 'p1',
             'Upstream: src/storage/checkpoint/write_overflow_strings_to_disk.cpp, '
             'src/include/duckdb/storage/checkpoint/string_checkpoint_state.hpp. Loup: '
             'source/storage/checkpoint/write_overflow_strings_to_disk.loup. Strings longer than the in-segment limit are '
             'written to overflow blocks as chained blocks with a length prefix, and the overflow block ids are kept in the '
             'segment state. Depends on: E13.16, E14. Tests: test/sql/storage/overflow_strings, '
             'test/sql/storage/test_big_strings.test_slow, test/sql/storage/storage_exceeds_block_large_string.test. ' + RT),
        ]},
        {"key": 'E13.s5', "title": 'Row groups and tables', "items": [
            ('E13.25', 'RowGroup: scans, zonemaps, fetch, append, update and alter (row_group.cpp, scan side)', F, 'p1',
             'Upstream: src/storage/table/row_group.cpp. Loup: source/storage/table/row_group.loup. Lazy column loading, '
             'InitializeScan with row-id filters, CheckZonemap and CheckZonemapSegments to skip vectors and segments, '
             'Scan/ScanCommitted, Fetch/FetchRow, append and revert, Update/UpdateColumn, AddColumn, RemoveColumn and '
             'AlterType producing a new row group. Depends on: E13.17, E15. Tests: test/sql/storage/test_storage_scan.test, '
             'test/sql/storage/lazy_load/lazy_load_limit.test, test/sql/storage/alter. Done when: the tests pass unchanged.'),
            ('E13.26', 'RowGroup: checkpoint and serialization (row_group.cpp, write side)', F, 'p1',
             'Upstream: src/storage/table/row_group.cpp. Loup: source/storage/table/row_group.loup. WriteToDisk per column '
             'through the column checkpointer, CheckpointDeletes, RowGroupPointer serialization (column pointers, delete '
             'pointers, per-column writes from serialization version 6), Deserialize, metadata reuse for unchanged columns, '
             'GetColumnSegmentInfo for pragma_storage_info. Depends on: E13.25, E13.13, E13.35. Tests: '
             'test/sql/storage/delete, test/sql/storage/partial_delete_checkpoint_mask.test, '
             'test/sql/storage/full_vector_delete_checkpoint.test, test/sql/pragma/test_storage_info.test. ' + RT),
            ('E13.27', 'RowGroupCollection: append, scan, fetch, delete and update', F, 'p1',
             'Upstream: src/storage/table/row_group_collection.cpp. Loup: source/storage/table/row_group_collection.loup. '
             'Appends that open a new row group at row_group_size, parallel scan morsels, Chunks iteration, Fetch, Delete '
             'grouped by row group, Update and UpdateColumn, RemoveFromIndexes, CommitAppend/RevertAppend, MergeStorage of '
             'optimistic collections. Depends on: E13.25. Tests: test/sql/storage/parallel, '
             'test/sql/storage/checkpointed_self_append.test, test/sql/storage/many_self_append.test, '
             'test/sql/storage/test_large_inserts_single_transaction.test_slow. Done when: the tests pass unchanged.'),
            ('E13.28', 'RowGroupCollection: checkpoint tasks, vacuum and ALTER', F, 'p1',
             'Upstream: src/storage/table/row_group_collection.cpp. Loup: source/storage/table/row_group_collection.loup. '
             'Checkpoint split into per-row-group tasks on the scheduler, vacuum that merges row groups with many deletes '
             '(the merge thresholds decide the output layout, so they must match), AddColumn/RemoveColumn/AlterType '
             'producing a new collection, VerifyNewConstraint, partition statistics. Depends on: E13.27, E13.26, E09. Tests: '
             'test/sql/storage/vacuum, test/sql/vacuum, test/sql/attach/attach_checkpoint_vacuum.test, '
             'test/sql/storage/checkpoint/keep_small_row_groups.test_slow. ' + RT),
            ('E13.29', 'Scan, append, delete and update states, storage index and table statistics', F, 'p1',
             'Upstream: src/storage/table/scan_state.cpp, src/storage/storage_index.cpp, src/storage/table/table_statistics.cpp, '
             'src/storage/table/persistent_table_data.cpp, src/include/duckdb/storage/table/append_state.hpp, '
             'src/include/duckdb/storage/table/delete_state.hpp, src/include/duckdb/storage/table/update_state.hpp, '
             'src/include/duckdb/storage/table_io_manager.hpp, src/include/duckdb/storage/table_storage_info.hpp. Loup: '
             'source/storage/table/scan_state.loup. Collection, row group and column scan states, StorageIndex paths into '
             'nested columns, TableStatistics with the persisted reservoir table sample (random, so pinned in E13.55). '
             'Depends on: E13.17, E14. Tests: test/sql/storage/distinct_statistics_storage.test, '
             'test/sql/storage/test_show_tables_persistent.test. ' + RT),
            ('E13.30', 'Row group reordering for ordered scans', F, 'p2',
             'Upstream: src/storage/table/row_group_reorderer.cpp. Loup: source/storage/table/row_group_reorderer.loup. '
             'Order row groups by min or max statistics (numeric or string, with NULLS FIRST/LAST and offsets) so that '
             'TopN and ORDER BY ... LIMIT scans stop early, for the optimizer\'s row group pruner. Depends on: E13.29, E08. '
             'Tests: test/sql/topn/test_top_n_nulls_row_group_pruner.test, '
             'test/sql/topn/test_top_n_distinct_row_group_pruner.test. Done when: the tests pass unchanged.'),
            ('E13.31', 'DataTable: scans, appends and merging local storage (data_table.cpp, read/append side)', F, 'p1',
             'Upstream: src/storage/data_table.cpp, src/include/duckdb/storage/table/data_table_info.hpp. Loup: '
             'source/storage/data_table.loup. DataTableInfo, constructors for new/added/removed/altered columns, '
             'InitializeScan and parallel scans, Fetch, LocalAppend and FinalizeLocalAppend, the append lock, '
             'LocalMerge of optimistic collections, CommitAppend/RevertAppend, WriteToLog, ScanTableSegment, and the '
             '"Transaction conflict: attempting to insert into table" errors. Depends on: E13.27, E15. Tests: '
             'test/sql/storage/append_strings_to_persistent.test, test/sql/storage/test_truncate_persistent.test, '
             'test/sql/storage/test_store_tpch_complex.test_slow. Done when: the tests pass unchanged.'),
            ('E13.32', 'DataTable: deletes, updates, index hooks and checkpoint (data_table.cpp, write side)', F, 'p1',
             'Upstream: src/storage/data_table.cpp. Loup: source/storage/data_table.loup. Delete and Update with their '
             'state, AppendToIndexes/RemoveFromIndexes/RevertIndexAppend, VacuumIndexes and RebuildIndexes hooks, '
             'Checkpoint, CommitDropColumn and CommitDropTable, GetStorageInfo. Constraint semantics are E16 and index '
             'structures E17; this item ports the storage side they call. Depends on: E13.31, E16, E17. Tests: '
             'test/sql/storage/commit_index_deletes.test, test/sql/storage/test_index_checkpoint.test, '
             'test/sql/storage/test_ignore_duplicate_deletes_unique_index.test. Done when: the tests pass unchanged.'),
            ('E13.33', 'Optimistic writes of large uncommitted appends', F, 'p1',
             'Upstream: src/storage/optimistic_data_writer.cpp, src/include/duckdb/storage/optimistic_data_writer.hpp. Loup: '
             'source/storage/optimistic_data_writer.loup. Large transaction-local appends written to blocks before commit, '
             'per-row-group flushing, and freeing the blocks on rollback. Depends on: E13.27, E15. Tests: '
             'test/sql/storage/optimistic_write. ' + RT),
        ]},
        {"key": 'E13.s6', "title": 'Checkpointing', "items": [
            ('E13.34', 'Checkpoint manager and catalog checkpoint', F, 'p1',
             'Upstream: src/storage/checkpoint_manager.cpp, src/include/duckdb/storage/checkpoint/checkpoint_options.hpp, '
             'src/function/table/checkpoint.cpp. Loup: source/storage/checkpoint_manager.loup. CHECKPOINT and FORCE '
             'CHECKPOINT, the catalog written in dependency order (schemas, types, sequences, tables with their data, views, '
             'macros, indexes) to the metadata chain, LoadCheckpoint reading it back, the checkpoint/abort debug hooks '
             '(checkpoint_abort), and the "Could not checkpoint" errors. Depends on: E13.13, E06. Tests: '
             'test/sql/storage/checkpoint, test/sql/storage/many_checkpoints.test, '
             'test/sql/storage/checkpoint_abort.test_slow, test/sql/storage/catalog. ' + RT),
            ('E13.35', 'Table data writer, table data reader and row group writer', F, 'p1',
             'Upstream: src/storage/checkpoint/table_data_writer.cpp, src/storage/checkpoint/table_data_reader.cpp, '
             'src/storage/checkpoint/row_group_writer.cpp, src/include/duckdb/storage/index_storage_info.hpp. Loup: '
             'source/storage/checkpoint/. Table statistics serialized as one unit, row group pointers, index storage infos '
             'after the data, and the reader that defers row group loading. Depends on: E13.34, E17. Tests: '
             'test/sql/storage/test_unique_index_checkpoint.test, test/sql/storage/shutdown_unique_index.test. ' + RT),
            ('E13.36', 'Column data checkpointer and column checkpoint state', F, 'p1',
             'Upstream: src/storage/table/column_data_checkpointer.cpp, src/storage/table/column_checkpoint_state.cpp. '
             'Loup: source/storage/table/column_data_checkpointer.loup. Analysis over every candidate compression method, '
             'choosing the smallest estimate with the reference tie-breaking and forced or disabled methods, compressing '
             'into segments that go into partial blocks, zeroing unused bytes, and skipping unchanged columns. Depends on: '
             'E13.14, E14. Tests: test/sql/storage/partial_delete_pending_compress.test, '
             'test/sql/storage/piecemeal_delete_checkpoint_compress.test, '
             'test/sql/storage/checkpoint_with_pending_updates.test_slow, '
             'test/sql/storage/compact_block_size/ensure_bitpacking.test. ' + RT),
            ('E13.37', 'In-memory checkpoints and compressed in-memory databases', F, 'p2',
             'Upstream: src/storage/table/in_memory_checkpoint.cpp. Loup: source/storage/table/in_memory_checkpoint.loup. '
             'The in-memory checkpointer that compresses row groups into in-memory blocks when compression is enabled for '
             'in-memory databases. Depends on: E13.36. Tests: test/sql/storage/memory, test/configs/compressed_in_memory.json, '
             'test/sql/storage/attach/attach_autocheckpoint_in_memory.test. Done when: the tests pass unchanged and the '
             'suite passes under compressed_in_memory.json.'),
        ]},
        {"key": 'E13.s7', "title": 'Write-ahead log, recovery and the storage manager', "items": [
            ('E13.38', 'WAL writer', F, 'p1',
             'Upstream: src/storage/write_ahead_log.cpp, src/transaction/wal_write_state.cpp, '
             'src/include/duckdb/storage/write_ahead_log.hpp. Loup: source/storage/write_ahead_log.loup. The version entry '
             '(WAL version 2, 3 when encrypted, with the checkpoint iteration), every WALType entry (catalog, USE_TABLE, '
             'INSERT_TUPLE, ROW_GROUP_DATA for optimistic writes, DELETE_TUPLE, UPDATE_TUPLE, ALTER_INFO, SEQUENCE_VALUE, '
             'CHECKPOINT, WAL_FLUSH), each framed as u64 size, u64 checksum, payload, and the commit-time WAL write of a '
             'transaction\'s undo buffer. Depends on: E13.31, E15, E02. Tests: test/sql/storage/wal, '
             'test/configs/wal_verification.json, test/persistence/test_file_matches_wal.cpp. Done when: .wal files are '
             'byte-identical to the reference\'s for the same workload, each side replays the other\'s WAL, and the tests pass '
             'unchanged.'),
            ('E13.39', 'WAL replay and recovery', F, 'p1',
             'Upstream: src/storage/wal_replay.cpp. Loup: source/storage/wal_replay.loup. Two-pass replay (scan for the '
             'last complete flush, then apply), checksum mismatch and torn tail handling, version errors, replay of every '
             'entry type including index data, and recovery of a checkpoint interrupted mid-way through .wal.checkpoint '
             'merged into .wal.recovery and moved over the main WAL. Depends on: E13.38, E13.34. Tests: '
             'test/sql/storage/wal, test/sql/storage/concurrent_wal, test/sql/storage/test_read_only_wal_replay.test, '
             'test/sql/storage/commit_abort.test, test/sql/storage/shutdown_running_transaction.test. Done when: the tests '
             'pass unchanged and WALs written by the reference replay to the same database state.'),
            ('E13.40', 'Storage manager: open, load, WAL lifecycle and automatic checkpoints', F, 'p1',
             'Upstream: src/storage/storage_manager.cpp, src/include/duckdb/storage/storage_options.hpp, '
             'src/include/duckdb/storage/object_cache.hpp. Loup: source/storage/storage_manager.loup. Opening or creating '
             'the file, loading the checkpoint then replaying the WAL, WAL paths and size, commit state with row group '
             'data, IsCheckpointClean, automatic checkpoint at checkpoint_threshold, the row_group_size limits (above '
             '122880 needs serialization version 4), GetDatabaseSize, and the per-database ObjectCache. Depends on: E13.39, '
             'E24. Tests: test/sql/storage/attach, test/sql/storage/test_empty_table.test, '
             'test/sql/attach/attach_database_size.test, test/sql/storage/test_database_size.cpp. Done when: the tests pass '
             'unchanged.'),
        ]},
        {"key": 'E13.s8', "title": 'Storage versions, ATTACH and encryption', "items": [
            ('E13.41', 'Reading storage versions 64 to 68', F, 'p1',
             'Upstream: src/storage/storage_info.cpp. Loup: source/storage/. Every version-gated read path: files from '
             'v0.9.0 to v1.5.6 with serialization versions 1-7 (HLL v1 and v2 statistics, DICTIONARY/FSST segments, '
             'single-chain and per-column metadata, legacy geometry), and the reference error for versions outside 64-68. '
             'Depends on: E13.40, E14. Tests: test/sql/storage_version, test/sql/storage/bc, test/storage/bc, '
             'test/configs/storage_compatibility.json. Done when: the database files in test/sql/storage_version and '
             'test/storage/bc open with identical query results, and files written by the reference at each '
             'serialization version open in loup-duckdb.'),
            ('E13.42', 'Writing chosen storage versions', F, 'p1',
             'Upstream: src/storage/storage_info.cpp. Loup: source/storage/. storage_compatibility_version and ATTACH ... '
             '(STORAGE_VERSION ...) select the serialization version, which picks the header version number (64 to 68) '
             'and every version-gated writer: HLL_V1 below 3, zstd and roaring from 4 (roaring for BOOL from 7), '
             'DICT_FSST from 5 replacing DICTIONARY and FSST, per-column metadata from 6, GEOMETRY and VARIANT layouts '
             'from 7, the db identifier from 67. Depends on: E13.41. Tests: test/sql/attach/attach_storage_version.test, '
             'test/sql/attach/attach_new_compression.test, test/configs/latest_storage.json, '
             'test/configs/latest_storage_block_size_16kB.json. ' + RT),
            ('E13.43', 'ATTACH and DETACH of database files', F, 'p1',
             'Upstream: src/storage/open_file_storage_extension.cpp, '
             'src/include/duckdb/storage/storage_extension.hpp. Loup: source/main/attached_database.loup. '
             'Attach options (READ_ONLY, BLOCK_SIZE, ROW_GROUP_SIZE, STORAGE_VERSION, TYPE), database type '
             'detection from the file header, the one-process-per-file path registry with its "already '
             'attached" errors, OR REPLACE and IF NOT EXISTS, DETACH with a final checkpoint, and attach '
             'invalidation. Database manager and catalog search path are E24 and E06. Depends on: E13.40, E24, '
             'E06. Tests: test/sql/attach, test/sql/storage/concurrent_attach.test_slow, '
             'test/sql/storage/concurrent_attach_or_replace.test_slow. Done when: the tests pass unchanged.'),
            ('E13.44', 'read_duckdb table function', F, 'p2',
             'Upstream: src/function/table/read_duckdb.cpp. Loup: source/function/table/read_duckdb.loup. Scanning tables '
             'of one or many .duckdb files through the multi-file reader (globs, union_by_name, virtual columns, filter '
             'and TopN pushdown) without attaching them as catalogs. Depends on: E13.43, E21. Tests: '
             'test/sql/storage/read_duckdb. Done when: the tests pass unchanged.'),
            ('E13.45', 'Encryption at rest: encrypted database files and blocks', F, 'p2',
             'Upstream: src/include/duckdb/storage/single_file_block_manager.hpp, src/include/duckdb/storage/storage_manager.hpp. '
             'Loup: source/storage/single_file_block_manager.loup. The encryption paths of the block manager and storage '
             'manager: ATTACH ... (ENCRYPTION_KEY, ENCRYPTION_CIPHER), key derivation with SHA-256 salted by the db '
             'identifier, the encrypted canary in the main header (V0_0 with a zero nonce, V0_1 with IV and tag), 40-byte '
             'encrypted block headers (nonce and tag) around AES-GCM blocks (CTR when asked), the plaintext main header, '
             'and the downgrade-prevention and wrong-key errors. Depends on ask A4 (AES-GCM). Nonces are random, so byte '
             'comparison is after decryption. Depends on: E13.5, E02, E33. Tests: test/sql/storage/encryption, '
             'test/sql/attach/attach_encrypted_db_key_test.test, test/sql/attach/attach_encryption_block_header.test, '
             'test/sql/attach/attach_encryption_downgrade_prevention.test, '
             'test/sql/attach/attach_encryption_fallback_readonly.test, test/configs/encryption.json. Done when: encrypted '
             'files written by either side open in the other with the same key, decrypted blocks are byte-identical for '
             'storage versions 65-68, and the tests pass unchanged.'),
            ('E13.46', 'Encryption at rest: encrypted WAL and temporary files', F, 'p2',
             'Upstream: src/include/duckdb/storage/write_ahead_log.hpp, src/include/duckdb/storage/temporary_file_manager.hpp. '
             'Loup: source/storage/write_ahead_log.loup. Encrypted WAL entries (WAL version 3: per-entry nonce, '
             'ciphertext of length plus payload, tag, checksum over the plaintext) written and replayed, and encrypted '
             'temporary buffers when the database is encrypted (temp_file_encryption). Depends on ask A4 (AES-GCM). '
             'Depends on: E13.45, E13.38, E13.39, E13.10. Tests: test/sql/storage/encryption, test/configs/encryption.json. '
             'Done when: encrypted WALs written by either side replay in the other, and the suite passes under '
             'encryption.json.'),
            ('E13.47', 'If ask A9 is declined: AES-GCM from source/lib/crypto (E33)', F, 'p3',
             'Loup: source/lib/crypto/. Wire E13.45 and E13.46 to the Loup AES-GCM written in E33 instead of the runtime '
             '(constant-time, streaming and one-shot, 12-byte nonces, 16-byte tags), with the CSPRNG from the platform '
             'layer for nonces and salts. Depends on: E33, E01. Tests: test/sql/storage/encryption. Done when: E13.45 and '
             'E13.46 pass on the fallback cipher, including files written by the reference.'),
            ('E13.48', 'External file cache and caching file system', F, 'p3',
             'Upstream: src/storage/external_file_cache.cpp, src/storage/external_file_cache_util.cpp, '
             'src/storage/caching_file_system.cpp, src/storage/caching_file_system_wrapper.cpp, '
             'src/include/duckdb/storage/caching_mode.hpp. Loup: source/storage/external_file_cache.loup. Buffer-managed '
             'caching of ranges read from external files (Parquet, CSV) with validation by modification time or etag, '
             'enable_external_file_cache, and duckdb_external_file_cache(). Depends on: E13.8, E01. Tests: '
             'test/sql/storage/external_file_cache, test/common/test_external_file_cache.cpp, '
             'test/common/test_caching_file_system_wrapper.cpp, test/api/test_object_cache.cpp. Done when: the tests pass '
             'unchanged and the C++ tests pass as Loup unit tests.'),
            ('E13.49', 'Lazy loading, concurrent loading and corruption errors', F, 'p2',
             'Upstream: src/include/duckdb/storage/table/row_group_segment_tree.hpp. Loup: source/storage/table/. Row groups, '
             'columns and zonemaps load on first use from many threads at once, and corrupt files fail with the '
             'reference\'s errors (catalog entry corruption, overflow encoding, the corrupted ALP/ALPRD/Patas files in '
             'test/sql/storage/compression). Depends on: E13.28, E13.34. Tests: test/sql/storage/lazy_load, '
             'test/sql/storage/corrupt. Done when: the tests pass unchanged.'),
        ]},
        {"key": 'E13.s9', "title": 'Verification, sweeps and performance', "items": [
            ('E13.50', 'Unit tests for the storage engine (ports of the C++ storage tests)', T, 'p1',
             'Upstream: src/include/duckdb/storage/storage_manager.hpp. Loup: tests/unit/storage/. Port to Loup the C++ tests '
             'sqllogictest cannot run: test/sql/storage/test_storage.cpp, test/sql/storage/test_buffer_manager.cpp, '
             'test/sql/storage/test_checksum.cpp, test/sql/storage/test_database_size.cpp, test/persistence, '
             'test/common/test_storage_fuzz.cpp, test/api/test_read_only.cpp, test/api/test_dbdir.cpp, '
             'test/api/test_data_table_scan_without_row_groups.cpp, plus header/free-list/metadata pointer round trips. '
             'Depends on: E00, E13.40. Tests: test/sql/storage/test_storage.cpp, test/persistence/test_persistence.cpp, '
             'test/persistence/test_locking.cpp, test/persistence/test_sequence_crash.cpp. Done when: every ported case '
             'passes on the host libOS lane.'),
            ('E13.51', 'Sweep: test/sql/storage (415 files outside compression) passes unchanged', T, 'p1',
             'Loup: tests/harness. Run test/sql/storage except test/sql/storage/compression (E14) under the Loup runner, '
             'including the top-level files (81 .test/.test_slow), wal (60), types (49), optimistic_write (28), catalog '
             '(26), parallel (19), vacuum (12), read_duckdb (11), partial_blocks (10), and the rest. Depends on: E13.s1, '
             'E13.s2, E13.s3, E13.s4, E13.s5, E13.s6, E13.s7, E13.s8. Tests: test/sql/storage, test/sql/storage/tpch, '
             'test/sql/storage/tpcds, test/sql/storage/extensions, test/sql/storage/constraints. Done when: every file the '
             'reference passes also passes, with the same skips.'),
            ('E13.52', 'Sweep: test/sql/attach (86 files) and test/sql/storage_version passes unchanged', T, 'p1',
             'Loup: tests/harness. Depends on: E13.43, E13.41. Tests: test/sql/attach, test/sql/storage_version. Done when: '
             'every file the reference passes also passes.'),
            ('E13.53', 'Sweep: test/sql/outofcore (10 files) under a memory limit', T, 'p1',
             'Loup: tests/harness. Larger-than-memory aggregation, joins, sort and window spill through E13.10 and '
             'E13.11. Depends on: E13.10, E13.11, E10, E11, E12. Tests: test/sql/outofcore, test/sql/storage/buffer_manager. '
             'Done when: every file passes unchanged and peak resident memory stays within memory_limit plus the '
             'reference\'s overshoot.'),
            ('E13.54', 'Whole suite under the storage configs', T, 'p1',
             'Loup: tests/harness. Run the sqllogictest suite with test/configs/force_storage.json, '
             'test/configs/force_storage_restart.json, test/configs/wal_verification.json, '
             'test/configs/block_size_16kB.json, test/configs/latest_storage.json and test/configs/vector_size_512.json '
             '(vector size is fixed at build time, so that config needs a second build profile). Depends on: E13.51. Tests: '
             'test/configs/force_storage.json, test/configs/block_size_16kB.json. Done when: each config passes the files '
             'the reference passes under it.'),
            ('E13.55', 'Byte-compatibility harness (tools/storage-diff)', T, 'p1',
             'Loup: tools/storage-diff/. Run the same deterministic workload with threads=1 on the reference build (E00) '
             'and on loup-duckdb, compare .duckdb files block by block and .wal files entry by entry, decode the first '
             'difference (header field, metadata chain, segment), and cross-open each side\'s files in the other. Random '
             'fields are pinned: the 16-byte db identifier (versions 67 and 68), the reservoir table sample in table '
             'statistics and encryption nonces come from a fixed RandomEngine seed in both builds (the deterministic '
             'reference build of E00.47); they are never masked (decided 2026-12-19: byte-identical files), and the 32-byte library version strings are set to v1.5.6 and its source id. '
             'Depends on: E00, E00.47, E13.40. Tests: test/sql/storage/storage_types.test. Done when: the harness reports identical '
             'bytes for a corpus covering every type, codec and serialization version 1-7.'),
            ('E13.56', 'Cross-version corpus: files from every storage version both ways', T, 'p1',
             'Loup: tools/storage-diff/corpus/. Generate with the reference a corpus of databases at storage versions 64-68 '
             'and serialization versions 1-7 (every type, nested types, deletes, updates, indexes, views, macros, '
             'sequences, a pending WAL), open each in loup-duckdb and compare query results, then let loup-duckdb '
             'checkpoint each and open the result in the reference. Depends on: E13.55, E13.42. Tests: '
             'test/sql/storage_version, test/storage/bc. Done when: every corpus file round-trips both ways with identical '
             'results and identical bytes after a checkpoint by either side.'),
            ('E13.57', 'Performance: persistent ingestion, checkpoint and scans against the reference', T, 'p2',
             'Loup: tools/bench. Run benchmark/ingestion/persistent_storage/tpch, benchmark/tpch/storage/partial_checkpoint.benchmark, '
             'benchmark/micro/zonemaps and the TPC-H SF1 queries on a persistent database. Depends on: E13.51, E26, E35. '
             'Tests: test/sql/storage/storage_tpch.test_slow. Done when: each is within 2x of reference DuckDB v1.5.6 '
             '(proposed factor) on the same machine and thread count.'),
            ('E13.58', 'Native leak check of long-running storage paths', T, 'p2',
             'Loup: tools/leakcheck. Run the checkpoint, WAL and spill loops (test/sql/storage/many_checkpoints_leak.test_slow, '
             'test/sql/storage/partial_blocks/many_columns_drop_table_leak.test_slow, test/sql/storage/test_repeated_checkpoint.test_slow, '
             'test/sql/outofcore) under the E35 leak checker. Depends on: E35, E13.51. Tests: '
             'test/sql/storage/many_checkpoints_leak.test_slow. Done when: no block, buffer or temporary file is leaked and '
             'resident memory is flat across iterations.'),
        ]},
    ],
}
