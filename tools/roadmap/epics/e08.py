"""E08 Optimizer (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E08', "title": 'E08 Optimizer',
    "start": '2027-06-07', "end": '2027-12-17',
    "segments": [
        {"key": 'E08.s1', "title": 'Loup design, driver and EXPLAIN parity harness', "items": [
            ('E08.1', 'Design: optimizer passes over Loup plan trees', T, 'p1',
             'Upstream: src/include/duckdb/optimizer/optimizer.hpp, '
             'src/include/duckdb/optimizer/column_binding_replacer.hpp. Loup: source/optimizer/optimizer.loup. '
             'Passes either return a new plan (Optimize(unique_ptr) -> unique_ptr) or edit it in place through '
             'a visitor; settle how both work on the E07.1 tree model (children lists stored back, '
             'ColumnBindingReplacer over whole subtrees, pointers to operators kept across a pass, operator '
             'pointers used as map keys in join ordering and statistics). Interrupt checks between passes, '
             'ColumnBindingResolver::Verify after every pass, a profiler phase per pass. Depends on: E07.s1, '
             'E07. Done when: a design note in specs/ is accepted and a prototype pass (limit pushdown) runs '
             'under loup test and natively.'),
            ('E08.2', 'Design: deterministic order and arithmetic parity with the reference build', T, 'p1',
             'Upstream: src/optimizer/join_order/query_graph.cpp, src/optimizer/rule/distributivity.cpp, '
             'src/optimizer/expression_heuristics.cpp. '
             'Loup: source/optimizer/order_compat.loup (new). '
             'Plan text depends on C++ library behaviour: unordered_set/map iteration order (GetNeighbors and '
             'AddSuperSets in join enumeration, the expression_set_t candidate set in DistributivityRule keyed '
             'by Expression::Hash, column_binding_map_t in PredicateFactoring, RemoveDuplicateGroups and '
             'CompressedMaterialization) and std::sort tie order on more than 16 elements (ExpressionHeuristics '
             'costs, CardinalityEstimator SortTdoms, Deliminator candidates, CommonSubplan infos). Provide a '
             'libstdc++-compatible hashtable iteration order and introsort for exactly those sites, keep '
             'double arithmetic in cardinality estimation bit-identical, and decide where C++ idx_t wraps '
             'silently but Loup int arithmetic is checked. Depends on: E02, E07.2. '
             'Done when: a unit test in tests/unit/optimizer/ reproduces iteration and sort orders recorded from '
             'the reference build for each listed site.'),
            ('E08.3', 'Optimizer driver, pass order and disabled_optimizers', F, 'p1',
             'Upstream: src/optimizer/optimizer.cpp, src/include/duckdb/optimizer/optimizer_extension.hpp. '
             'Loup: source/optimizer/optimizer.loup. '
             '32 pass runs of 30 pass types in upstream order (CTE inlining and column lifetime run twice; '
             'compressed materialization runs inside statistics propagation), the 22 '
             'expression-rewriter rules in registration order, the skip for simple statements without children, '
             'disabled_optimizers names and errors, per-pass profiler metrics, pre- and post-optimizer extension '
             'hooks (built-in only, D7), BindScalarFunction helper. Depends on: E08.1, E07.s2, E24. '
             'Tests: test/sql/settings/setting_disabled_optimizer.test, '
             'test/sql/pragma/profiling/test_custom_profiling_optimizer_settings.test. '
             'Done when: the named tests pass and the optimizer metric names in profiling output equal the '
             'reference.'),
            ('E08.4', 'EXPLAIN parity harness against the reference build', T, 'p1',
             'Loup: tests/compat/explain/. '
             'The upstream optimizer tests match EXPLAIN with regexes, which does not prove equal plans. Extract '
             'every EXPLAIN statement from test/optimizer, test/sql/optimizer and test/sql/explain, add the 22 '
             'TPC-H, 99 TPC-DS and 113 JOB queries (benchmark/imdb_plan_cost/queries), run each on the reference '
             'DuckDB v1.5.6 and on loup-duckdb with explain_output=all (unoptimized logical, optimized logical, '
             'physical) in text and JSON, and diff byte for byte, including "~N rows" estimates. Each optimizer '
             'item below is done only when its part of this corpus is equal. Depends on: E00, E02, E26. '
             'Done when: the harness runs in tools/test.sh and reports per query and per section.'),
        ]},
        {"key": 'E08.s2', "title": 'Expression rewriter and rules', "items": [
            ('E08.5', 'Expression rewriter, rule framework and matchers', F, 'p1',
             'Upstream: src/optimizer/expression_rewriter.cpp, src/optimizer/matcher/expression_matcher.cpp, '
             'src/include/duckdb/optimizer/matcher/expression_type_matcher.hpp, '
             'src/include/duckdb/optimizer/matcher/function_matcher.hpp, '
             'src/include/duckdb/optimizer/matcher/logical_operator_matcher.hpp, '
             'src/include/duckdb/optimizer/matcher/set_matcher.hpp, src/include/duckdb/optimizer/matcher/type_matcher.hpp, '
             'src/include/duckdb/optimizer/matcher/type_matcher_id.hpp, src/include/duckdb/optimizer/rule.hpp, '
             'src/include/duckdb/optimizer/rule/list.hpp. '
             'Loup: source/optimizer/expression_rewriter.loup, source/optimizer/matcher/. '
             'ApplyRules restarts on the new node after a rule fires and keeps the alias; the set matcher '
             'policies (ORDERED, UNORDERED, SOME, SOME_ORDERED) and their binding order; rules apply per operator '
             'with the logical-operator matcher; filters are split into conjunctions first. '
             'Depends on: E08.3, E09. '
             'Tests: test/optimizer/grouping_expression_simplification.test, '
             'test/optimizer/expression_rewriter/functions_that_error_are_not_reordered.test. '
             'Done when: the named tests pass and matcher unit tests in tests/unit/optimizer/ pass.'),
            ('E08.6', 'Constant folding, constant order normalization and arithmetic simplification', F, 'p1',
             'Upstream: src/optimizer/rule/constant_folding.cpp, src/optimizer/rule/constant_order_normalization.cpp, '
             'src/optimizer/rule/arithmetic_simplification.cpp. '
             'Loup: source/optimizer/rule/. '
             'Folding evaluates foldable expressions with ExpressionExecutor::TryEvaluateScalar and leaves the '
             'expression alone when evaluation errors (the error surfaces at run time, not plan time); x+0, x*1, '
             'x/1, x-0 removal only where types are unchanged; constants moved to the right of commutative '
             'operators. Depends on: E08.5, E09. '
             'Tests: test/optimizer/constant_folding.test, test/optimizer/constant_order_normalization.test, '
             'test/optimizer/arithmetic_simplification.test, test/optimizer/misc/test_count_and_sum.test, '
             'test/sql/optimizer/expression/test_nop_arithmetic.test, '
             'test/sql/optimizer/expression/test_negation_limits.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.7', 'Comparison, conjunction and CASE simplification', F, 'p1',
             'Upstream: src/optimizer/rule/comparison_simplification.cpp, src/optimizer/rule/conjunction_simplification.cpp, '
             'src/optimizer/rule/case_simplification.cpp. '
             'Loup: source/optimizer/rule/. '
             'Comparisons with NULL constants, casts on the column side removed only when the cast is invertible '
             '(TryCastToType both ways), AND/OR with constant TRUE/FALSE, CASE with constant conditions. '
             'Depends on: E08.5. '
             'Tests: test/optimizer/comparison_simplification.test, test/optimizer/conjunction_simplification.test, '
             'test/optimizer/case_simplification.test, test/optimizer/compare_blob.test, '
             'test/sql/optimizer/expression/test_comparison_simplification.test, '
             'test/sql/optimizer/expression/test_conjunction_optimization.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.8', 'Distributivity, predicate factoring and join-dependent filters', F, 'p1',
             'Upstream: src/optimizer/rule/distributivity.cpp, src/optimizer/rule/predicate_factoring.cpp, '
             'src/optimizer/rule/join_dependent_filter.cpp. '
             'Loup: source/optimizer/rule/. '
             'Factor common terms out of OR, extract single-column predicates from disjunctions, and derive '
             'per-side filters from OR conditions spanning both join sides; the order of the extracted terms '
             'follows hash-container iteration (E08.2). Depends on: E08.5, E08.2. '
             'Tests: test/optimizer/distributivity_rule.test, test/sql/optimizer/predicate_factoring.test, '
             'test/optimizer/join_dependent_filter.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.9', 'Move constants, timestamp and enum comparisons, equal-or-null, IN simplification', F, 'p1',
             'Upstream: src/optimizer/rule/move_constants.cpp, src/optimizer/rule/timestamp_comparison.cpp, '
             'src/optimizer/rule/enum_comparison.cpp, src/optimizer/rule/equal_or_null_simplification.cpp, '
             'src/optimizer/rule/in_clause_simplification_rule.cpp, '
             'src/include/duckdb/optimizer/rule/in_clause_simplification.hpp. '
             'Loup: source/optimizer/rule/. '
             'x + C1 = C2 rewritten with overflow checks (no rewrite when C2 - C1 overflows, signed vs unsigned), '
             'timestamp compared to a date cast, enum-to-varchar casts removed in comparisons, '
             'a = b OR (a IS NULL AND b IS NULL) to IS NOT DISTINCT FROM, casts removed from IN lists. '
             'Depends on: E08.5. '
             'Tests: test/optimizer/move_constants.test, test/optimizer/issue_12181.test, '
             'test/optimizer/optimize_unsigned_vs_signed_ints.test, test/optimizer/timestamp_comparisons.test, '
             'test/sql/optimizer/expression/test_move_constants.test, test/sql/optimizer/expression/test_timestamp_offset.test, '
             'test/sql/optimizer/expression/test_date_subtract_filter.test, '
             'test/sql/optimizer/expression/test_equal_or_null_optimization.test, '
             'test/sql/optimizer/expression/test_in_clause_simplification.test, '
             'test/sql/optimizer/expression/test_casting_negative_integer_to_bit.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.10', 'date_part and date_trunc simplification', F, 'p2',
             'Upstream: src/optimizer/rule/date_part_simplification.cpp, src/optimizer/rule/date_trunc_simplification.cpp. '
             'Loup: source/optimizer/rule/. '
             'date_part with a constant part becomes the specific function (year(x)); comparisons on '
             'date_trunc(part, col) with a constant become ranges on col, for DATE, TIMESTAMP and (with ICU) '
             'TIMESTAMPTZ, including the boundary rounding for non-truncated constants. Depends on: E08.5, E18, E31. '
             'Tests: test/optimizer/date_trunc_simplification.test, test/optimizer/date_trunc_simplification_icu.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.11', 'LIKE, regex and empty-needle rules', F, 'p1',
             'Upstream: src/optimizer/rule/like_optimizations.cpp, src/optimizer/rule/regex_optimizations.cpp, '
             'src/optimizer/rule/empty_needle_removal.cpp. '
             'Loup: source/optimizer/rule/. '
             'LIKE patterns to prefix/suffix/contains/equality; regexp_matches on literal or .*-delimited patterns '
             'to LIKE/contains, which reads the parsed RE2 Regexp tree (op kinds, FoldCase and OneLine flags), so '
             'the E28 regex engine must expose its parse tree; contains/prefix with an empty needle to TRUE. '
             'Depends on: E08.5, E28. '
             'Tests: test/optimizer/like_optimizer.test, test/optimizer/regex_optimizer.test, '
             'test/optimizer/regex_optimizer_coverage.test, test/optimizer/regex_to_like_optimizer.test, '
             'test/optimizer/needle_optimizer.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.12', 'Ordered and distinct aggregate rules', F, 'p1',
             'Upstream: src/optimizer/rule/ordered_aggregate_optimizer.cpp, '
             'src/optimizer/rule/distinct_aggregate_optimizer.cpp. '
             'Loup: source/optimizer/rule/. '
             'Drop ORDER BY from order-insensitive aggregates and orders on grouped columns (not with several '
             'grouping sets), drop DISTINCT from distinct-insensitive aggregates (min, max, bool_and...) and from '
             'windowed aggregates. Depends on: E08.5, E19. '
             'Tests: test/optimizer/ordered_aggregate.test, '
             'test/optimizer/expression_rewriter/ordered_aggregate_incorrectly_remove_order.test, '
             'test/sql/optimizer/expression/test_indistinct_aggregates.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
        ]},
        {"key": 'E08.s3', "title": 'Filter pushdown and pullup', "items": [
            ('E08.13', 'Filter combiner and table-filter generation', F, 'p1',
             'Upstream: src/optimizer/filter_combiner.cpp. '
             'Loup: source/optimizer/filter_combiner.loup. '
             'Equivalence sets with constant bounds (contradictions make the filter FALSE), transitive filters '
             'across equalities, and the conversion of filters into TableFilters: constant comparisons, IS NULL, '
             'IN lists (dense integer IN to a range), prefix LIKE ranges with FindNextLegalUTF8, OR of one column, '
             'struct_extract paths, and generic expression filters. Filters are generated in equivalence-set '
             'order (an ordered map). Depends on: E07.s8, E08.5. '
             'Tests: test/optimizer/transitive_filters.test, test/sql/filter/test_transitive_filters.test, '
             'test/optimizer/pushdown/table_filter_pushdown.test, test/optimizer/pushdown/table_or_pushdown.test, '
             'test/optimizer/pushdown/test_constant_or_null_pushdown.test, test/optimizer/pushdown/issue_18603.test, '
             'test/sql/optimizer/plan/test_table_filter_pushdown.test, '
             'test/sql/optimizer/plan/table_filter_pushdown_large_strings.test_slow, '
             'test/sql/filter/test_constant_comparisons.test, test/sql/filter/test_or_pushdown.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.14', 'Filter pushdown core: filters, projections, scans, LIMIT, DISTINCT', F, 'p1',
             'Upstream: src/optimizer/filter_pushdown.cpp, src/optimizer/pushdown/pushdown_filter.cpp, '
             'src/optimizer/pushdown/pushdown_projection.cpp, src/optimizer/pushdown/pushdown_get.cpp, '
             'src/optimizer/pushdown/pushdown_limit.cpp, src/optimizer/pushdown/pushdown_distinct.cpp. '
             'Loup: source/optimizer/filter_pushdown.loup, source/optimizer/pushdown/. '
             'Mark-to-semi join conversion (CheckMarkToSemi, not when the mark index is projected), filters that '
             'can throw are not moved past others, filters through projections are re-bound to the child '
             'expressions (not through volatile ones), pushdown into scans that accept table filters or '
             'complex filters, rowid filters, no pushdown under samples. Depends on: E08.13. '
             'Tests: test/optimizer/pushdown/filter_cannot_pushdown.test, '
             'test/optimizer/pushdown/filter_pushdown_on_expressions_with_error.test, test/optimizer/pushdown/issue_16104.test, '
             'test/optimizer/pushdown/issue_16671.test, test/optimizer/pushdown/no_mark_to_semi_if_mark_index_is_projected.test, '
             'test/optimizer/pushdown/distinct_from_pushdown.test, test/optimizer/pushdown/pushdown_after_statistics.test, '
             'test/optimizer/pushdown/timestamp_to_date_pushdown.test, test/optimizer/pushdown/pushdown_in_to_parquet.test, '
             'test/optimizer/pushdown/parquet_or_pushdown.test, test/optimizer/pushdown/test_pushdown_or.test_slow, '
             'test/optimizer/filter_pushdown/filter_pushdown_into_subquery.test, test/optimizer/csv_pushdown.test, '
             'test/sql/optimizer/plan/test_filter_pushdown.test, test/sql/optimizer/plan/test_filter_pushdown_duplicate.test, '
             'test/sql/optimizer/plan/test_filter_pushdown_large.test, test/sql/optimizer/plan/test_filter_pushdown_advanced.test_slow, '
             'test/sql/optimizer/test_no_pushdown_cast_into_cte.test, test/sql/optimizer/tests_no_pushdown_under_samples.test, '
             'test/sql/optimizer/test_rowid_pushdown.test, test/sql/optimizer/test_rowid_pushdown_plan.test, '
             'test/sql/optimizer/test_rowid_pushdown_deletes.test, test/optimizer/index_optimizer.test. '
             'Done when: the named tests pass (index_optimizer.test also needs the index scan choice in the table '
             'scan, E20 and E17), their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/pushdown/or_pushdown.benchmark, rowid_pushdown.benchmark and '
             'benchmark/micro/optimizer/throwing_filter_pushdown.benchmark run within 2x of the reference.'),
            ('E08.15', 'Filter pushdown through joins', F, 'p1',
             'Upstream: src/optimizer/pushdown/pushdown_inner_join.cpp, src/optimizer/pushdown/pushdown_left_join.cpp, '
             'src/optimizer/pushdown/pushdown_outer_join.cpp, src/optimizer/pushdown/pushdown_mark_join.cpp, '
             'src/optimizer/pushdown/pushdown_semi_anti_join.cpp, src/optimizer/pushdown/pushdown_single_join.cpp, '
             'src/optimizer/pushdown/pushdown_cross_product.cpp. '
             'Loup: source/optimizer/pushdown/. '
             'Inner joins and cross products are flattened and rebuilt with filters as join conditions; LEFT '
             'joins become inner when a filter rejects NULLs on the right side; FULL OUTER to LEFT/RIGHT/INNER; '
             'filters on COALESCE of equal outer-join keys; mark joins turned into semi joins; filters pushed '
             'into the left side of semi/anti/single joins. Depends on: E08.14. '
             'Tests: test/optimizer/pushdown/issue_16863.test, test/optimizer/pushdown/issue_17042.test, '
             'test/optimizer/pushdown/pushdown_filter_on_coalesced_equal_outer_join_keys.test, '
             'test/optimizer/pushdown/issue_18653.test_slow, test/optimizer/pushdown_semi_anti_join.test, '
             'test/optimizer/joins/pushdown_semi_anti.test, test/optimizer/joins/delim_left_join_pushdown.test, '
             'test/optimizer/joins/filter_on_subquery_with_aggregate.test, test/sql/join/pushdown, '
             'test/sql/optimizer/plan/test_anti_join_empty_child.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.16', 'Filter pushdown through aggregates, set operations, windows and UNNEST', F, 'p1',
             'Upstream: src/optimizer/pushdown/pushdown_aggregate.cpp, src/optimizer/pushdown/pushdown_set_operation.cpp, '
             'src/optimizer/pushdown/pushdown_window.cpp, src/optimizer/pushdown/pushdown_unnest.cpp. '
             'Loup: source/optimizer/pushdown/. '
             'Only filters on columns that are groups in every grouping set pass an aggregate; set operations '
             'duplicate the filter into each child with re-bound columns (EXCEPT/INTERSECT only to the left where '
             'needed); window filters on PARTITION BY columns common to all window expressions; UNNEST filters '
             'that do not reference the unnested column. Depends on: E08.14. '
             'Tests: test/optimizer/pushdown_set_op.test, test/optimizer/pushdown/pushdown_window_partition_filter.test, '
             'test/optimizer/pushdown/pushdown_unnest_into_cte.test, test/optimizer/pushdown/test_pushdown_cte_group_by_all.test, '
             'test/sql/setops/setops_pushdown.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/pushdown/window_partition_pushdown.benchmark runs within 2x of the reference.'),
            ('E08.17', 'Filter pullup', F, 'p1',
             'Upstream: src/optimizer/filter_pullup.cpp, src/optimizer/pullup/pullup_both_side.cpp, '
             'src/optimizer/pullup/pullup_filter.cpp, src/optimizer/pullup/pullup_from_left.cpp, '
             'src/optimizer/pullup/pullup_projection.cpp, src/optimizer/pullup/pullup_set_operation.cpp. '
             'Loup: source/optimizer/filter_pullup.loup, source/optimizer/pullup/. '
             'Pull filters up through projections (re-bound), inner joins and cross products, the left side of '
             'other joins, and INTERSECT/EXCEPT, so pushdown can then place them on both sides. '
             'Depends on: E08.14. '
             'Tests: test/optimizer/pullup_filters.test. '
             'Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.18', 'IN-clause rewriter and regex range filter', F, 'p2',
             'Upstream: src/optimizer/in_clause_rewriter.cpp, src/optimizer/regex_range_filter.cpp. '
             'Loup: source/optimizer/in_clause_rewriter.loup, source/optimizer/regex_range_filter.loup. '
             'Large constant IN lists become a mark join against a ColumnDataCollection (threshold and types as '
             'upstream, single-element IN to equality); regexp_full_match with a known prefix range adds '
             'BETWEEN range_min AND range_max filters, which needs RE2 PossibleMatchRange (max length 1000) from '
             'E28. Depends on: E08.14, E28. '
             'Tests: test/sql/optimizer/test_in_rewrite_rule.test, test/optimizer/reported_bugs/in_vs_where.test, '
             'test/optimizer/joins/delim_join_with_in_has_correct_results.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/filter/in_conversion.benchmark runs within 2x of the reference.'),
            ('E08.19', 'Join filter pushdown (runtime min/max and bloom filters)', F, 'p1',
             'Upstream: src/optimizer/join_filter_pushdown_optimizer.cpp. '
             'Loup: source/optimizer/join_filter_pushdown_optimizer.loup. '
             'For inner, semi and right joins (not mark, single, left, outer or anti), reorder the conditions as '
             'the physical join will, trace each equality or range key on the probe side back to scans '
             '(through projections, filters, TopN, DISTINCT, UNNEST, set operations, other joins and '
             'aggregate groups; integral up/down casts allowed) and attach dynamic filter sets there; set up '
             'the min/max aggregates over build keys, also when no scan is reachable but a single integral '
             'equality allows a perfect hash join; no min/max under collations. Runs last. '
             'Depends on: E07.43, E08.14, E11. '
             'Tests: test/optimizer/pushdown/join_filter_pushdown.test, test/optimizer/pushdown/join_filter_pushdown_cast.test, '
             'test/optimizer/pushdown/issue_18202.test, test/optimizer/joins/test_tpcds_pushdown.test, '
             'test/sql/collate/nop_collation_join_filter_pushdown.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/pushdown/join_filter_varchar_pushdown.benchmark and '
             'benchmark/micro/optimizer/unnest_join_filter_pushdown.benchmark run within 2x of the reference.'),
        ]},
        {"key": 'E08.s4', "title": 'Columns, aggregates and compressed materialization', "items": [
            ('E08.20', 'Remove unused columns and nested-field projection pushdown', F, 'p1',
             'Upstream: src/optimizer/remove_unused_columns.cpp. '
             'Loup: source/optimizer/remove_unused_columns.loup. '
             'Remove unreferenced projections, aggregates, window expressions and scan columns (keeping one '
             'column for COUNT(*)), prune materialized CTE columns across all readers, keep set-operation '
             'columns aligned (not for DISTINCT setops), and push struct_extract and variant_extract paths into '
             'scans as column index paths. Depends on: E08.3. '
             'Tests: test/optimizer/unused_columns/cte_unused_columns.test, '
             'test/optimizer/unused_columns/deliver_child_columns.test, '
             'test/optimizer/unused_columns/distinct_on_projection_pushdown.test, test/optimizer/remove_unused_filter_column.test, '
             'test/optimizer/column_binding_error.test, test/sql/optimizer/plan/plan_struct_projection_pushdown.test, '
             'test/sql/optimizer/plan/test_unused_column_after_join.test, test/sql/optimizer/test_rollup_column_pruning.test, '
             'test/sql/setops/union_all_projection_pushdown.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.21', 'Column lifetime analysis and column binding replacer', F, 'p1',
             'Upstream: src/optimizer/column_lifetime_analyzer.cpp, src/optimizer/column_binding_replacer.cpp. '
             'Loup: source/optimizer/column_lifetime_analyzer.loup, source/optimizer/column_binding_replacer.loup. '
             'Projection maps on joins, filters and orders so columns die as early as possible, without adding '
             'projections that are not needed; runs twice. Depends on: E08.20. '
             'Tests: test/optimizer/column_lifetime_analyzer/must_visit_operator_expressions_first.test, '
             'test/optimizer/column_lifetime_analyzer/no_unnecessary_projections.test, '
             'test/optimizer/column_lifetime_analyzer/summary_column_lifetime.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.22', 'Compressed materialization pass', F, 'p2',
             'Upstream: src/optimizer/compressed_materialization.cpp, '
             'src/optimizer/compressed_materialization/compress_aggregate.cpp, '
             'src/optimizer/compressed_materialization/compress_comparison_join.cpp, '
             'src/optimizer/compressed_materialization/compress_distinct.cpp, '
             'src/optimizer/compressed_materialization/compress_order.cpp. '
             'Loup: source/optimizer/compressed_materialization.loup, source/optimizer/compressed_materialization/. '
             'Run from inside statistics propagation: wrap integer and short-string columns that are materialized '
             'by aggregates, joins, DISTINCT and ORDER BY in compress/decompress projections chosen from the '
             'column statistics (min/max range, max string length). Depends on: E08.26, E08.23. '
             'Tests: test/optimizer/compressed_materialization.test_slow. '
             'Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.23', 'Compressed materialization functions', F, 'p2',
             'Upstream: src/function/scalar/compressed_materialization/compress_integral.cpp, '
             'src/function/scalar/compressed_materialization/compress_string.cpp, '
             'src/function/scalar/compressed_materialization_utils.cpp. '
             'Loup: source/function/scalar/compressed_materialization/. '
             'The internal __internal_compress_integral_* / __internal_decompress_* and string functions for '
             'every source/target width (the list in src/function/scalar/compressed_materialization/functions.json '
             'is generated like the other function lists, E00), with statistics callbacks, and the '
             '"Compressed materialization functions are for internal use only!" binder error. '
             'Depends on: E18. '
             'Tests: test/optimizer/compressed_materialization.test_slow. '
             'Done when: unit tests round-trip every width and the binder error matches.'),
            ('E08.24', 'CSE, common aggregates, duplicate groups and SUM rewriter', F, 'p2',
             'Upstream: src/optimizer/cse_optimizer.cpp, src/optimizer/common_aggregate_optimizer.cpp, '
             'src/optimizer/remove_duplicate_groups.cpp, src/optimizer/sum_rewriter.cpp. '
             'Loup: source/optimizer/. '
             'Common subexpressions in projections and filters moved into a projection below (not volatile or '
             'throwing ones), identical aggregates merged, duplicate GROUP BY columns removed, and '
             'SUM(x + C) rewritten to SUM(x) + C * COUNT(x). Depends on: E08.5. '
             'Tests: test/sql/optimizer/expression/test_cse.test, test/sql/optimizer/expression/test_common_aggregate.test, '
             'test/sql/optimizer/test_duplicate_groups_optimizer.test, test/optimizer/test_sum_rewrite.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
        ]},
        {"key": 'E08.s5', "title": 'Statistics propagation', "items": [
            ('E08.25', 'Statistics propagator and expression statistics', F, 'p1',
             'Upstream: src/optimizer/statistics_propagator.cpp, src/optimizer/statistics/expression/propagate_aggregate.cpp, '
             'src/optimizer/statistics/expression/propagate_between.cpp, src/optimizer/statistics/expression/propagate_case.cpp, '
             'src/optimizer/statistics/expression/propagate_cast.cpp, src/optimizer/statistics/expression/propagate_columnref.cpp, '
             'src/optimizer/statistics/expression/propagate_comparison.cpp, '
             'src/optimizer/statistics/expression/propagate_conjunction.cpp, '
             'src/optimizer/statistics/expression/propagate_constant.cpp, src/optimizer/statistics/expression/propagate_function.cpp, '
             'src/optimizer/statistics/expression/propagate_operator.cpp. '
             'Loup: source/optimizer/statistics_propagator.loup, source/optimizer/statistics/expression/. '
             'Propagate BaseStatistics bottom-up through every expression; prune comparisons and BETWEEN that '
             'statistics prove always true/false (but keep NULL semantics), cast statistics only for '
             'order-preserving casts, function statistics through the E18 callbacks; the per-binding statistics '
             'map handed to later passes. Depends on: E08.3, E14, E18. '
             'Tests: test/optimizer/statistics/statistics_between.test, test/optimizer/statistics/statistics_case.test, '
             'test/optimizer/statistics/statistics_coalesce.test, test/optimizer/statistics/statistics_is_null.test, '
             'test/optimizer/statistics/statistics_null_comparison.test, test/optimizer/statistics/statistics_numeric.test, '
             'test/optimizer/statistics/statistics_struct.test, test/optimizer/statistics/statistics_try_cast.test, '
             'test/optimizer/statistics/statistics_varchar.test, test/optimizer/stats_non_numeric_cast.test, '
             'test/optimizer/test_try_cast_decimal.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.26', 'Operator statistics: scans, filters, projections, LIMIT, ORDER, cross products', F, 'p1',
             'Upstream: src/optimizer/statistics/operator/propagate_get.cpp, src/optimizer/statistics/operator/propagate_filter.cpp, '
             'src/optimizer/statistics/operator/propagate_projection.cpp, src/optimizer/statistics/operator/propagate_limit.cpp, '
             'src/optimizer/statistics/operator/propagate_order.cpp, src/optimizer/statistics/operator/propagate_cross_product.cpp. '
             'Loup: source/optimizer/statistics/operator/. '
             'Scan statistics from table storage (E14) narrowed by table filters, filters that update column '
             'min/max/null statistics (multi-column comparisons too) and are removed when always true, '
             'filters replaced by an empty result when always false; row-count estimates. '
             'Depends on: E08.25, E07.s8. '
             'Tests: test/optimizer/statistics/statistics_filter.test_slow, '
             'test/optimizer/statistics/statistics_filter_multicolumn.test, test/optimizer/zonemaps.test, '
             'test/sql/filter/test_zonemap.test_slow, test/sql/filter/test_zonemap_segment.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.27', 'Operator statistics: aggregates, joins, set operations, windows', F, 'p1',
             'Upstream: src/optimizer/statistics/operator/propagate_aggregate.cpp, '
             'src/optimizer/statistics/operator/propagate_join.cpp, '
             'src/optimizer/statistics/operator/propagate_set_operation.cpp, '
             'src/optimizer/statistics/operator/propagate_window.cpp. '
             'Loup: source/optimizer/statistics/operator/. '
             'Aggregates answered from row-group statistics at plan time (COUNT(*), MIN, MAX when no deletes and '
             'no filters), join conditions pruned or proven empty by statistics, join-side statistics merged '
             'with nulls for outer joins, set-operation statistics merged, window statistics. '
             'Depends on: E08.26. '
             'Tests: test/optimizer/statistics/statistics_aggregate.test, test/optimizer/statistics/statistics_join.test, '
             'test/optimizer/statistics/statistics_join_multicolumn.test, test/optimizer/statistics/statistics_join_null.test, '
             'test/optimizer/statistics/statistics_setop.test, test/optimizer/eager_aggregate_execution.test, '
             'test/optimizer/eager_aggregate_execution_parquet.test, test/optimizer/issue_23294.test, '
             'test/optimizer/perfect_ht.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
        ]},
        {"key": 'E08.s6', "title": 'Join order optimization and cardinality estimation', "items": [
            ('E08.28', 'Join order optimizer entry and relation extraction', F, 'p1',
             'Upstream: src/optimizer/join_order/join_order_optimizer.cpp, src/optimizer/join_order/relation_manager.cpp. '
             'Loup: source/optimizer/join_order/. '
             'Collect reorderable relations through inner joins, cross products, filters and projections; '
             'treat aggregates, windows, non-inner joins, set operations and LIMIT as single relations '
             'optimized by a child optimizer; materialized-CTE and delim-scan statistics; which relations may '
             'take part in cross products (not the right side of semi/anti joins); edge extraction from filters. '
             'Depends on: E08.3. '
             'Tests: test/optimizer/joins/order_optimizer_bindings.test, test/optimizer/joins/asof_join_adds_rows.test, '
             'test/optimizer/joins/issues/internal_6248.test, test/optimizer/joins/join_bug.test, '
             'test/optimizer/joins/lateral_cross_join.test, test/optimizer/joins/no_cross_product_reordering.test, '
             'test/optimizer/joins/many_joins_and_one_non_reorderable_join.test_slow. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.29', 'Query graph, hyperedges and plan reconstruction', F, 'p1',
             'Upstream: src/optimizer/join_order/query_graph.cpp, src/optimizer/join_order/query_graph_manager.cpp, '
             'src/optimizer/join_order/join_relation_set.cpp, src/optimizer/join_order/join_node.cpp. '
             'Loup: source/optimizer/join_order/. '
             'JoinRelationSet interning (sorted relation ids, one object per set), the neighbor tree of '
             'hyperedges, filter infos with left/right sets, and rebuilding the logical plan from the chosen '
             'join tree (comparison joins with conditions, remaining filters pushed, semi/anti/left joins kept '
             'with their sides). Depends on: E08.28, E08.2. '
             'Tests: test/optimizer/join_reorder_optimizer.test, test/optimizer/joins/test_logical_get_with_unnest.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.30', 'DPhyp plan enumeration, greedy fallback and cost model', F, 'p1',
             'Upstream: src/optimizer/join_order/plan_enumerator.cpp, src/optimizer/join_order/cost_model.cpp. '
             'Loup: source/optimizer/join_order/. '
             'EmitCSG/EnumerateCmpRecursive as in "Dynamic Programming Strikes Back", the 10000-pair budget '
             'before switching to greedy operator ordering, the approximate solver above the relation-count '
             'threshold, cross products generated when the graph is disconnected (force_no_cross_product '
             'error), and cost = cardinality + children cost. Ties are decided by enumeration order, so '
             'neighbor iteration must follow E08.2. Depends on: E08.29, E08.31. '
             'Tests: test/optimizer/joins/tpcds_nofail.test, test/optimizer/joins/update_nodes_in_full_path.test_slow, '
             'test/optimizer/joins/updating_the_join_node_hash_map_has_no_errors.test_slow, '
             'test/optimizer/joins/joins_with_correlated_subqueries.test. '
             'Done when: the named tests pass, a unit test counts the same emitted pairs as upstream on chain, '
             'star and clique graphs, and benchmark/micro/join/many_inner_joins.benchmark planning time is within '
             '2x of the reference.'),
            ('E08.31', 'Cardinality estimation and relation statistics', F, 'p1',
             'Upstream: src/optimizer/join_order/cardinality_estimator.cpp, '
             'src/optimizer/join_order/relation_statistics_helper.cpp. '
             'Loup: source/optimizer/join_order/. '
             'Relation statistics from scans (HyperLogLog distinct counts where present, table filter '
             'selectivity guesses), projections, aggregates, windows, empty results and delim scans; equivalence '
             'sets of join columns; numerator/denominator estimation over hyperedges in doubles, rounded exactly '
             'as upstream; the estimates printed as "~N rows" in EXPLAIN. Depends on: E08.28, E14, E19. '
             'Tests: test/optimizer/estimated_cardinalities_are_in_logical_plan.test, '
             'test/optimizer/estimated_cardinalities_through_struct_extract.test, '
             'test/optimizer/joins/better_ce_estimates_for_bad_join_conditions.test, '
             'test/optimizer/joins/test_issue_5265.test_slow, test/optimizer/joins/get_cardinality_from_limit.test_slow, '
             'test/optimizer/joins/delim_join_dont_explode.test_slow, test/optimizer/joins/join_on_doubles.test, '
             'test/optimizer/joins/join_on_floats.test, test/optimizer/join_parquet_with_base.test_slow. '
             'Done when: the named tests pass and every "~N rows" estimate in the E08.4 corpus equals the reference.'),
            ('E08.32', 'Join plan-cost parity on the JOB and TPC-H plan-cost suites', T, 'p1',
             'Loup: tests/compat/plan_cost/. '
             'Port the measure of scripts/plan_cost_runner.py: load benchmark/imdb_plan_cost/init and '
             'benchmark/tpch_plan_cost/init, profile each query (PRAGMA enable_profiling=json) and sum the '
             'intermediate cardinalities of non-mark hash joins (total, build side, probe side). '
             'Depends on: E08.31, E08.30, E26. '
             'Done when: all 113 JOB and 22 TPC-H queries give exactly the reference totals, and the optimized '
             'plans of TPC-H SF1 and TPC-DS SF1 are byte-identical in the E08.4 harness.'),
        ]},
        {"key": 'E08.s7', "title": 'Plan-shape optimizations', "items": [
            ('E08.33', 'Deliminator', F, 'p1',
             'Upstream: src/optimizer/deliminator.cpp. '
             'Loup: source/optimizer/deliminator.loup. '
             'Remove delim gets that join on exactly the duplicate-eliminated columns, turning delim joins into '
             'ordinary joins, including the inequality-join case and joins below cross products on the right '
             'side; candidates are visited in a sorted order (E08.2). Depends on: E08.3, E07.31. '
             'Tests: test/optimizer/deliminator.test, test/optimizer/joins/test_delim_join_with_cross_product_in_rhs.test, '
             'test/optimizer/joins/no_duplicate_elimination_join.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/join/delim_join_no_blowup.benchmark runs within 2x of the reference.'),
            ('E08.34', 'UNNEST rewriter', F, 'p2',
             'Upstream: src/optimizer/unnest_rewriter.cpp. '
             'Loup: source/optimizer/unnest_rewriter.loup. '
             'Rewrite a delim join over UNNEST of a correlated list (lateral unnest) into a projection with the '
             'UNNEST moved up, re-binding the delim columns. Depends on: E08.33. '
             'Tests: test/optimizer/unnest_rewriter.test_slow, test/optimizer/unnest_rewriter_issue_14542.test, '
             'test/optimizer/joins/cross_join_and_unnest_dont_work.test, test/sql/subquery/lateral/lateral_unnest.test_slow. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.35', 'Join elimination and build/probe side selection', F, 'p1',
             'Upstream: src/optimizer/join_elimination.cpp, src/optimizer/build_probe_side_optimizer.cpp. '
             'Loup: source/optimizer/join_elimination.loup, source/optimizer/build_probe_side_optimizer.loup. '
             'Drop LEFT joins whose right side is unique on the join key (DISTINCT or GROUP BY) and unused above; '
             'choose the build side from estimated cardinality times row width (GetBuildSize), prefer the side '
             'with fewer final projected columns on the probe side, flip join types accordingly (RIGHT to LEFT, '
             'semi/anti to right semi/anti), and honour prefer_range_joins and the disable setting. '
             'Depends on: E08.31, E08.21. '
             'Tests: test/optimizer/join_elimination.test, test/optimizer/joins/wide_build_skinny_probe.test, '
             'test/optimizer/prefer_final_projected_columns_on_probe_side.test, '
             'test/sql/optimizer/plan/test_disable_build_side_probe_side.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/join/skinny_probe_wide_build.benchmark runs within 2x of the reference.'),
            ('E08.36', 'Empty-result pullup, LIMIT pushdown and sampling pushdown', F, 'p1',
             'Upstream: src/optimizer/empty_result_pullup.cpp, src/optimizer/limit_pushdown.cpp, '
             'src/optimizer/sampling_pushdown.cpp. '
             'Loup: source/optimizer/. '
             'Empty results propagate up through joins by type (not through the right of LEFT/ANTI, EXCEPT keeps '
             'its operator), LIMIT moved below projections, system/reservoir samples pushed into scans that '
             'support sampling. Depends on: E08.3. '
             'Tests: test/optimizer/limit_pushdown.test, test/optimizer/sampling_pushdown.test, '
             'test/optimizer/sampling_pushdown.test_slow, test/optimizer/pushdown/filters_on_limit_optimizer.test, '
             'test/sql/optimizer/plan/test_except_empty_rhs.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.37', 'TopN optimizer and row-group pruner', F, 'p1',
             'Upstream: src/optimizer/topn_optimizer.cpp, src/optimizer/row_group_pruner.cpp. '
             'Loup: source/optimizer/topn_optimizer.loup, source/optimizer/row_group_pruner.loup. '
             'ORDER BY + LIMIT to TopN (limits up to the upstream threshold, offsets folded, through projections), '
             'TopN boundary values pushed into scans as dynamic filters, and row groups reordered or skipped by '
             'their min/max statistics for ORDER BY ... LIMIT (NULLS FIRST/LAST edge cases). '
             'Depends on: E08.3, E07.43, E13. '
             'Tests: test/optimizer/topn/topn_optimizer.test, test/optimizer/topn/complex_top_n.test, test/sql/topn (21). '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/optimizer/topn_optimization.benchmark and topn_large_optimization.benchmark run '
             'within 2x of the reference.'),
            ('E08.38', 'Top-N window elimination', F, 'p2',
             'Upstream: src/optimizer/topn_window_elimination.cpp. '
             'Loup: source/optimizer/topn_window_elimination.loup. '
             'Filters on row_number() <= N over a partition become arg_min/arg_max(_n) or min/max(_n) aggregates '
             'with UNNEST of structs, with a late-materialization variant joining back on rowid, fallbacks when N '
             'reaches the aggregate limit, set operations and CTE references above, mixed partition types, and '
             'nullability checks (NotNullExpressionAnalyzer, E07.6). Depends on: E08.27, E08.39. '
             'Tests: test/optimizer/topn_window_elimination.test_slow, test/optimizer/topn_window_elimination_parquet.test_slow, '
             'test/optimizer/issue_20928.test, test/optimizer/issue_21011.test, '
             'test/optimizer/issue_topn_window_elimination_cte_mixed_partition_types.test, '
             'test/sql/optimizer/topn_window_elimination_max_n.test, test/sql/optimizer/topn_window_elimination_multiplicity.test, '
             'test/sql/optimizer/topn_window_set_elimination.test. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/optimizer/topn_window_elimination.benchmark runs within 2x of the reference.'),
            ('E08.39', 'Late materialization', F, 'p2',
             'Upstream: src/optimizer/late_materialization.cpp, src/optimizer/late_materialization_helper.cpp. '
             'Loup: source/optimizer/late_materialization.loup. '
             'For TopN, LIMIT and sample over a scan with row ids, scan only the ordering columns, then join back '
             'on rowid for the rest (late_materialization_max_rows; large limits only without '
             'preserve_insertion_order), re-indexing the copied scan. Depends on: E08.37, E07.7. '
             'Tests: test/sql/topn/top_n_materialization.test. '
             'Done when: the test passes and its EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.40', 'Window self-join', F, 'p2',
             'Upstream: src/optimizer/window_self_join.cpp. '
             'Loup: source/optimizer/window_self_join.loup. '
             'Constant-frame windowed aggregates over a partition rewritten into an aggregate joined back to the '
             'input on the partition keys. Depends on: E08.3, E07.7. '
             'Tests: test/sql/optimizer/test_window_self_join.test, test/sql/optimizer/window_self_join_optimizer_csv.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.41', 'CTE inlining and CTE filter pusher', F, 'p1',
             'Upstream: src/optimizer/cte_inlining.cpp, src/optimizer/cte_filter_pusher.cpp. '
             'Loup: source/optimizer/cte_inlining.loup, source/optimizer/cte_filter_pusher.loup. '
             'Inline CTEs referenced once, or not explicitly MATERIALIZED and cheap (not ending in an aggregate '
             'or DISTINCT, no volatile functions), copying the plan with fresh indexes for multiple references; '
             'push the OR of all readers\' filters into a materialized CTE definition. Depends on: E08.14, E07.7. '
             'Tests: test/optimizer/cte_inlining.test, test/sql/optimizer/plan/test_filter_pushdown_materialized_cte.test, '
             'test/sql/cte/materialized/cte_filter_pusher.test, '
             'test/sql/cte/materialized/automatic_cte_materialization.test_slow, benchmark/micro/cte/materialized_cte.benchmark. '
             'Done when: the named tests pass, their EXPLAIN output is equal in the E08.4 harness, and '
             'benchmark/micro/cte/ runs within 2x of the reference.'),
            ('E08.42', 'Common subplan optimizer', F, 'p2',
             'Upstream: src/optimizer/common_subplan_optimizer.cpp. '
             'Loup: source/optimizer/common_subplan_optimizer.loup. '
             'Find identical subplans (operator signatures and hashes, ignoring table indexes), turn them into '
             'materialized CTEs with CTE refs that keep the original projected shape, ordered by the upstream '
             'sort of subplan infos (E08.2). Depends on: E08.41, E07.7. '
             'Tests: test/optimizer/common_subplan.test_slow, test/optimizer/issue_25819.test, '
             'test/sql/optimizer/test_common_subplan_cte_binding_order.test, test/sql/setops/union_shared_scan.test. '
             'Done when: the named tests pass and their EXPLAIN output is equal in the E08.4 harness.'),
            ('E08.43', 'Expression heuristics: filter and conjunction reordering', F, 'p2',
             'Upstream: src/optimizer/expression_heuristics.cpp. '
             'Loup: source/optimizer/expression_heuristics.loup. '
             'Cost per expression class and per function name, conjunction children and filter expressions '
             'sorted by cost (no reordering when any can throw), ties broken as libstdc++ std::sort does (E08.2). '
             'Depends on: E08.5, E08.2. '
             'Tests: test/optimizer/expression_rewriter/functions_that_error_are_not_reordered.test, '
             'test/sql/filter/test_illegal_filters.test. '
             'Done when: the named tests pass and filter order in EXPLAIN is equal in the E08.4 harness.'),
        ]},
        {"key": 'E08.s8', "title": 'Unit tests, suite sweeps, performance and leaks', "items": [
            ('E08.44', 'Optimizer unit tests', T, 'p1',
             'Loup: tests/unit/optimizer/. '
             'Where sqllogictest cannot reach: matcher binding order, FilterCombiner on synthetic inputs, '
             'JoinRelationSetManager interning, DPhyp pair counts, cardinality estimator numerics compared with '
             'values recorded from the reference build, container-order and sort-order emulation (E08.2), and a '
             'column-binding verification run after every pass, plus the two upstream C++ tests '
             '(test/optimizer/filter_pushdown_alias.cpp: pushdown keeps the scan column name in BoundColumnRef aliases; '
             'test/optimizer/union_alls.cpp: 500 chained UNION ALLs plan without failing) rewritten in Loup. '
             'Depends on: E08.s2. '
             'Done when: tools/test.sh runs them green under loup test and natively.'),
            ('E08.45', 'Sweep: test/optimizer passes unchanged', T, 'p1',
             'Tests: test/optimizer. '
             'Done when: all 143 sqllogictest files under test/optimizer (filter_pushdown_alias.cpp and '
             'union_alls.cpp are C++ tests ported as Loup unit tests in E08.44) pass unchanged under the Loup '
             'runner, including under test/configs/enable_verification.json with the upstream skip list.'),
            ('E08.46', 'Sweep: test/sql/optimizer, test/sql/topn and test/sql/explain pass unchanged', T, 'p1',
             'Tests: test/sql/optimizer (40), test/sql/topn (21), test/sql/explain (6). '
             'Done when: all 67 files pass unchanged under the Loup runner.'),
            ('E08.47', 'Performance: optimizer time and plan quality against the reference', T, 'p2',
             'Loup: tests/compat/perf/. '
             'Optimizer phase time (profiling metrics per pass) on the 99 TPC-DS, 22 TPC-H and 113 JOB queries, '
             'benchmark/micro/optimizer/, benchmark/micro/join/join_order_optimizer_should_respect_limit.benchmark, '
             'benchmark/micro/join/prefer_right_deep_join_trees.benchmark and benchmark/micro/pushdown/. '
             'Depends on: E35, E26. '
             'Done when: total optimizer time is within 2x of the reference and the benchmarks named here run '
             'within 2x of the reference.'),
            ('E08.48', 'Leak check: repeated optimization', T, 'p2',
             'Loup: tests/compat/leak/. '
             'Optimize the TPC-DS and JOB queries 10,000 times each (EXPLAIN and PREPARE/EXECUTE) under '
             'tools/leakcheck (E35); the plan-rewriting passes that drop or copy subtrees (CTE inlining, common '
             'subplans, deliminator, late materialization) are the likely leaks. Depends on: E35. '
             'Done when: resident memory is flat after warm-up and leakcheck reports no growth.'),
        ]},
    ],
}
