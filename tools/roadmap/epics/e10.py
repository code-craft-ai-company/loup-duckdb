"""E10 Aggregation: hash tables and aggregate operators (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E10', "title": 'E10 Aggregation: hash tables and aggregate operators',
    "start": '2027-05-17', "end": '2027-09-17',
    "segments": [
        {"key": 'E10.s1', "title": 'Design, aggregate objects and hash tables', "items": [
            ('E10.1', 'Design: aggregate states inside row layouts and aggregate callbacks in Loup', T, 'p1',
             'Upstream: src/include/duckdb/execution/operator/aggregate/aggregate_object.hpp. Loup: '
             'source/execution/operator/aggregate/. Aggregate functions work on raw state bytes at an offset '
             'inside TupleDataCollection rows (state_size, initialize, update, simple_update, combine, '
             'finalize, destructor), with heap data in an arena. Decide how states are typed views over row '
             'bytes in Loup, how per-type templated aggregates (E19) are expressed, and how states owning heap '
             'memory (string_agg, list, sorted aggregates) are destroyed when a hash table is abandoned, '
             'spilled or cancelled. Depends on: E04, E19. Done when: the note is agreed and count, sum, min '
             'and max run grouped and ungrouped on it.'),
            ('E10.2', 'Aggregate objects, grouped aggregate data and FILTER', F, 'p1',
             'Upstream: src/execution/operator/aggregate/aggregate_object.cpp, '
             'src/execution/operator/aggregate/grouped_aggregate_data.cpp. '
             'Loup: source/execution/operator/aggregate/aggregate_object.loup, '
             'source/execution/operator/aggregate/grouped_aggregate_data.loup. '
             'AggregateObject (aligned state sizes, payload counts, filter index, ordering dependency), '
             'AggregateFilterData that evaluates FILTER (WHERE ...) per aggregate before update, '
             'GroupedAggregateData (group expressions, payload types, grouping functions). '
             'Depends on: E10.1, E09.s2. '
             'Tests: test/sql/aggregate/aggregates/test_simple_filter.test, test/sql/filter/test_filter_clause.test_slow. '
             'Done when: these pass unchanged.'),
            ('E10.3', 'GroupedAggregateHashTable: salted linear probing, find-or-create, combine and scan', F, 'p1',
             'Upstream: src/execution/aggregate_hashtable.cpp, src/execution/base_aggregate_hashtable.cpp, '
             'src/include/duckdb/execution/ht_entry.hpp, src/include/duckdb/execution/aggregate_hashtable.hpp. '
             'Loup: source/execution/aggregate_hashtable.loup. '
             'ht_entry_t packs a 48-bit row pointer with a 16-bit salt from the hash; power-of-two capacity and '
             'resize threshold; FindOrCreateGroups with RowMatcher (E04) on salt hits; the dictionary, constant and '
             'compressed group fast paths; the HyperLogLog cardinality estimate used to decide repartitioning; '
             'Combine, Abandon (hand rows to partitions), Scan and FetchAggregates. Hash arithmetic wraps. '
             'Depends on: E10.1, E04. '
             'Tests: test/sql/aggregate/group/test_group_by.test, test/sql/aggregate/group/test_group_by_large_string.test, '
             'test/sql/aggregate/group/test_group_by_nested.test, test/sql/aggregate/aggregates/test_group_on_expression.test. '
             'Done when: these pass unchanged and E10.13 unit tests pass.'),
            ('E10.4', 'RadixPartitionedHashTable: thread-local tables, radix bits, finalize and scan', F, 'p1',
             'Upstream: src/execution/radix_partitioned_hashtable.cpp, '
             'src/include/duckdb/execution/radix_partitioned_hashtable.hpp. '
             'Loup: source/execution/radix_partitioned_hashtable.loup. '
             'RadixHTConfig choosing radix bits from threads and memory (sink capacity, external radix bits), '
             'thread-local tables that abandon into partitioned data when full, Combine, partition finalize tasks '
             'that block and resume (StateWithBlockableTasks), the scan that fills grouping-set NULLs and grouping '
             'values, progress. '
             'Depends on: E10.3, E04, E09.s5. '
             'Tests: test/sql/aggregate/group/test_group_by_parallel.test_slow, '
             'test/sql/parallelism/intraquery/test_aggregations_parallelism.test_slow, '
             'test/sql/aggregate/aggregates/test_group_by_many_groups.test_slow. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E10.s2', "title": 'Aggregate operators', "items": [
            ('E10.5', 'Aggregate planning: ungrouped, hash, perfect-hash or partitioned; DISTINCT and DISTINCT ON', F, 'p1',
             'Upstream: src/execution/physical_plan/plan_aggregate.cpp, src/execution/physical_plan/plan_distinct.cpp. '
             'Loup: source/execution/physical_plan/plan_aggregate.loup, source/execution/physical_plan/plan_distinct.loup. '
             'Perfect hash when group statistics give few enough bits (perfect_ht_threshold), partitioned aggregate '
             'when the scan is already partitioned on the groups, the projection that extracts aggregate inputs, '
             'DISTINCT as a group-only hash aggregate and DISTINCT ON as first() with ORDER BY. EXPLAIN must name the '
             'same operator as the reference. '
             'Depends on: E09.s3. '
             'Tests: test/sql/aggregate/distinct/test_distinct.test, test/sql/aggregate/distinct/test_distinct_on.test, '
             'test/sql/aggregate/distinct/distinct_on_order_by.test, test/optimizer/perfect_ht.test. '
             'Done when: these pass unchanged.'),
            ('E10.6', 'Hash aggregate operator and grouping sets', F, 'p1',
             'Upstream: src/execution/operator/aggregate/physical_hash_aggregate.cpp, '
             'src/include/duckdb/execution/operator/aggregate/physical_hash_aggregate.hpp. '
             'Loup: source/execution/operator/aggregate/physical_hash_aggregate.loup. '
             'One radix table per grouping set (GROUPING SETS, ROLLUP, CUBE), GROUPING() and GROUPING_ID values, '
             'sink, combine, the finalize event and tasks, the source over all grouping sets, CanSkipRegularSink '
             'for distinct-only aggregates, ParamsToString. '
             'Depends on: E10.4, E10.2. '
             'Tests: test/sql/aggregate/grouping_sets (8), test/sql/aggregate/having (4), '
             'test/sql/aggregate/group/group_by_all.test. '
             'Done when: these pass unchanged.'),
            ('E10.7', 'Ungrouped aggregate operator', F, 'p1',
             'Upstream: src/execution/operator/aggregate/physical_ungrouped_aggregate.cpp, '
             'src/include/duckdb/execution/operator/aggregate/ungrouped_aggregate_state.hpp. '
             'Loup: source/execution/operator/aggregate/physical_ungrouped_aggregate.loup. '
             'Local states combined under a lock, simple_update fast path, the empty-input result (COUNT 0, others '
             'NULL), ordering-dependent aggregates forcing single-threaded combine order, distinct inputs through '
             'E10.8. '
             'Depends on: E10.2. '
             'Tests: test/sql/aggregate/aggregates/test_empty_aggregate.test, test/sql/aggregate/aggregates/test_scalar_aggr.test, '
             'test/sql/aggregate/aggregates/test_state_export.test. '
             'Done when: these pass unchanged.'),
            ('E10.8', 'DISTINCT aggregates, grouped and ungrouped', F, 'p1',
             'Upstream: src/execution/operator/aggregate/distinct_aggregate_data.cpp, '
             'src/include/duckdb/execution/operator/aggregate/distinct_aggregate_data.hpp. '
             'Loup: source/execution/operator/aggregate/distinct_aggregate_data.loup. '
             'A radix table per distinct input set (identical inputs share one), the distinct sink and combine '
             'paths and finalize tasks in the hash and ungrouped operators, then re-aggregation of the distinct '
             'rows. '
             'Depends on: E10.6, E10.7. '
             'Tests: test/sql/aggregate/distinct/grouped, test/sql/aggregate/distinct/ungrouped. '
             'Done when: both directories pass unchanged.'),
            ('E10.9', 'ORDER BY inside aggregates (sorted aggregate wrapper)', F, 'p1',
             'Upstream: src/function/aggregate/sorted_aggregate_function.cpp. '
             'Loup: source/function/aggregate/sorted_aggregate_function.loup. '
             'Wraps any aggregate: buffers arguments and sort keys per group (in-line first, then in collections), '
             'sorts at finalize and replays into the inner aggregate; deterministic tie order as upstream. '
             'Depends on: E10.1, E12. '
             'Tests: test/sql/aggregate/aggregates/test_order_by_aggregate.test, '
             'test/sql/aggregate/aggregates/test_ordered_aggregates.test, '
             'test/sql/aggregate/aggregates/test_first_last_any_ordered.test, '
             'test/sql/aggregate/distinct/test_distinct_order_by.test. '
             'Done when: these pass unchanged.'),
            ('E10.10', 'Perfect hash aggregate', F, 'p2',
             'Upstream: src/execution/perfect_aggregate_hashtable.cpp, '
             'src/execution/operator/aggregate/physical_perfecthash_aggregate.cpp, '
             'src/include/duckdb/execution/perfect_aggregate_hashtable.hpp. '
             'Loup: source/execution/perfect_aggregate_hashtable.loup. '
             'Groups addressed by bit-packing (value - min) of each key with a NULL slot, required bits from '
             'statistics, thread-local tables combined at the end, scan in group order. '
             'Depends on: E10.2, E14. '
             'Tests: test/sql/aggregate/aggregates/test_perfect_ht.test, test/optimizer/perfect_ht.test. '
             'Done when: these pass and the same plans choose it as in the reference.'),
            ('E10.11', 'Partitioned aggregate', F, 'p2',
             'Upstream: src/execution/operator/aggregate/physical_partitioned_aggregate.cpp. '
             'Loup: source/execution/operator/aggregate/physical_partitioned_aggregate.loup. '
             'Aggregates over input whose partition values already identify the groups (hive-partitioned or '
             'table-partitioned scans): one ungrouped state per partition value. '
             'Depends on: E10.7, E21. '
             'Tests: test/sql/copy/partitioned/partitioned_group_by.test. '
             'Done when: the test passes unchanged.'),
        ]},
        {"key": 'E10.s3', "title": 'Out-of-core, tests and performance', "items": [
            ('E10.12', 'Out-of-core aggregation and repartitioning', F, 'p2',
             'Partitioned data spills through the buffer manager, radix bits grow when partitions do not fit, '
             'finalize runs partition by partition within memory_limit, temporary files are removed afterwards. '
             'Depends on: E10.4, E13. '
             'Tests: test/sql/aggregate/external, test/sql/outofcore/out_of_core_aggregation.test_slow. '
             'Done when: these pass unchanged under their memory limits.'),
            ('E10.13', 'Unit tests for aggregate hash tables', T, 'p2',
             'Loup: tests/unit/execution/aggregate_hashtable_test.lpscr. '
             'Salt collisions, resize, abandon and repartition, combine, dictionary and constant fast paths, and '
             'state destructors running exactly once. '
             'Depends on: E10.3, E10.4. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E10.14', 'test/sql/aggregate passes unchanged', T, 'p1',
             'The function files in aggregates need E19; qualify needs E12. '
             'Depends on: E19, E12. '
             'Tests: test/sql/aggregate (153: aggregates 91, distinct 27, group 14, grouping_sets 8, having 4, '
             'external 4, qualify 4, top level 1). '
             'Done when: all 153 files pass unchanged.'),
            ('E10.15', 'Performance: grouped aggregation within 2x of the reference', T, 'p2',
             'Depends on: E35. '
             'Tests: benchmark/micro/aggregate, benchmark/micro/groupby-parallel, benchmark/micro/distinct, '
             'benchmark/h2oai/group. '
             'Done when: each benchmark is within 2x of reference DuckDB v1.5.6 on the same host and threads.'),
            ('E10.16', 'Native leak check of aggregation', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Repeated grouped, distinct and ordered aggregations, aggregations cancelled during finalize, and '
             'out-of-core runs. '
             'Depends on: E35. '
             'Done when: memory is flat over the run, every aggregate state destructor ran, and no temporary file '
             'is left.'),
        ]},
    ],
}
