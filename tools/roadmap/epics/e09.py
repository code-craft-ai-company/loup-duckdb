"""E09 Execution core: plan generator, expressions, pipelines, scheduler (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E09', "title": 'E09 Execution core: plan generator, expressions, pipelines, scheduler',
    "start": '2027-04-05', "end": '2027-08-13',
    "segments": [
        {"key": 'E09.s1', "title": 'Loup design and the physical operator framework', "items": [
            ('E09.1', 'Design: physical operators, operator states and plan ownership in Loup', T, 'p1',
             'Upstream: src/include/duckdb/execution/physical_operator.hpp, '
             'src/include/duckdb/execution/physical_plan_generator.hpp. '
             'Loup: source/execution/physical_operator.loup. '
             'Decide how C++ virtual dispatch becomes Loup code: PhysicalOperator has some 30 virtual hooks in three '
             'roles (source, operator, sink) plus Cast<T>() downcasts, and every operator subclasses '
             'Global/Local Sink/Source/Operator states. Decide who owns operators (upstream: the PhysicalPlan arena; '
             'operators hold references to children), how per-PhysicalType template instantiations are written '
             'without templates, that hashes and salts use explicit wrapping arithmetic (Loup int arithmetic is '
             'checked), and how per-row buffers avoid Loup list-value copies (list fields are values). '
             'Depends on: E03, E04. '
             'Done when: a design note under specs/ is agreed and E09.6, E09.20 and a sink (E10 ungrouped COUNT) '
             'are written on it.'),
            ('E09.2', 'PhysicalOperator base, CachingPhysicalOperator and operator states', F, 'p1',
             'Upstream: src/execution/physical_operator.cpp, src/include/duckdb/execution/physical_operator_states.hpp, '
             'src/include/duckdb/execution/execution_context.hpp, src/include/duckdb/execution/progress_data.hpp, '
             'src/include/duckdb/execution/physical_table_scan_enum.hpp. '
             'Loup: source/execution/physical_operator.loup. '
             'Base defaults (the "not implemented" errors for missing Sink/GetData), BuildPipelines default, '
             'GetSources, EstimatedThreadCount, CanSaturateThreads, SelectOperatorCachingMode, and '
             'CachingPhysicalOperator, which buffers small output chunks until a vector fills (never for '
             'LIST/MAP/ARRAY or structs containing them; off with enable_caching_operators or in streaming results). '
             'Result enums (OperatorResultType, SinkResultType, SourceResultType, finalize types) exactly as upstream. '
             'Depends on: E09.1. '
             'Tests: test/sql/settings/enable_caching_operators.test_slow. '
             'Done when: the test passes and every operator task of E09-E17 builds on this base.'),
        ]},
        {"key": 'E09.s2', "title": 'Expression executor', "items": [
            ('E09.3', 'ExpressionExecutor core: states, references, constants, parameters, casts and functions', F, 'p1',
             'Upstream: src/execution/expression_executor.cpp, src/execution/expression_executor_state.cpp, '
             'src/execution/expression_executor/execute_reference.cpp, '
             'src/execution/expression_executor/execute_constant.cpp, '
             'src/execution/expression_executor/execute_parameter.cpp, '
             'src/execution/expression_executor/execute_cast.cpp, '
             'src/execution/expression_executor/execute_function.cpp. '
             'Loup: source/execution/expression_executor.loup, source/execution/expression_executor/. '
             'Execute (vector result), Select (true/false selection vectors), ExecuteScalar and TryEvaluateScalar, '
             'the per-expression state tree with function local state, TRY_CAST and cast error context, '
             'verification of function results in debug builds, volatile functions re-evaluated per row. '
             'Depends on: E03, E04, E07, E18. '
             'Tests: test/sql/projection/test_scalar_projection.test, test/sql/projection/test_complex_expressions.test, '
             'test/sql/cast/test_try_cast.test. '
             'Done when: these pass unchanged.'),
            ('E09.4', 'Comparison, conjunction, BETWEEN and adaptive filters', F, 'p1',
             'Upstream: src/execution/expression_executor/execute_comparison.cpp, '
             'src/execution/expression_executor/execute_conjunction.cpp, '
             'src/execution/expression_executor/execute_between.cpp, src/execution/adaptive_filter.cpp, '
             'src/include/duckdb/execution/adaptive_filter.hpp. '
             'Loup: source/execution/expression_executor/execute_comparison.loup, source/execution/adaptive_filter.loup. '
             'Selection-based comparisons for all physical types including nested types and IS [NOT] DISTINCT FROM, '
             'AND/OR short-circuit on selection vectors, BETWEEN as two comparisons, and the adaptive filter that '
             'reorders conjunction children by measured cost with random swaps (results must not depend on the '
             'order, so errors from a later child must not fire on rows an earlier child removed). '
             'Depends on: E09.3, E04. '
             'Tests: test/sql/conjunction, test/sql/function/generic/test_between.test, '
             'test/sql/function/generic/test_between_sideeffects.test, test/sql/function/operator/test_comparison.test, '
             'test/sql/filter/test_constant_comparisons.test. '
             'Done when: these pass unchanged.'),
            ('E09.5', 'CASE and operator expressions: IN, NOT, IS NULL, COALESCE, TRY', F, 'p1',
             'Upstream: src/execution/expression_executor/execute_case.cpp, '
             'src/execution/expression_executor/execute_operator.cpp. '
             'Loup: source/execution/expression_executor/execute_case.loup, '
             'source/execution/expression_executor/execute_operator.loup. '
             'CASE evaluates each THEN only on the rows its WHEN selected (an error in a branch that no row takes '
             'must not be raised), IN lists as OR-ed comparisons with NULL semantics, COALESCE evaluating '
             'arguments lazily on remaining NULL rows, TRY catching errors per row and yielding NULL. '
             'Depends on: E09.3. '
             'Tests: test/sql/function/generic/test_case.test_slow, test/sql/function/generic/case_short_circuit.test, '
             'test/sql/function/generic/case_condition.test, test/sql/function/generic/test_in.test, '
             'test/sql/projection/coalesce_error.test, test/sql/projection/test_coalesce.test_slow, '
             'test/sql/error/test_try_expression.test_slow. '
             'Done when: these pass unchanged.'),
            ('E09.6', 'Unit tests for the expression executor', T, 'p2',
             'Loup: tests/unit/execution/expression_executor_test.lpscr. '
             'Execute and Select over flat, constant, dictionary and sequence vectors with selection vectors and '
             'NULLs, for every expression class; adaptive-filter reordering must not change results. '
             'Depends on: E09.3, E09.4, E09.5. '
             'Done when: the unit tests run under tools/test.sh in interpreted and native modes.'),
        ]},
        {"key": 'E09.s3', "title": 'Physical plan generation', "items": [
            ('E09.7', 'Physical plan generator, column binding resolution and physical EXPLAIN', F, 'p1',
             'Upstream: src/execution/physical_plan_generator.cpp, src/execution/column_binding_resolver.cpp, '
             'src/execution/physical_plan/plan_create_secret.cpp. Loup: '
             'source/execution/physical_plan_generator.loup, source/execution/column_binding_resolver.loup, '
             'source/execution/physical_plan/. Dispatch over every LogicalOperatorType (each plan_*.cpp is '
             'ported with its operator task in E09-E17), ResolveAndPlan turning column bindings into '
             'BoundReferenceExpressions ("Failed to bind column reference" internal errors), the PhysicalPlan '
             'arena, PreserveInsertionOrder/UseBatchIndex helpers, extension operators, the '
             'debug_verify_vector root wrapper (E09.30), and planning for operators owned by E21 and E24 (COPY '
             'TO picks batch, per-thread or partitioned writers; COPY DATABASE; EXPORT; CREATE SECRET). '
             "Physical EXPLAIN text comes from each operator's ParamsToString through the tree renderer (E02) "
             'and must match byte for byte. Depends on: E07, E08, E02, E21. Tests: test/sql/explain (6). Done '
             'when: test/sql/explain passes unchanged.'),
        ]},
        {"key": 'E09.s4', "title": 'Pipelines, events and the executor', "items": [
            ('E09.8', 'Pipeline and MetaPipeline construction', F, 'p1',
             'Upstream: src/parallel/pipeline.cpp, src/parallel/meta_pipeline.cpp, '
             'src/include/duckdb/parallel/pipeline.hpp, src/include/duckdb/parallel/meta_pipeline.hpp. '
             'Loup: source/parallel/pipeline.loup, source/parallel/meta_pipeline.loup. '
             'Split the plan at sinks into pipelines (source, operators, sink), child meta-pipelines for build sides, '
             'union pipelines, finish-pipeline dependencies, recursive-CTE meta-pipelines, and Pipeline::Schedule '
             'deciding parallelism from the source\'s MaxThreads; batch-index assignment for order-preserving sinks. '
             'Depends on: E09.2. '
             'Tests: test/sql/parallelism/intraquery/depth_first_evaluation.test_slow, '
             'test/sql/parallelism/intraquery/depth_first_evaluation_union_and_join.test, '
             'test/sql/setops/union_pipeline.test. '
             'Done when: these pass and unit tests (E09.31) check pipeline shapes of join, union and CTE plans.'),
            ('E09.9', 'PipelineExecutor: push-based chunk flow, caching flush and batch indexes', F, 'p1',
             'Upstream: src/parallel/pipeline_executor.cpp, src/include/duckdb/parallel/pipeline_executor.hpp. '
             'Loup: source/parallel/pipeline_executor.loup. '
             'Execute with a chunk budget, the in-process operator stack for HAVE_MORE_OUTPUT, FinalExecute and '
             'TryFlushCachingOperators at the end, BLOCKED results from sources and sinks (interrupts, E09.15), '
             'NextBatch with the minimum batch index, PushFinalize, and the profiler hooks around each operator. '
             'Depends on: E09.8, E24. '
             'Tests: test/sql/limit/streaming_limit_pipeline_flush.test, '
             'test/sql/limit/streaming_limit_pipeline_flush2.test, '
             'test/sql/parallelism/intraquery/test_simple_parallelism.test. '
             'Done when: these pass unchanged.'),
            ('E09.10', 'Events and the pipeline lifecycle', F, 'p1',
             'Upstream: src/parallel/event.cpp, src/parallel/base_pipeline_event.cpp, src/parallel/pipeline_event.cpp, '
             'src/parallel/pipeline_initialize_event.cpp, src/parallel/pipeline_prepare_finish_event.cpp, '
             'src/parallel/pipeline_finish_event.cpp, src/parallel/pipeline_complete_event.cpp, '
             'src/include/duckdb/parallel/event.hpp. '
             'Loup: source/parallel/event.loup, source/parallel/pipeline_event.loup. '
             'The event DAG per pipeline (initialize, run, prepare-finish, finish, complete), dependency counting, '
             'Finalize results that reschedule (SinkFinalizeType::BLOCKED, NO_OUTPUT_POSSIBLE) and operators that '
             'insert their own events (hash join, aggregate, window finalize tasks). '
             'Depends on: E09.8. '
             'Tests: test/sql/parallelism/intraquery/test_parallel_nested_aggregates.test. '
             'Done when: the test passes and the event order matches upstream in unit tests.'),
            ('E09.11', 'Executor: scheduling, task loop, cancellation, errors and results', F, 'p1',
             'Upstream: src/parallel/executor.cpp, src/include/duckdb/execution/executor.hpp, '
             'src/include/duckdb/execution/task_error_manager.hpp. '
             'Loup: source/parallel/executor.loup. '
             'ScheduleEvents over all meta-pipelines (with the cycle check), ExecuteTask for pending queries '
             '(dry runs, partial execution), CancelTasks on error or interrupt, the first error wins and is rethrown '
             'as the reference does, streaming result collectors that block producers, rescheduling of recursive '
             'CTE pipelines, progress for the progress bar, Reset between executions. '
             'Depends on: E09.10, E24. '
             'Tests: test/sql/parallelism/intraquery/error_in_pipeline.test, test/sql/progress_bar. '
             'Done when: these pass and a query interrupted mid-run frees every task (E09.36).'),
        ]},
        {"key": 'E09.s5', "title": 'Task scheduler and threads', "items": [
            ('E09.12', 'Design: threads, atomics and task lifetime on the Loup runtime', T, 'p1',
             'Upstream: src/include/duckdb/parallel/task_scheduler.hpp, src/include/duckdb/parallel/executor_task.hpp. '
             'Loup: source/parallel/. '
             'Map shared_ptr<Task>, weak_ptr wake-ups, atomics, mutexes, condition variables, thread-local '
             'contexts and semaphores onto the E01 platform layer and Loup reference counting; decide how worker '
             'threads hold tasks that a blocked operator later reschedules, and the single-threaded mode for a '
             'target without threads (upstream DUCKDB_NO_THREADS; first Helios bring-up). '
             'Depends on: E01. '
             'Done when: the note is agreed and E01 offers every primitive it needs.'),
            ('E09.13', 'TaskScheduler, worker threads and producer tokens', F, 'p1',
             'Upstream: src/parallel/task_scheduler.cpp, src/parallel/executor_task.cpp, src/parallel/task_executor.cpp, '
             'src/parallel/task_notifier.cpp, src/parallel/thread_context.cpp, src/include/duckdb/parallel/task.hpp, '
             'src/include/duckdb/parallel/task_counter.hpp, src/include/duckdb/parallel/parallel_destroy_task.hpp. '
             'Loup: source/parallel/task_scheduler.loup, source/parallel/task_executor.loup. '
             'SET threads and external_threads, RelaunchThreads, ExecuteForever with semaphore signalling, '
             'per-producer dequeue, YieldThread, CPU id estimation through the platform, pin_threads and '
             'scheduler_process_partial, allocator flush settings accepted and stored (jemalloc is dropped), '
             'TaskExecutor for helper task groups and ParallelDestroyTask. '
             'Depends on: E09.12, E09.14, E01. '
             'Tests: test/sql/settings/setting_threads.test, test/sql/parallelism/intraquery/test_verify_parallelism.test. '
             'Done when: these pass unchanged.'),
            ('E09.14', 'MPMC task queue (replaces third_party/concurrentqueue)', F, 'p1',
             'Upstream: third_party/concurrentqueue/, src/include/duckdb/parallel/concurrentqueue.hpp. '
             'Loup: source/lib/concurrentqueue/. '
             'The queue the scheduler uses: enqueue and bulk enqueue under a producer token, dequeue from a given '
             'producer or any, approximate size, and the lightweight semaphore. A mutex and condition-variable '
             'queue is acceptable if E09.35 meets its target; otherwise lock-free. Use a Loup runtime queue instead '
             'if one exists that runs natively and freestanding. '
             'Depends on: E01. '
             'Done when: a stress unit test (N producers, M consumers, no loss, no duplicates) passes natively and '
             'under the leak check.'),
            ('E09.15', 'Interrupts, blocked tasks and async results', F, 'p1',
             'Upstream: src/parallel/interrupt.cpp, src/parallel/async_result.cpp, src/include/duckdb/parallel/interrupt.hpp, '
             'src/include/duckdb/parallel/async_result.hpp, src/include/duckdb/parallel/sleep_async_task.hpp. '
             'Loup: source/parallel/interrupt.loup, source/parallel/async_result.loup. '
             'InterruptState callbacks that reschedule a blocked task (weak reference) or wake the waiting thread; '
             'AsyncResult running AsyncTasks as executor tasks with a completion counter; the sleep tasks used by '
             'the async debug mode. '
             'Depends on: E09.13. '
             'Done when: unit tests with a blocking source and a blocking sink pass natively, and buffered result '
             'collectors (E09.25) block and resume.'),
            ('E09.16', 'Order preservation and batch indexes', F, 'p1',
             'Upstream: src/include/duckdb/execution/partition_info.hpp. '
             'Loup: source/execution/partition_info.loup. '
             'Partition data (batch index, partition values) from sources, preserve_insertion_order through the '
             'plan generator, batch-aware sinks (limit, collectors, insert, COPY) receiving batches out of order '
             'and emitting in order. '
             'Depends on: E09.9. '
             'Tests: test/sql/limit/test_preserve_insertion_order.test, '
             'test/sql/parallelism/intraquery/parallel_materialization.test_slow, '
             'test/sql/copy/parquet/copy_preserve_order.test_slow. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E09.s6', "title": 'Scans, projection and filter', "items": [
            ('E09.17', 'Table scan operator and its plan', F, 'p1',
             'Upstream: src/execution/operator/scan/physical_table_scan.cpp, src/execution/physical_plan/plan_get.cpp, '
             'src/include/duckdb/execution/operator/scan/physical_table_scan.hpp. '
             'Loup: source/execution/operator/scan/physical_table_scan.loup, source/execution/physical_plan/plan_get.loup. '
             'PhysicalTableScan over any table function: global and local init, projection ids, table filters and '
             'dynamic filters, partition data and progress, EXPLAIN parameters (Function, Projections, Filters, '
             '~N rows). plan_get also plans in-out functions with input (casting projection first), filters that '
             'cannot be pushed (PhysicalFilter above), and virtual columns such as rowid. '
             'Depends on: E09.2, E20. '
             'Tests: test/sql/explain/test_explain_table_scan.test, test/sql/projection/test_row_id.test, '
             'test/sql/filter/test_struct_pushdown.test. '
             'Done when: these pass unchanged.'),
            ('E09.18', 'The seq_scan table function over DuckDB tables', F, 'p1',
             'Upstream: src/function/table/table_scan.cpp. '
             'Loup: source/function/table/table_scan.loup. '
             'Parallel row-group scans with filter pushdown into storage, row-id and virtual columns, statistics and '
             'cardinality, partition data and stats, row-group ordering for TopN, bind-data serialization. The '
             'index-scan path in the same file (DuckIndexScanState, TryScanIndex) is E17. '
             'Depends on: E13, E14, E15. '
             'Tests: test/sql/filter/test_zonemap.test_slow, test/sql/filter/test_zonemap_segment.test, '
             'test/sql/select, test/sql/projection/coalesce_rowid.test. '
             'Done when: these pass unchanged.'),
            ('E09.19', 'Small scans: column data, dummy, empty result and VALUES', F, 'p1',
             'Upstream: src/execution/operator/scan/physical_column_data_scan.cpp, '
             'src/execution/operator/scan/physical_dummy_scan.cpp, src/execution/operator/scan/physical_empty_result.cpp, '
             'src/execution/operator/scan/physical_expression_scan.cpp, '
             'src/execution/physical_plan/plan_column_data_get.cpp, src/execution/physical_plan/plan_dummy_scan.cpp, '
             'src/execution/physical_plan/plan_empty_result.cpp, src/execution/physical_plan/plan_expression_get.cpp. '
             'Loup: source/execution/operator/scan/. '
             'The column data scan also serves CTE scans, delim scans (E11) and recursive-CTE working tables; the '
             'expression scan evaluates VALUES rows, including ones with subqueries, one row at a time. '
             'Depends on: E09.2, E04. '
             'Tests: test/sql/projection/test_value_list.test, test/sql/projection/test_many_values.test_slow, '
             'test/sql/select/test_select_empty_table.test. '
             'Done when: these pass unchanged.'),
            ('E09.20', 'Projection and filter operators', F, 'p1',
             'Upstream: src/execution/operator/projection/physical_projection.cpp, '
             'src/execution/operator/filter/physical_filter.cpp, src/execution/physical_plan/plan_projection.cpp, '
             'src/execution/physical_plan/plan_filter.cpp. '
             'Loup: source/execution/operator/projection/physical_projection.loup, '
             'source/execution/operator/filter/physical_filter.loup. '
             'Projection (and the join projection helper), filter as a caching operator using Select, plan_filter '
             'merging conjunctions and removing redundant projections. '
             'Depends on: E09.3, E09.4. '
             'Tests: test/sql/projection, test/sql/filter. '
             'Done when: both directories pass unchanged.'),
            ('E09.21', 'UNNEST, table in-out functions and PIVOT', F, 'p1',
             'Upstream: src/execution/operator/projection/physical_unnest.cpp, '
             'src/execution/operator/projection/physical_tableinout_function.cpp, '
             'src/execution/operator/projection/physical_pivot.cpp, src/execution/physical_plan/plan_unnest.cpp, '
             'src/execution/physical_plan/plan_pivot.cpp. '
             'Loup: source/execution/operator/projection/. '
             'UNNEST in the select list with several lists padded with NULLs to the longest, empty and NULL lists '
             'producing no rows; in-out table functions with projected input columns and WITH ORDINALITY; the '
             'PIVOT operator that maps grouped rows onto pivot columns. '
             'Depends on: E09.3, E20. '
             'Tests: test/sql/ordinality, test/sql/types/list/unnest_null_empty.test, test/sql/types/list/unnest_types.test, '
             'test/sql/types/list/unnest_table_function.test, test/sql/types/struct/unnest_struct.test, test/sql/pivot. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E09.s7', "title": 'Limit, sample and result collection', "items": [
            ('E09.22', 'LIMIT, OFFSET, streaming limit and LIMIT PERCENT', F, 'p1',
             'Upstream: src/execution/operator/helper/physical_limit.cpp, '
             'src/execution/operator/helper/physical_streaming_limit.cpp, '
             'src/execution/operator/helper/physical_limit_percent.cpp, src/execution/physical_plan/plan_limit.cpp. '
             'Loup: source/execution/operator/helper/physical_limit.loup. '
             'Order-preserving parallel LIMIT that buffers per batch and emits in batch order, streaming limit when '
             'order does not matter, LIMIT/OFFSET from expressions and parameters (negative and overflow errors as '
             'upstream), LIMIT n PERCENT materializing its input. '
             'Depends on: E09.16. '
             'Tests: test/sql/limit (11), test/sql/order/test_limit.test, test/sql/order/test_limit_percent.test, '
             'test/sql/order/negative_offset.test, test/sql/order/limit_parameter.test. '
             'Done when: these pass unchanged.'),
            ('E09.23', 'Reservoir sampling structures and persisted table samples', F, 'p2',
             'Upstream: src/execution/sample/reservoir_sample.cpp, src/execution/sample/base_reservoir_sample.cpp, '
             'src/include/duckdb/execution/reservoir_sample.hpp. '
             'Loup: source/execution/sample/reservoir_sample.loup. '
             'Weighted reservoir sampling with a seeded random engine (E02 PCG) so the same seed gives the same '
             'sample, the percentage reservoir, merging thread-local samples, vacuuming, and the serialized '
             'ReservoirChunk that tables persist as their sample (byte-compatible with the reference). '
             'Depends on: E02, E13. '
             'Tests: test/sql/sample/table_samples, test/sql/sample/same_seed_same_sample.test, '
             'test/sql/sample/same_seed_same_sample_vec_size_2.test. '
             'Done when: these pass unchanged and a sample written by the reference reads back identically.'),
            ('E09.24', 'Sample operators: USING SAMPLE, TABLESAMPLE, reservoir, Bernoulli and system', F, 'p2',
             'Upstream: src/execution/operator/helper/physical_reservoir_sample.cpp, '
             'src/execution/operator/helper/physical_streaming_sample.cpp, src/execution/physical_plan/plan_sample.cpp. '
             'Loup: source/execution/operator/helper/physical_reservoir_sample.loup. '
             'Reservoir sampling as a sink, Bernoulli and system sampling as streaming operators, seeds and the '
             'errors for unsupported combinations. '
             'Depends on: E09.23. '
             'Tests: test/sql/sample (22), test/sql/parallelism/intraquery/parallel_sample.test. '
             'Done when: these pass unchanged.'),
            ('E09.25', 'Result collectors: materialized, streaming, batch and buffered', F, 'p1',
             'Upstream: src/execution/operator/helper/physical_result_collector.cpp, '
             'src/execution/operator/helper/physical_materialized_collector.cpp, '
             'src/execution/operator/helper/physical_batch_collector.cpp, '
             'src/execution/operator/helper/physical_buffered_collector.cpp, '
             'src/execution/operator/helper/physical_buffered_batch_collector.cpp. '
             'Loup: source/execution/operator/helper/physical_result_collector.loup. '
             'Choose the collector from streaming vs materialized results and order preservation; buffered '
             'collectors block producers when the client buffer is full and resume on fetch (E09.15). '
             'Depends on: E09.16, E24. '
             'Tests: test/sql/parallelism/intraquery/parallel_materialization.test_slow, '
             'test/sql/outofcore/buffer_managed_query_result.test_slow. '
             'Done when: these pass and E24 streaming results run on these collectors.'),
        ]},
        {"key": 'E09.s8', "title": 'Set operations, CTEs and utility operators', "items": [
            ('E09.26', 'UNION and set-operation planning', F, 'p1',
             'Upstream: src/execution/operator/set/physical_union.cpp, src/execution/physical_plan/plan_set_operation.cpp. '
             'Loup: source/execution/operator/set/physical_union.loup, '
             'source/execution/physical_plan/plan_set_operation.loup. '
             'UNION ALL as pipeline union (ordered child meta-pipelines when order matters), UNION as UNION ALL plus '
             'a distinct hash aggregate, EXCEPT/INTERSECT as anti/semi hash joins (E11) with row_number windows for '
             'the ALL variants (E12), UNION BY NAME. '
             'Depends on: E09.8, E10, E11, E12. '
             'Tests: test/sql/setops (24). '
             'Done when: test/sql/setops passes unchanged.'),
            ('E09.27', 'Materialized CTEs', F, 'p1',
             'Upstream: src/execution/operator/set/physical_cte.cpp, src/execution/physical_plan/plan_cte.cpp. '
             'Loup: source/execution/operator/set/physical_cte.loup. '
             'Materialize the CTE once into a ColumnDataCollection and scan it from every reference (CTE scans via '
             'E09.19), with the pipeline dependencies that make the materialization run first. '
             'Depends on: E09.19. '
             'Tests: test/sql/cte/materialized, test/sql/cte/test_cte.test, test/sql/cte/test_cte_in_cte.test. '
             'Done when: these pass unchanged.'),
            ('E09.28', 'Recursive CTEs and USING KEY', F, 'p1',
             'Upstream: src/execution/operator/set/physical_recursive_cte.cpp, '
             'src/execution/physical_plan/plan_recursive_cte.cpp. '
             'Loup: source/execution/operator/set/physical_recursive_cte.loup. '
             'Iterate working table to intermediate table, re-executing the recursive pipelines each round '
             '(Executor rescheduling), UNION deduplication through an aggregate hash table (E10), USING KEY with '
             'the recurring table, and the deprecation warning text for UNION in USING KEY. '
             'Depends on: E09.11, E10. '
             'Tests: test/sql/cte/test_recursive_cte_union.test, test/sql/cte/test_recursive_cte_union_all.test, '
             'test/sql/cte/test_recursive_cte_recurring.test, test/sql/cte/recursive_cte_key_variant.test_slow, '
             'test/sql/cte/recursive_cte_complex_pipelines.test, test/sql/cte/warn_deprecated_union_in_using_key.test. '
             'Done when: these pass unchanged.'),
            ('E09.29', 'Session operators: SET, RESET, variables, transactions, PRAGMA, PREPARE, EXECUTE, LOAD', F, 'p1',
             'Upstream: src/execution/operator/helper/physical_set.cpp, '
             'src/execution/operator/helper/physical_reset.cpp, '
             'src/execution/operator/helper/physical_set_variable.cpp, '
             'src/execution/operator/helper/physical_transaction.cpp, '
             'src/execution/operator/helper/physical_pragma.cpp, '
             'src/execution/operator/helper/physical_prepare.cpp, '
             'src/execution/operator/helper/physical_execute.cpp, '
             'src/execution/operator/helper/physical_load.cpp, src/execution/physical_plan/plan_set.cpp, '
             'src/execution/physical_plan/plan_reset.cpp, src/execution/physical_plan/plan_pragma.cpp, '
             'src/execution/physical_plan/plan_prepare.cpp, src/execution/physical_plan/plan_execute.cpp, '
             'src/execution/physical_plan/plan_simple.cpp. Loup: source/execution/operator/helper/. SET/RESET '
             "with GLOBAL, SESSION and LOCAL scopes and the reference's errors for unknown settings (with "
             'suggestions), SET VARIABLE, BEGIN/COMMIT/ROLLBACK and auto-commit, PRAGMA calls, PREPARE and '
             'EXECUTE (rebinding when parameters change types), LOAD/INSTALL of a statically linked extension '
             'as a no-op (D7), CREATE SECRET and UPDATE EXTENSIONS as thin calls into E24 (secret manager, '
             'extension registry). plan_simple also plans ALTER, DROP, ATTACH and DETACH (operators in E16). '
             'Depends on: E24, E15. Tests: test/sql/variables, test/sql/settings/setting_alias.test, '
             'test/sql/prepared, test/sql/settings/reset. Done when: these pass unchanged.'),
            ('E09.30', 'EXPLAIN ANALYZE, VACUUM, ANALYZE and vector verification', F, 'p2',
             'Upstream: src/execution/operator/helper/physical_explain_analyze.cpp, '
             'src/execution/operator/helper/physical_vacuum.cpp, src/execution/operator/helper/physical_verify_vector.cpp, '
             'src/execution/physical_plan/plan_explain.cpp, src/execution/physical_plan/plan_vacuum.cpp. '
             'Loup: source/execution/operator/helper/. '
             'EXPLAIN [ANALYZE] output as a column data scan of the rendered text (explain_output setting), ANALYZE '
             'recomputing distinct-count statistics (E14), VACUUM, and PhysicalVerifyVector, which rewrites chunks '
             'into dictionary, constant, sequence and nested shapes for debug_verify_vector. '
             'Depends on: E09.7, E14, E24. '
             'Tests: test/sql/explain/test_explain_analyze.test, test/sql/vacuum, test/sql/vector_types, '
             'test/configs/variant_vector.json. '
             'Done when: these pass unchanged.'),
        ]},
        {"key": 'E09.s9', "title": 'Unit tests, sweeps, performance and leak checks', "items": [
            ('E09.31', 'Unit tests for pipelines, the scheduler and interrupts', T, 'p2',
             'Loup: tests/unit/parallel/. '
             'Pipeline shapes for join, union, CTE and recursive-CTE plans; event order; scheduler start, resize '
             'and stop; blocked tasks woken by interrupts; cancellation mid-query. '
             'Depends on: E09.8, E09.10, E09.13, E09.15. '
             'Done when: the tests pass in interpreted and native modes.'),
            ('E09.32', 'test/sql/projection, filter, conjunction and select pass unchanged', T, 'p1',
             'Tests: test/sql/projection (17), test/sql/filter (14), test/sql/conjunction (2), test/sql/select (9). '
             'Done when: all 42 files pass unchanged under the Loup runner.'),
            ('E09.33', 'test/sql/limit, sample, ordinality, variables, vacuum and vector_types pass unchanged', T, 'p1',
             'Tests: test/sql/limit (11), test/sql/sample (22), test/sql/ordinality (3), test/sql/variables (1), '
             'test/sql/vacuum (2), test/sql/vector_types (2). '
             'Done when: all 41 files pass unchanged.'),
            ('E09.34', 'test/sql/parallelism passes unchanged', T, 'p1',
             'The interquery files exercise concurrent appends, checkpoints, index and catalog changes and need '
             'E13, E15 and E17 too. '
             'Depends on: E13, E15, E17. '
             'Tests: test/sql/parallelism (70: intraquery 11, interquery 58). '
             'Done when: all 70 files pass unchanged, natively, with threads set as the tests ask.'),
            ('E09.35', 'Performance: execution core within 2x of the reference', T, 'p2',
             'Measure with E35\'s benchmark runner on the same host and thread count; TPC-H SF1 at 1, 4 and all '
             'threads to check scaling of the scheduler. '
             'Depends on: E35. '
             'Tests: benchmark/micro/case, benchmark/micro/filter, benchmark/micro/limit, '
             'benchmark/micro/result_collection, benchmark/micro/cte, benchmark/tpch. '
             'Done when: each named benchmark is within 2x of reference DuckDB v1.5.6 and TPC-H SF1 speeds up '
             'with threads as the reference does (within 25%).'),
            ('E09.36', 'Native leak check of the execution core', T, 'p2',
             'Loup: tools/leakcheck (E35). '
             'Long runs: 100k small queries in one connection, repeated parallel TPC-H SF0.1 queries, queries '
             'cancelled mid-pipeline and queries that fail in a worker thread. '
             'Depends on: E35. '
             'Done when: resident memory is flat over the run and no task, chunk or operator state is left alive.'),
        ]},
    ],
}
