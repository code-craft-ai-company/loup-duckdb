"""E11 Joins (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E11', "title": 'E11 Joins',
    "start": '2027-06-01', "end": '2027-10-29',
    "segments": [
        {"key": 'E11.s1', "title": 'Design and the join framework', "items": [
            ('E11.1', 'Design: row pointers, salted entries and hash-table memory in Loup', T, 'p1',
             'Upstream: src/include/duckdb/execution/join_hashtable.hpp. '
             'Loup: source/execution/join_hashtable.loup. '
             'The join hash table stores raw row pointers into TupleDataCollection blocks, chains rows through a '
             'next-pointer column, and packs salts into pointer-table entries updated with compare-and-swap during '
             'parallel builds. Decide the Loup representation (pointer type or block id plus offset), atomic CAS on '
             'pointer-table words, wrapping hash arithmetic, and how pointers survive spilling and reloading '
             '(swizzling, E04). Shared with E10. '
             'Depends on: E04, E10.s1. '
             'Done when: the note is agreed and E11.3 builds on it.'),
            ('E11.2', 'Join base classes, outer-join markers and comparison-join planning', F, 'p1',
             'Upstream: src/execution/operator/join/physical_join.cpp, '
             'src/execution/operator/join/physical_comparison_join.cpp, '
             'src/execution/operator/join/outer_join_marker.cpp, src/execution/physical_plan/plan_comparison_join.cpp, '
             'src/execution/physical_plan/plan_any_join.cpp. '
             'Loup: source/execution/operator/join/physical_join.loup, '
             'source/execution/physical_plan/plan_comparison_join.loup. '
             'BuildJoinPipelines (probe side in the current pipeline, build side as a child meta-pipeline), join '
             'conditions in EXPLAIN, outer-join match markers, and the operator choice: cross product without '
             'conditions, hash join with an equality, IEJoin for two inequalities (prefer_range_joins), piecewise '
             'merge join, nested loop below nested_loop_join_threshold, blockwise NL for arbitrary conditions. '
             'Depends on: E09.s3, E09.s4. '
             'Tests: test/sql/join/test_complex_join_expr.test, test/sql/join/empty_joins.test, '
             'test/sql/join/test_join_always_true_conditions.test. '
             'Done when: these pass and EXPLAIN shows the same join operators as the reference on test/sql/join.'),
        ]},
        {"key": 'E11.s2', "title": 'Hash join', "items": [
            ('E11.3', 'Join hash table: build, key preparation and pointer table', F, 'p1',
             'Upstream: src/execution/join_hashtable.cpp. '
             'Loup: source/execution/join_hashtable.loup. '
             'The first part of join_hashtable.cpp (constructor through Finalize): equality and non-equality '
             'predicates, NULL keys (dropped unless IS NOT DISTINCT FROM), Build into partitioned tuple data, '
             'PrepareKeys, InsertHashes with salts and CAS, AllocatePointerTable, Merge of thread-local tables and '
             'parallel Finalize. The file (1,781 lines) is split over E11.3-E11.5; the coverage tool counts it all '
             'here. '
             'Depends on: E11.1, E04. '
             'Tests: test/sql/join/inner/test_join.test, test/sql/join/inner/test_join_duplicates.test, '
             'test/sql/join/inner/test_join_is_distinct.test, test/sql/join/inner/test_join_is_not_distinct.test. '
             'Done when: these pass unchanged.'),
            ('E11.4', 'Join hash table probing: inner, left, semi, anti, mark, single and right semi/anti', F, 'p1',
             'Upstream: src/include/duckdb/execution/join_hashtable.hpp. '
             'Loup: source/execution/join_hashtable.loup. '
             'ScanStructure in join_hashtable.cpp: pointer chasing with salt checks, ResolvePredicates, '
             'per-join-type Next functions, mark joins with three-valued NULL semantics for IN, single joins that '
             'raise "More than one row returned by a subquery used as an expression" when '
             'scalar_subquery_error_on_multiple_rows is set, right semi/anti marking build rows. '
             'Depends on: E11.3. '
             'Tests: test/sql/join/semianti, test/sql/join/mark, test/sql/join/left_outer, '
             'test/sql/join/inner/test_join_with_nulls.test_slow. '
             'Done when: these pass unchanged.'),
            ('E11.5', 'Join hash table: full outer scans, partitions and probe spill', F, 'p1',
             'Upstream: src/include/duckdb/execution/join_hashtable.hpp. '
             'Loup: source/execution/join_hashtable.loup. '
             'ScanFullOuter for RIGHT and FULL joins, partition sizing (GetTotalSize, SetRepartitionRadixBits), '
             'PrepareExternalFinalize choosing the partitions that fit, Repartition, ProbeAndSpill and ProbeSpill '
             'for the external probe phase. '
             'Depends on: E11.3, E13. '
             'Tests: test/sql/join/full_outer, test/sql/join/right_outer. '
             'Done when: these pass unchanged.'),
            ('E11.6', 'Hash join operator: sink, combine and finalize', F, 'p1',
             'Upstream: src/execution/operator/join/physical_hash_join.cpp, '
             'src/include/duckdb/execution/operator/join/physical_hash_join.hpp. '
             'Loup: source/execution/operator/join/physical_hash_join.loup. '
             'First part of physical_hash_join.cpp: global and local sink states, build-side projection maps, '
             'Combine, PrepareFinalize, the init, finalize and repartition events and tasks, the in-memory vs '
             'external decision against the memory budget. The file (1,636 lines) is split over E11.6-E11.8; the '
             'coverage tool counts it all here. '
             'Depends on: E11.3, E09.s4. '
             'Tests: test/sql/join/inner/test_join_types.test_slow, test/sql/join/test_hash_join_many_columns.test_slow, '
             'test/sql/join/test_string_payload.test. '
             'Done when: these pass unchanged.'),
            ('E11.7', 'Hash join probe and external source phases', F, 'p1',
             'Upstream: src/include/duckdb/execution/operator/join/physical_hash_join.hpp. '
             'Loup: source/execution/operator/join/physical_hash_join.loup. '
             'ExecuteInternal with the caching operator state and the perfect-hash fast path, then the source: '
             'BUILD, PROBE and SCAN_HT stages over spilled partitions, the full-outer scan, task assignment and '
             'progress. '
             'Depends on: E11.6, E11.5. '
             'Tests: test/sql/join/external, test/sql/outofcore/out_of_core_hash_join.test_slow. '
             'Done when: these pass unchanged under their memory limits.'),
            ('E11.8', 'Runtime join filters: min/max, IN and bloom filters into probe-side scans', F, 'p2',
             'Upstream: src/include/duckdb/execution/operator/join/join_filter_pushdown.hpp. '
             'Loup: source/execution/operator/join/join_filter_pushdown.loup. '
             'JoinFilterPushdownInfo in physical_hash_join.cpp: per-thread min/max of build keys, IN filters when '
             'the build side has few distinct values (dynamic_or_filter_threshold), bloom filters, all pushed as '
             'dynamic table filters (E07 planner/filter) into the probe-side scans selected by the optimizer (E08). '
             'Depends on: E11.6, E07, E08. '
             'Tests: test/sql/join/inner/test_inner_join_filter_pushdown.test, '
             'test/sql/join/semianti/test_semianti_join_filter_pushdown.test, '
             'test/sql/join/left_outer/test_left_join_filter_pushdown.test, '
             'test/sql/join/right_outer/test_right_join_filter_pushdown.test, test/sql/join/pushdown, '
             'test/sql/index/art/scan/test_hash_join_in_filter_index_scan.test. '
             'Done when: these pass unchanged.'),
            ('E11.9', 'Perfect hash join', F, 'p2',
             'Upstream: src/execution/operator/join/perfect_hash_join_executor.cpp, '
             'src/include/duckdb/execution/operator/join/perfect_hash_join_executor.hpp. '
             'Loup: source/execution/operator/join/perfect_hash_join_executor.loup. '
             'When build keys are unique integers in a small range (from statistics), build a direct-index table '
             'and probe without hashing; fall back to the hash table on duplicates. '
             'Depends on: E11.6, E14. '
             'Tests: test/sql/join/inner/test_join_perfect_hash.test_slow. '
             'Done when: the test passes and the same joins use it as in the reference.'),
        ]},
        {"key": 'E11.s3', "title": 'Delim, cross and positional joins', "items": [
            ('E11.10', 'Delim joins for decorrelated subqueries', F, 'p1',
             'Upstream: src/execution/operator/join/physical_delim_join.cpp, '
             'src/execution/operator/join/physical_left_delim_join.cpp, '
             'src/execution/operator/join/physical_right_delim_join.cpp, '
             'src/execution/physical_plan/plan_delim_join.cpp, src/execution/physical_plan/plan_delim_get.cpp. '
             'Loup: source/execution/operator/join/physical_delim_join.loup. '
             'The delim join caches one side, computes the distinct correlated columns with a hash aggregate and '
             'feeds them to delim scans (column data scans) in the other side; left and right variants and their '
             'pipeline wiring. '
             'Depends on: E11.6, E10.s2, E09.s6. '
             'Tests: test/sql/subquery, test/sql/join/set_operators/test_set_operator_reordering_with_delim_joins.test, '
             'benchmark/micro/join/delim_join_no_blowup.benchmark. '
             'Done when: test/sql/subquery passes unchanged (with E07).'),
            ('E11.11', 'Cross product', F, 'p1',
             'Upstream: src/execution/operator/join/physical_cross_product.cpp, '
             'src/execution/physical_plan/plan_cross_product.cpp. '
             'Loup: source/execution/operator/join/physical_cross_product.loup. '
             'Materialize the right side, CrossProductExecutor iterating either side depending on sizes (also used '
             'by nested loop joins). '
             'Depends on: E11.2. '
             'Tests: test/sql/join/cross_product, test/sql/join/inner/join_cross_product.test. '
             'Done when: these pass unchanged.'),
            ('E11.12', 'Positional join and positional scan', F, 'p2',
             'Upstream: src/execution/operator/join/physical_positional_join.cpp, '
             'src/execution/operator/scan/physical_positional_scan.cpp, '
             'src/execution/physical_plan/plan_positional_join.cpp. '
             'Loup: source/execution/operator/join/physical_positional_join.loup. '
             'POSITIONAL JOIN pairs rows by position, padding the shorter side with NULLs; when both sides are table '
             'scans it becomes a positional scan. '
             'Depends on: E11.2, E09.s6. '
             'Tests: test/sql/join/positional. '
             'Done when: the directory passes unchanged.'),
        ]},
        {"key": 'E11.s4', "title": 'Nested-loop, range and ASOF joins', "items": [
            ('E11.13', 'Nested loop join and its comparison kernels', F, 'p1',
             'Upstream: src/execution/operator/join/physical_nested_loop_join.cpp, '
             'src/execution/nested_loop_join/nested_loop_join_inner.cpp, '
             'src/execution/nested_loop_join/nested_loop_join_mark.cpp, src/include/duckdb/execution/nested_loop_join.hpp. '
             'Loup: source/execution/operator/join/physical_nested_loop_join.loup, source/execution/nested_loop_join/. '
             'Inner NL join kernels per comparison and type, mark NL join for IN/ANY with NULL semantics, outer '
             'joins via markers, the IsSupported rules that decide when the planner uses it. '
             'Depends on: E11.2, E11.11. '
             'Tests: test/sql/join/inner/test_unequal_join.test, test/sql/join/inner/test_unequal_join_duplicates.test, '
             'test/sql/join/inner/test_lt_join.test, test/sql/join/mark/test_mark_join_types.test_slow. '
             'Done when: these pass unchanged.'),
            ('E11.14', 'Blockwise nested loop join (arbitrary conditions)', F, 'p1',
             'Upstream: src/execution/operator/join/physical_blockwise_nl_join.cpp. '
             'Loup: source/execution/operator/join/physical_blockwise_nl_join.loup. '
             'Evaluates any join condition over cross-product blocks, with outer-join markers and the source that '
             'emits unmatched right rows. '
             'Depends on: E11.11. '
             'Tests: test/sql/join/semianti/plan_blockwise_NL_join_with_mutliple_conditions.test, '
             'test/sql/join/test_nested_inequality.test, benchmark/micro/join/blockwise_nl_join.benchmark. '
             'Done when: these pass unchanged.'),
            ('E11.15', 'Range join base: sorted tables for inequality joins', F, 'p1',
             'Upstream: src/execution/operator/join/physical_range_join.cpp. '
             'Loup: source/execution/operator/join/physical_range_join.loup. '
             'Local and global sorted tables on the sort framework (E12), NULL merging (MergeNulls), the '
             'materialize event and tasks, payload slicing and SelectJoinTail for extra conditions. '
             'Depends on: E12, E11.2. '
             'Tests: test/sql/join/inner/test_range_join.test, test/sql/join/test_complex_range_join.test. '
             'Done when: these pass unchanged.'),
            ('E11.16', 'Piecewise merge join', F, 'p1',
             'Upstream: src/execution/operator/join/physical_piecewise_merge_join.cpp. '
             'Loup: source/execution/operator/join/physical_piecewise_merge_join.loup. '
             'Sorted right side, each left chunk sorted and merged; simple (semi/anti/mark) and complex resolution, '
             'outer results through the source. '
             'Depends on: E11.15. '
             'Tests: test/sql/join/iejoin/merge_join_switch.test, test/sql/join/inner/test_eq_ineq_join.test, '
             'test/sql/join/full_outer/test_full_outer_join_range.test. '
             'Done when: these pass unchanged.'),
            ('E11.17', 'IEJoin: sink, sorted tables and the L1/L2 permutation', F, 'p1',
             'Upstream: src/execution/operator/join/physical_iejoin.cpp, '
             'src/include/duckdb/execution/operator/join/physical_iejoin.hpp. '
             'Loup: source/execution/operator/join/physical_iejoin.loup. '
             'First part of physical_iejoin.cpp: sinks for both sides, IEJoinUnion building the L1 and L2 sorted '
             'arrays, the permutation and the bit array with its bloom filter, the Li and permutation tasks. The '
             'file (1,635 lines) is split over E11.17-E11.18; the coverage tool counts it all here. '
             'Depends on: E11.15. '
             'Tests: test/sql/join/iejoin/test_iejoin.test, test/sql/join/iejoin/test_iejoin_events.test, '
             'test/sql/join/iejoin/test_iejoin_east_west.test, test/sql/join/iejoin/test_iejoin_sort_tasks.test_slow. '
             'Done when: these pass unchanged.'),
            ('E11.18', 'IEJoin: source tasks, complex join resolution and outer results', F, 'p1',
             'Upstream: src/include/duckdb/execution/operator/join/physical_iejoin.hpp. '
             'Loup: source/execution/operator/join/physical_iejoin.loup. '
             'Second part of physical_iejoin.cpp: the global source state stages, block pair tasks, '
             'JoinComplexBlocks and ResolveComplexJoin with extra predicates, left and right outer tasks, progress. '
             'Depends on: E11.17. '
             'Tests: test/sql/join/iejoin, test/sql/outofcore/out_of_core_ie_join.test_slow. '
             'Done when: test/sql/join/iejoin (13) passes unchanged.'),
            ('E11.19', 'ASOF join operator: partitioned sort, hash groups and probe buffer', F, 'p1',
             'Upstream: src/execution/operator/join/physical_asof_join.cpp, '
             'src/include/duckdb/execution/operator/join/physical_asof_join.hpp. '
             'Loup: source/execution/operator/join/physical_asof_join.loup. '
             'Both sides hash-partitioned and sorted (hashed sort, E12), AsOfHashGroup tasks, the probe buffer that '
             'walks left rows against the right run with sort-key prefix comparison, simple and complex '
             'resolution, inner/left/right/full and semi/anti/mark variants. One file of 1,674 lines; the coverage '
             'tool lists it over the limit. '
             'Depends on: E12, E11.2. '
             'Tests: test/sql/join/asof/test_asof_join.test, test/sql/join/asof/test_asof_join_inequalities.test, '
             'test/sql/join/asof/test_asof_semi_anti_mark.test, test/sql/outofcore/out_of_core_asof_join.test_slow. '
             'Done when: these pass unchanged.'),
            ('E11.20', 'ASOF join planning and the loop-join rewrite', F, 'p1',
             'Upstream: src/execution/physical_plan/plan_asof_join.cpp. '
             'Loup: source/execution/physical_plan/plan_asof_join.loup. '
             'Small probe sides below asof_loop_join_threshold are rewritten as a nested-loop join plus arg_max '
             'style aggregation over row numbers; otherwise PhysicalAsOfJoin, or IEJoin under debug_asof_iejoin. '
             'Depends on: E11.19, E10. '
             'Tests: test/sql/join/asof (19), benchmark/micro/join/asof_join_small_probe.benchmark. '
             'Done when: test/sql/join/asof passes unchanged.'),
        ]},
        {"key": 'E11.s5', "title": 'Tests, sweep and performance', "items": [
            ('E11.21', 'Unit tests for the join hash table and join kernels', T, 'p2',
             'Loup: tests/unit/execution/join_hashtable_test.lpscr, tests/unit/execution/nested_loop_join_test.lpscr. '
             'Salt collisions, duplicate chains, NULL keys, each join type\'s result on small inputs, repartition '
             'and probe spill, NL comparison kernels per type. '
             'Depends on: E11.3, E11.13. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E11.22', 'test/sql/join passes unchanged', T, 'p1',
             'Depends on: E12, E07, E08. '
             'Tests: test/sql/join (115: inner 23, asof 19, iejoin 13, full_outer 9, semianti 9, left_outer 8, '
             'pushdown 6, external 4, right_outer 3, mark 2, cross_product 2, positional 2, natural 1, '
             'set_operators 1, top level 13). '
             'Done when: all 115 files pass unchanged.'),
            ('E11.23', 'Performance: hash, range and ASOF joins within 2x of the reference', T, 'p2',
             'Depends on: E35. '
             'Tests: benchmark/micro/join, benchmark/micro/pushdown, benchmark/h2oai/join. '
             'Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.'),
            ('E11.24', 'Native leak check of joins', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Repeated hash joins of every type, external joins under memory_limit, joins cancelled in the probe '
             'phase, IEJoin and ASOF runs. '
             'Depends on: E35. '
             'Done when: memory is flat over the run and no temporary file is left.'),
        ]},
    ],
}
