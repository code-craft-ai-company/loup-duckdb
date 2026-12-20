"""E12 Sorting, TopN and window functions (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E12', "title": 'E12 Sorting, TopN and window functions',
    "start": '2027-06-14', "end": '2027-11-26',
    "segments": [
        {"key": 'E12.s1', "title": 'Sort framework (src/common/sort)', "items": [
            ('E12.1', 'Design: sort keys, sorted runs and comparisons in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/sorting/sort.hpp, src/include/duckdb/common/sorting/sorted_run.hpp. '
             'Loup: source/common/sort/. '
             'Upstream sorts normalized byte-comparable keys (E04 sort keys) of fixed width templates '
             '(SortKey<N>, with or without payload pointers) with ska_sort, pdqsort and vergesort (E04). Decide how '
             'the fixed-size key variants are written without C++ templates, how comparisons avoid closures that '
             'capture lists (a Loup native-leak pattern), and how payload rows are referenced from keys across '
             'spilled blocks. '
             'Depends on: E04. '
             'Done when: the note is agreed and E12.2 is written on it.'),
            ('E12.2', 'Sorted runs: sink keys and payload, sort in memory, scan', F, 'p1',
             'Upstream: src/common/sort/sorted_run.cpp. '
             'Loup: source/common/sort/sorted_run.loup. '
             'Append key and payload chunks to tuple data collections, choose the sort algorithm by key width and '
             'presortedness, Finalize for in-memory or external use (unswizzle), templated scans that gather '
             'payload columns by key pointers, DestroyData for consumed ranges. '
             'Depends on: E12.1, E04. '
             'Tests: test/sql/order/test_order_by.test, test/sql/order/test_order_same_value.test_slow, '
             'test/sql/order/test_order_variable_size_payload.test_slow. '
             'Done when: these pass unchanged and tie order matches where tests depend on it.'),
            ('E12.3', 'Sort: sink, combine, finalize and source', F, 'p1',
             'Upstream: src/common/sort/sort.cpp, src/common/sort/sort_strategy.cpp, '
             'src/include/duckdb/common/sorting/sort_strategy.hpp. '
             'Loup: source/common/sort/sort.loup, source/common/sort/sort_strategy.loup. '
             'The Sort object used by ORDER BY, windows, range joins and ASOF: key expressions via create_sort_key '
             '(E04), key-width selection, payload projection, thread-local runs, Finalize choosing merge or '
             'single run, sources that materialize column data or sorted runs, partition data for order '
             'preservation and progress. '
             'Depends on: E12.2, E09.s1. '
             'Tests: test/sql/order/test_order_large.test, test/sql/order/test_order_nested.test_slow, '
             'test/sql/order/order_parallel_fixed.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.4', 'Parallel merge of sorted runs', F, 'p1',
             'Upstream: src/common/sort/sorted_run_merger.cpp, src/include/duckdb/common/sorting/sorted_run_merger.hpp. '
             'Loup: source/common/sort/sorted_run_merger.loup. '
             'k-way merge split into partitions by binary search for boundaries across all runs, merge and scan '
             'per partition in parallel tasks, materialize merged runs for consumers that need a SortedRun. '
             'Depends on: E12.3. '
             'Tests: test/sql/order/order_parallel_complex.test_slow, test/sql/order/order_parallel_many_ties.test_slow, '
             'test/sql/order/order_parallel_varsize.test_slow, test/sql/order/order_parallel_ctas.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.5', 'Hashed sort: partitioned sort for windows and ASOF joins', F, 'p1',
             'Upstream: src/common/sort/hashed_sort.cpp, src/include/duckdb/common/sorting/hashed_sort.hpp. '
             'Loup: source/common/sort/hashed_sort.loup. '
             'Radix-partition rows by the hash of PARTITION BY keys, grow partitioning (Rehash) while sinking, '
             'synchronize partitioning between the two sides of an ASOF join, sort each hash group as a task, '
             'serve column data or sorted runs per hash bin. '
             'Depends on: E12.3, E04. '
             'Tests: test/sql/window/test_window_repartition.test_slow, test/sql/window/test_split_partition_heap.test. '
             'Done when: these pass unchanged.'),
            ('E12.6', 'Full and natural sort strategies', F, 'p2',
             'Upstream: src/common/sort/full_sort.cpp, src/common/sort/natural_sort.cpp, '
             'src/include/duckdb/common/sorting/full_sort.hpp, src/include/duckdb/common/sorting/natural_sort.hpp. '
             'Loup: source/common/sort/full_sort.loup, source/common/sort/natural_sort.loup. '
             'Strategies for windows without PARTITION BY: a single sorted group (full) or input order kept as is '
             '(natural, for windows with neither partition nor order). '
             'Depends on: E12.3. '
             'Tests: test/sql/window/test_basic_window.test, test/sql/window/test_no_default_window_spec.test. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E12.s2', "title": 'ORDER BY and TopN', "items": [
            ('E12.7', 'ORDER BY operator and its plan', F, 'p1',
             'Upstream: src/execution/operator/order/physical_order.cpp, src/execution/physical_plan/plan_order.cpp. '
             'Loup: source/execution/operator/order/physical_order.loup. '
             'PhysicalOrder over the Sort object with projections, default_order and default_null_order, ORDER BY '
             'ALL, collations through sort keys, batch output for order-preserving consumers. '
             'Depends on: E12.3, E12.4. '
             'Tests: test/sql/order/test_nulls_first.test, test/sql/order/order_by_all.test, '
             'test/sql/order/test_order_by_exceptions.test, test/sql/settings/setting_null_order.test, '
             'test/sql/settings/default_null_order_extended.test, test/sql/settings/setting_order.test. '
             'Done when: these pass unchanged.'),
            ('E12.8', 'TopN with dynamic filters and row-group pruning', F, 'p1',
             'Upstream: src/execution/operator/order/physical_top_n.cpp, src/execution/physical_plan/plan_top_n.cpp. '
             'Loup: source/execution/operator/order/physical_top_n.loup. '
             'TopNHeap over sort keys with OFFSET, thread-local heaps combined, the current boundary pushed as a '
             'dynamic filter into the scan, and the row-group order/pruning hints the scan uses (NULLS FIRST edge '
             'cases). '
             'Depends on: E12.3, E09.s6, E09.s6. '
             'Tests: test/sql/topn (21), test/sql/order/top_n_issue_21623.test, test/sql/order/top_n_limit_zero.test, '
             'test/sql/order/top_n_nulls.test. '
             'Done when: these pass unchanged.'),
            ('E12.9', 'Out-of-core sorting', F, 'p2',
             'Sorted runs spill through the buffer manager and merge within memory_limit; temporary files are '
             'removed afterwards. '
             'Depends on: E12.4, E13. '
             'Tests: test/sql/outofcore/out_of_core_sort.test_slow, test/sql/order/persistent_list_of_varchar_order.test_slow. '
             'Done when: these pass unchanged under their memory limits.'),
        ]},
        {"key": 'E12.s3', "title": 'Window operators and the window executor', "items": [
            ('E12.10', 'Window operator: sink, hash groups, tasks and source', F, 'p1',
             'Upstream: src/execution/operator/aggregate/physical_window.cpp, src/execution/physical_plan/plan_window.cpp. '
             'Loup: source/execution/operator/aggregate/physical_window.loup, '
             'source/execution/physical_plan/plan_window.loup. '
             'plan_window splits streaming from blocking expressions and orders window expressions so ones sharing '
             'PARTITION BY/ORDER BY share a sort; the operator sinks through a sort strategy, builds WindowHashGroups '
             'and runs SINK, FINALIZE and GETDATA tasks per group, evaluating all executors per group. '
             'Depends on: E12.5, E12.6, E09.s4. '
             'Tests: test/sql/window/test_basic_window.test, test/sql/window/test_window_clause.test, '
             'test/sql/window/test_window_fusion.test, test/sql/window/test_window_binding.test. '
             'Done when: these pass unchanged.'),
            ('E12.11', 'Streaming window operator', F, 'p1',
             'Upstream: src/execution/operator/aggregate/physical_streaming_window.cpp. '
             'Loup: source/execution/operator/aggregate/physical_streaming_window.loup. '
             'Windows with no PARTITION BY/ORDER BY evaluated while streaming: row_number, rank, dense_rank, '
             'first_value, lead/lag with constant offsets (rows delayed across chunks), running aggregates over '
             'UNBOUNDED PRECEDING including DISTINCT. '
             'Depends on: E12.10, E19. '
             'Tests: test/sql/window/test_streaming_window.test, test/sql/window/test_streaming_lead_lag.test, '
             'test/sql/window/test_streaming_window_distinct.test, test/sql/window/test_streaming_window_list.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.12', 'Window executor framework, collections and shared expressions', F, 'p1',
             'Upstream: src/function/window/window_executor.cpp, src/function/window/window_collection.cpp, '
             'src/function/window/window_shared_expressions.cpp, src/include/duckdb/function/window/window_collection.hpp. '
             'Loup: source/function/window/window_executor.loup, source/function/window/window_collection.loup. '
             'WindowExecutor global and local states, WindowCollection with its column cursors and the templated '
             'readers in the header, and the shared-expression table that evaluates identical argument expressions '
             'once per chunk. '
             'Depends on: E12.10. '
             'Tests: test/sql/window/test_window_cse.test, test/sql/window/test_volatile_independence.test. '
             'Done when: these pass unchanged.'),
            ('E12.13', 'Frame boundaries: ROWS, RANGE, GROUPS and EXCLUDE', F, 'p1',
             'Upstream: src/function/window/window_boundaries_state.cpp. '
             'Loup: source/function/window/window_boundaries_state.loup. '
             'Partition and peer boundaries, frame start/end for every frame type and offset expression, RANGE '
             'with numeric and INTERVAL offsets searched in the sorted order key with NULL handling, the errors for '
             'negative or NULL offsets, EXCLUDE CURRENT ROW, GROUP and TIES, and the valid start/end clamps. '
             'Depends on: E12.12. '
             'Tests: test/sql/window/test_window_rows.test, test/sql/window/test_window_range.test_slow, '
             'test/sql/window/test_window_groups.test_slow, test/sql/window/test_window_exclude.test_slow, '
             'test/sql/window/test_negative_range.test, test/sql/window/test_boundary_expr.test, '
             'test/sql/window/test_empty_frames.test, test/sql/window/window_valid_end.test_slow, '
             'test/sql/window/test_window_interval.test, test/sql/window/test_range_optimisation.test. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E12.s4', "title": 'Window functions', "items": [
            ('E12.14', 'ROW_NUMBER, NTILE, RANK, DENSE_RANK, PERCENT_RANK and CUME_DIST', F, 'p1',
             'Upstream: src/function/window/window_rownumber_function.cpp, src/function/window/window_rank_function.cpp. '
             'Loup: source/function/window/window_rownumber_function.loup, '
             'source/function/window/window_rank_function.loup. '
             'Peer-based ranks, NTILE bucket arithmetic and its argument errors, and the ORDER BY-argument forms '
             '(rank and row_number ordered differently from the frame) through token and index trees (E12.19). '
             'Depends on: E12.13, E12.19. '
             'Tests: test/sql/window/test_rank.test, test/sql/window/test_dense_rank.test, test/sql/window/test_ntile.test, '
             'test/sql/window/test_cume_dist_orderby.test, test/sql/window/test_rank_orderby.test, '
             'test/sql/window/test_rownumber_orderby.test. '
             'Done when: these pass unchanged.'),
            ('E12.15', 'Value functions: LEAD, LAG, FIRST_VALUE, LAST_VALUE, NTH_VALUE and FILL', F, 'p1',
             'Upstream: src/function/window/window_value_function.cpp. '
             'Loup: source/function/window/window_value_function.loup. '
             'IGNORE NULLS through validity scans, default values and offset errors, ORDER BY arguments (lead/lag '
             'over a secondary order), and FILL interpolating missing values linearly over numeric and temporal '
             'order keys (TryExtrapolate). '
             'Depends on: E12.13, E12.19. '
             'Tests: test/sql/window/test_lead_lag.test, test/sql/window/test_leadlag_orderby.test, '
             'test/sql/window/test_nthvalue.test, test/sql/window/test_ignore_nulls.test, test/sql/window/test_fill.test_slow, '
             'test/sql/window/test_fill_orderby.test, test/sql/window/test_value_orderby.test. '
             'Done when: these pass unchanged.'),
            ('E12.16', 'Window aggregates: executor, naive and constant aggregators', F, 'p1',
             'Upstream: src/function/window/window_aggregate_function.cpp, src/function/window/window_aggregator.cpp, '
             'src/function/window/window_aggregate_states.cpp, src/function/window/window_naive_aggregator.cpp, '
             'src/function/window/window_constant_aggregator.cpp. '
             'Loup: source/function/window/window_aggregate_function.loup, source/function/window/window_aggregator.loup. '
             'Aggregator selection (constant frames, custom window callbacks, segment tree, distinct, naive; '
             'forced by debug_window_mode), FILTER in window aggregates, the naive aggregator for '
             'order-sensitive aggregates, the constant aggregator for whole-partition frames. '
             'Depends on: E12.13, E19. '
             'Tests: test/sql/window/test_naive_aggregation.test, test/sql/window/test_window_constant_aggregate.test, '
             'test/sql/window/test_window_constant_allocator.test, test/sql/window/test_window_filter.test, '
             'test/sql/window/test_window_string_agg.test. '
             'Done when: these pass unchanged.'),
            ('E12.17', 'Segment tree and custom window aggregators', F, 'p1',
             'Upstream: src/function/window/window_segment_tree.cpp, src/function/window/window_custom_aggregator.cpp. '
             'Loup: source/function/window/window_segment_tree.loup, source/function/window/window_custom_aggregator.loup. '
             'Segment trees of combined states with parallel level construction and frame evaluation by combining '
             'O(log n) nodes; the custom aggregator calling aggregates\' own window callbacks (quantile, mode, '
             'MAD in E19). '
             'Depends on: E12.16. '
             'Tests: test/sql/window/test_custom_spooling.test_slow, test/sql/window/window_rolling_summation.test_slow, '
             'test/sql/window/test_window_wide_frame.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.18', 'DISTINCT window aggregates', F, 'p2',
             'Upstream: src/function/window/window_distinct_aggregator.cpp. '
             'Loup: source/function/window/window_distinct_aggregator.loup. '
             'Distinct aggregates over frames via a merge sort tree of previous-occurrence indexes with state '
             'combining at tree levels, built in parallel. '
             'Depends on: E12.16, E12.19. '
             'Tests: test/sql/window/test_window_distinct.test, test/sql/window/test_window_distinct.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.19', 'Merge sort trees, index trees and token trees', F, 'p1',
             'Upstream: src/include/duckdb/execution/merge_sort_tree.hpp, src/function/window/window_merge_sort_tree.cpp, '
             'src/function/window/window_index_tree.cpp, src/function/window/window_token_tree.cpp. '
             'Loup: source/execution/merge_sort_tree.loup, source/function/window/window_merge_sort_tree.loup. '
             'The generic merge sort tree with cascading pointers (template in the header: element and index types, '
             'fan-out, cascading), its parallel build, selectNth and range-count queries, and the window wrappers: '
             'index trees for ORDER BY arguments and token trees for ranks with secondary orders. Also used by '
             'windowed quantiles (E19). '
             'Depends on: E12.12. '
             'Tests: test/sql/window/test_rank_orderby.test, test/sql/window/test_quantile_window.test. '
             'Done when: these pass unchanged and unit tests (E12.22) cover selectNth and range counts.'),
            ('E12.20', 'Loup skip list for windowed quantiles (replaces third_party/skiplist)', F, 'p2',
             'Upstream: third_party/skiplist/. '
             'Loup: source/lib/skiplist/. '
             'An indexable skip list (insert, remove, at-index, rolling median) for the quantile window state in '
             'core_functions (quantile_state.hpp, E19). Results must not depend on level randomness; use a seeded '
             'generator for reproducible structure. '
             'Depends on: E19. '
             'Tests: test/sql/window/test_quantile_window.test, test/sql/window/test_quantile_window.test_slow, '
             'test/sql/window/test_mad_window.test, test/sql/window/test_mode_window.test. '
             'Done when: these pass unchanged with the skip list.'),
        ]},
        {"key": 'E12.s5', "title": 'QUALIFY, tests and performance', "items": [
            ('E12.21', 'QUALIFY, parallel and out-of-core windows', T, 'p2',
             'QUALIFY filters above windows (binder in E07), partitions processed in parallel, partitions larger '
             'than memory paged through the buffer manager. '
             'Depends on: E12.10, E07, E13. '
             'Tests: test/sql/aggregate/qualify, test/sql/window/test_parallel_window.test_slow, '
             'test/sql/window/test_partition_flushing.test_slow, test/sql/window/window_partition_paging.test_slow, '
             'test/sql/window/test_thread_count.test, test/sql/window/test_window_finalize_race.test, '
             'test/sql/outofcore/out_of_core_window.test_slow. '
             'Done when: these pass unchanged.'),
            ('E12.22', 'Unit tests for sort, merge and window structures', T, 'p2',
             'Loup: tests/unit/common/sort/, tests/unit/function/window/. '
             'Sorted runs and merges on random keys of every width against a reference sort, boundaries for every '
             'frame type on hand-made partitions, segment tree and merge sort tree queries against brute force, '
             'the skip list against a sorted list. '
             'Depends on: E12.4, E12.13, E12.17, E12.19, E12.20. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E12.23', 'test/sql/order and test/sql/topn pass unchanged', T, 'p1',
             'The LIMIT files in test/sql/order also need E09. '
             'Depends on: E09. '
             'Tests: test/sql/order (33), test/sql/topn (21). '
             'Done when: all 54 files pass unchanged.'),
            ('E12.24', 'test/sql/window passes unchanged', T, 'p1',
             'Depends on: E19. '
             'Tests: test/sql/window (78). '
             'Done when: all 78 files pass unchanged, including test_window_tpcds.test and '
             'test_window_walmart.test_slow.'),
            ('E12.25', 'Performance: sort, TopN and windows within 2x of the reference', T, 'p2',
             'Depends on: E35. '
             'Tests: benchmark/micro/order, benchmark/micro/window, benchmark/tpcds. '
             'Done when: each micro benchmark and the window-heavy TPC-DS queries are within 2x of reference '
             'DuckDB v1.5.6 on the same host and threads.'),
            ('E12.26', 'Native leak check of sort and windows', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Repeated large ORDER BY, TopN and window queries, out-of-core sorts, queries cancelled during merge. '
             'Depends on: E35. '
             'Done when: memory is flat over the run and no temporary file is left.'),
        ]},
    ],
}
