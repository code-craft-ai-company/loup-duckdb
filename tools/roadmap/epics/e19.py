"""E19 Aggregate functions (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E19', "title": 'E19 Aggregate functions',
    "start": '2027-07-05', "end": '2027-12-17',
    "segments": [
        {"key": 'E19.s1', "title": 'Aggregate framework', "items": [
            ('E19.1', 'Loup design: aggregate states, callbacks and state memory', T, 'p1',
             'Upstream: src/include/duckdb/function/aggregate_function.hpp. Loup: docs/design/aggregates.md. '
             "How AggregateFunction's callbacks (state_size, initialize, update, simple_update, combine, "
             'finalize, destructor, window, window_init, serialize, bind, statistics) and the C++ template '
             'helpers (UnaryAggregate<STATE, INPUT, RESULT, OP>, BinaryAggregate, and the AggregateExecutor that '
             'E04 ports) become Loup code; states are '
             "fixed-size byte blocks inside E10's hash-table rows, so a state that owns memory (strings, lists, "
             'quantile buffers, hash maps) needs an explicit destructor and the arena of AggregateInputData; '
             'IGNORE_NULLS vs special null handling, ORDER_DEPENDENT and DISTINCT_DEPENDENT flags; combine '
             'order across threads (which decides floating-point results). Depends on: E04, E10, E18.1. Done '
             'when: reviewed, and count, sum and string_agg are written on it and pass.'),
            ('E19.2', 'Aggregate function objects, state helpers and ORDER BY aggregates', F, 'p1',
             'Upstream: src/function/aggregate_function.cpp, src/include/duckdb/function/aggregate_state.hpp, '
             'src/include/duckdb/function/aggregate/distributive_function_utils.hpp, '
             'src/include/duckdb/function/aggregate/sort_key_helpers.hpp. Loup: '
             'source/function/aggregate_function.loup. AggregateFunction and its state helpers, sort-key based '
             'generic states, and the sorted-aggregate wrapper that buffers arguments, sorts per group and '
             'replays them into the inner aggregate for agg(x ORDER BY y), also in windows; collated ORDER BY. '
             'Depends on: E10, E12, E19.1. Tests: test/sql/aggregate/aggregates/test_order_by_aggregate.test, '
             'test/sql/aggregate/aggregates/test_ordered_aggregates.test, '
             'test/sql/aggregate/aggregates/test_first_last_any_ordered.test, '
             'test/sql/collate/collate_ordered_aggregate.test. Done when: those pass unchanged and '
             'benchmark/micro/aggregate/sorted_last.benchmark and ordered_first.benchmark are within 2x of the '
             'reference.'),
            ('E19.3', 'Aggregate state export: EXPORT_STATE, finalize and combine', F, 'p2',
             'Upstream: src/function/scalar/system/aggregate_export.cpp. Loup: '
             'source/function/scalar/system/aggregate_export.loup. AGGREGATE_STATE<name(args)> types, '
             'EXPORT_STATE in the binder, the finalize() and combine() scalar functions, and the state-to-BLOB '
             'cast; exported state bytes equal the reference for fixed-size states. Depends on: E07, E19.2. '
             'Tests: test/sql/aggregate/aggregates/test_state_export.test. Done when: that file passes '
             'unchanged.'),
        ]},
        {"key": 'E19.s2', "title": 'Distributive aggregates', "items": [
            ('E19.4', 'count, count_star, first, last and any_value', F, 'p1',
             'Upstream: src/function/aggregate/distributive/count.cpp, '
             'src/function/aggregate/distributive/first_last_any.cpp. Loup: source/function/aggregate/distributive/. '
             'count(*) and count(x) with the statistics shortcut (a count over a NOT NULL column with no filter), '
             'count on every type; first/arbitrary, last and any_value (any_value skips NULLs, first does not) '
             'for fixed-size, string and nested types, keeping non-inlined strings alive. Depends on: E19.1. '
             'Tests: test/sql/aggregate/aggregates/test_count.test, test/sql/aggregate/aggregates/test_count_star.test, '
             'test/sql/aggregate/aggregates/test_count_all_types.test, test/sql/aggregate/aggregates/test_any_value.test, '
             'test/sql/aggregate/aggregates/test_any_value_noninlined.test, test/sql/aggregate/aggregates/test_last.test, '
             'test/sql/aggregate/aggregates/test_last_noninlined.test, test/sql/aggregate/aggregates/test_first_noninlined.test, '
             'test/sql/aggregate/aggregates/first_test_all_types.test_slow, '
             'test/sql/aggregate/aggregates/first_memory_usage.test_slow. Done when: those pass unchanged.'),
            ('E19.5', 'min, max and min/max(x, n)', F, 'p1',
             'Upstream: src/function/aggregate/distributive/minmax.cpp, '
             'src/include/duckdb/function/aggregate/minmax_n_helpers.hpp. Loup: '
             'source/function/aggregate/distributive/minmax.loup. min and max over numeric types, strings, '
             'and nested types through sort keys; collation-aware min/max; min(x, n)/max(x, n) returning '
             'ordered lists with the heap helpers and the "n value must be > 0" family of errors; statistics '
             'propagation. Depends on: E04, E19.2. Tests: test/sql/aggregate/aggregates/test_minmax.test, '
             'test/sql/aggregate/aggregates/test_minmax_14145.test, test/sql/aggregate/aggregates/max_n_all_types_grouped.test, '
             'test/sql/function/list/aggregates/min.test, test/sql/function/list/aggregates/max.test, '
             'test/sql/function/list/aggregates/minmax_nested.test, '
             'test/sql/function/list/aggregates/minmax_all_types.test_slow. Done when: those pass unchanged.'),
            ('E19.6', 'arg_min and arg_max family', F, 'p1',
             'Upstream: extension/core_functions/aggregate/distributive/arg_min_max.cpp. Loup: '
             'source/extension/core_functions/aggregate/distributive/arg_min_max.loup. arg_min/argmin/min_by, '
             'arg_max/argmax/max_by, arg_min_null/arg_max_null (NULL arguments compete), '
             'arg_min_nulls_last/arg_max_nulls_last, and the n-variants returning lists; every argument/by type '
             'pair incl. DECIMAL, strings and nested types via sort keys; tie-breaking identical to upstream '
             '(first seen in each thread, then combine order). Depends on: E19.5. Tests: '
             'test/sql/aggregate/aggregates/test_arg_min_max.test, test/sql/aggregate/aggregates/test_arg_min_max_null.test, '
             'test/sql/aggregate/aggregates/arg_min_max_n.test, test/sql/aggregate/aggregates/arg_min_max_n_tpch.test, '
             'test/sql/aggregate/aggregates/arg_min_max_nulls_last.test, '
             'test/sql/aggregate/aggregates/arg_min_max_all_types.test_slow, '
             'test/sql/aggregate/aggregates/arg_min_max_n_all_types.test_slow, '
             'test/sql/aggregate/aggregates/arg_min_max_nulls_last_all_types.test_slow, '
             'test/sql/aggregate/aggregates/test_arg_min_max_nested.test_slow, '
             'test/sql/aggregate/aggregates/test_arg_min_max_null_nested.test_slow, '
             'test/sql/aggregate/aggregates/test_arg_min_max_strings.test_slow, '
             'test/sql/aggregate/aggregates/test_arg_min_max_null_strings.test_slow. Done when: those pass '
             'unchanged.'),
            ('E19.7', 'sum, kahan_sum, count_if, sum_no_overflow and product', F, 'p1',
             'Upstream: extension/core_functions/aggregate/distributive/sum.cpp, '
             'extension/core_functions/include/core_functions/aggregate/sum_helpers.hpp, '
             'extension/core_functions/aggregate/distributive/product.cpp. Loup: '
             'source/extension/core_functions/aggregate/distributive/. sum over BOOLEAN, integers (into '
             'HUGEINT, with the statistics-driven int64 fast path), DECIMAL (width 38), DOUBLE (plain '
             'addition in upstream order) and BIGNUM; kahan_sum/fsum/sumkahan with Kahan-Babuska compensation; '
             'count_if/countif; sum_no_overflow (internal, binder error otherwise); product. Floating results '
             "must be the reference's bits for a fixed thread count. Depends on: E03, E19.1. Tests: "
             'test/sql/aggregate/aggregates/test_sum.test, test/sql/aggregate/aggregates/test_kahan_sum.test, '
             'test/sql/aggregate/aggregates/test_product.test, test/sql/function/list/aggregates/sum.test, '
             'test/sql/function/list/aggregates/sum_bool.test, test/sql/function/list/aggregates/sum_no_overflow.test, '
             'test/sql/function/list/aggregates/product.test, test/sql/function/list/aggregates/hugeint.test, '
             'test/sql/function/list/aggregates/uhugeint.test. Done when: those pass unchanged.'),
            ('E19.8', 'bool_and/bool_or, bit_and/bit_or/bit_xor and bitstring_agg', F, 'p2',
             'Upstream: extension/core_functions/aggregate/distributive/bool.cpp, '
             'extension/core_functions/aggregate/distributive/bitagg.cpp, '
             'extension/core_functions/aggregate/distributive/bitstring_agg.cpp. Loup: '
             'source/extension/core_functions/aggregate/distributive/. bool_and, bool_or, bit_and, bit_or, '
             'bit_xor on every integer width and BIT, bitstring_agg with min/max taken from statistics or '
             'arguments, and its range errors. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/test_bool.test, '
             'test/sql/aggregate/aggregates/test_bit_and.test, test/sql/aggregate/aggregates/test_bit_or.test, '
             'test/sql/aggregate/aggregates/test_bit_xor.test, test/sql/aggregate/aggregates/test_bitstring_agg.test, '
             'test/sql/aggregate/aggregates/bitstring_agg_empty.test, test/sql/function/list/aggregates/bool_and_or.test, '
             'test/sql/function/list/aggregates/bit_and.test, test/sql/function/list/aggregates/bit_or.test, '
             'test/sql/function/list/aggregates/bit_xor.test. Done when: those pass unchanged and '
             'benchmark/micro/aggregate/bitwise_aggregate.benchmark and bitstring_aggregate.benchmark are within '
             '2x of the reference.'),
            ('E19.9', 'list/array_agg and string_agg', F, 'p1',
             'Upstream: extension/core_functions/aggregate/nested/list.cpp, '
             'extension/core_functions/aggregate/distributive/string_agg.cpp. Loup: '
             'source/extension/core_functions/aggregate/nested/list.loup, '
             'source/extension/core_functions/aggregate/distributive/string_agg.loup. list/array_agg as a '
             'linked list of segments in the arena (any child type, NULLs kept), string_agg/group_concat/'
             'listagg with a constant separator (default comma), both order-dependent with ORDER BY. Depends '
             'on: E19.2. Tests: test/sql/aggregate/aggregates/test_string_agg.test, '
             'test/sql/aggregate/aggregates/test_string_agg_big.test, '
             'test/sql/aggregate/aggregates/test_string_agg_many_groups.test_slow, '
             'test/sql/aggregate/aggregates/string_agg_union.test, test/sql/aggregate/aggregates/test_aggr_string.test, '
             'test/sql/aggregate/aggregates/test_list_aggregate.test_slow, '
             'test/sql/aggregate/aggregates/test_list_aggregate_function.test_slow, '
             'test/sql/function/list/aggregates/string_agg.test. Done when: those pass unchanged and '
             'benchmark/micro/string/string_agg*.benchmark are within 2x of the reference.'),
        ]},
        {"key": 'E19.s3', "title": 'Algebraic and statistical aggregates', "items": [
            ('E19.10', 'avg and favg', F, 'p1',
             'Upstream: extension/core_functions/aggregate/algebraic/avg.cpp. Loup: '
             'source/extension/core_functions/aggregate/algebraic/avg.loup. avg/mean over integers (HUGEINT '
             'sum, the division that rounds as upstream), DECIMAL (scale kept, rounding of the last digit), '
             'INTERVAL, TIMESTAMP-free types, DOUBLE; favg with Kahan summation. Depends on: E19.7. Tests: '
             'test/sql/aggregate/aggregates/test_avg.test, test/sql/aggregate/aggregates/test_bigint_avg.test, '
             'test/sql/aggregate/aggregates/test_kahan_avg.test, test/sql/aggregate/aggregates/test_weighted_avg.test, '
             'test/sql/function/list/aggregates/avg.test, test/sql/function/list/aggregates/bigints_sum_avg.test. '
             'Done when: those pass unchanged.'),
            ('E19.11', 'Variance, standard deviation, sem, covariance and correlation', F, 'p1',
             'Upstream: extension/core_functions/aggregate/algebraic/stddev.cpp, '
             'extension/core_functions/aggregate/algebraic/covar.cpp, extension/core_functions/aggregate/algebraic/corr.cpp, '
             'extension/core_functions/include/core_functions/aggregate/algebraic/stddev.hpp, '
             'extension/core_functions/include/core_functions/aggregate/algebraic/covar.hpp, '
             'extension/core_functions/include/core_functions/aggregate/algebraic/corr.hpp. Loup: '
             'source/extension/core_functions/aggregate/algebraic/. var_pop, var_samp/variance, stddev_pop, '
             'stddev_samp/stddev, sem, covar_pop, covar_samp, corr: the Welford update and the pairwise combine '
             'formula exactly as upstream (bit-identical doubles), NULL for too few rows, and the "out of range" '
             'errors for non-finite results. Depends on: E18.24, E19.1. Tests: '
             'test/sql/aggregate/aggregates/test_stddev.test, test/sql/aggregate/aggregates/test_sem.test, '
             'test/sql/aggregate/aggregates/test_covar.test, test/sql/aggregate/aggregates/test_corr.test, '
             'test/sql/function/list/aggregates/var_stddev.test, test/sql/function/list/aggregates/sem.test. Done '
             'when: those pass unchanged.'),
            ('E19.12', 'skewness, kurtosis and kurtosis_pop', F, 'p2',
             'Upstream: extension/core_functions/aggregate/distributive/skew.cpp, '
             'extension/core_functions/aggregate/distributive/kurtosis.cpp. Loup: '
             'source/extension/core_functions/aggregate/distributive/. Power-sum states and the sample and '
             'population formulas, NULL below the minimum row counts, the out-of-range errors. Depends on: '
             'E18.24, E19.1. Tests: test/sql/aggregate/aggregates/test_skewness.test, '
             'test/sql/aggregate/aggregates/test_kurtosis.test, test/sql/function/list/aggregates/skewness.test, '
             'test/sql/function/list/aggregates/kurtosis.test. Done when: those pass unchanged.'),
            ('E19.13', 'Regression aggregates', F, 'p2',
             'Upstream: extension/core_functions/aggregate/regression/regr_avg.cpp, '
             'extension/core_functions/aggregate/regression/regr_count.cpp, '
             'extension/core_functions/aggregate/regression/regr_intercept.cpp, '
             'extension/core_functions/aggregate/regression/regr_r2.cpp, '
             'extension/core_functions/aggregate/regression/regr_slope.cpp, '
             'extension/core_functions/aggregate/regression/regr_sxx_syy.cpp, '
             'extension/core_functions/aggregate/regression/regr_sxy.cpp, '
             'extension/core_functions/include/core_functions/aggregate/regression/regr_count.hpp, '
             'extension/core_functions/include/core_functions/aggregate/regression/regr_slope.hpp. Loup: '
             'source/extension/core_functions/aggregate/regression/. regr_avgx, regr_avgy, regr_count, '
             'regr_intercept, regr_r2, regr_slope, regr_sxx, regr_syy, regr_sxy on (y, x) pairs where both are '
             'non-NULL, built on the covariance and variance states of E19.11. Depends on: E19.11. Tests: '
             'test/sql/aggregate/aggregates/test_regression.test. Done when: that file passes unchanged.'),
        ]},
        {"key": 'E19.s4', "title": 'Holistic and approximate aggregates', "items": [
            ('E19.14', 'quantile_disc, quantile_cont and median', F, 'p1',
             'Upstream: extension/core_functions/aggregate/holistic/quantile.cpp, '
             'extension/core_functions/include/core_functions/aggregate/quantile_helpers.hpp, '
             'extension/core_functions/include/core_functions/aggregate/quantile_state.hpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/quantile.loup. quantile/quantile_disc, '
             'quantile_cont, median over numeric, DECIMAL, temporal and (for quantile_disc) any orderable type; '
             'scalar and list-of-quantiles forms, negative quantiles meaning descending, the interpolation '
             'arithmetic of quantile_cont per type (lerp on doubles, DECIMAL and temporal rules), and the bind '
             'errors ("QUANTILE can only take parameters in the range [-1, 1]"). Depends on: E19.1. Tests: '
             'test/sql/aggregate/quantile_fun.test, test/sql/aggregate/aggregates/test_quantile_cont.test, '
             'test/sql/aggregate/aggregates/test_quantile_cont_list.test, '
             'test/sql/aggregate/aggregates/test_quantile_disc.test, '
             'test/sql/aggregate/aggregates/test_quantile_disc_list.test, test/sql/aggregate/aggregates/test_median.test, '
             'test/sql/aggregate/aggregates/quantile_test_all_types.test_slow, '
             'test/sql/function/list/aggregates/median.test. Done when: those pass unchanged and '
             'benchmark/micro/aggregate/quantile/quantile.benchmark and quantile_many.benchmark are within 2x of '
             'the reference.'),
            ('E19.15', 'Windowed quantile, median, MAD and mode', F, 'p1',
             'Upstream: extension/core_functions/include/core_functions/aggregate/quantile_sort_tree.hpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/quantile_sort_tree.loup. The window callbacks '
             'of quantile, median, mad and mode: the merge-sort-tree index over the partition, the skip-list '
             'path for small frames (skip list from E12), frame-change incremental updates, and EXCLUDE clauses. '
             'Depends on: E12, E19.14, E19.16, E19.17. Tests: test/sql/window/test_quantile_window.test, '
             'test/sql/window/test_quantile_window.test_slow, '
             'test/sql/window/test_mode_window.test, test/sql/window/test_mad_window.test. Done when: those pass '
             'unchanged.'),
            ('E19.16', 'mode and entropy', F, 'p1',
             'Upstream: extension/core_functions/aggregate/holistic/mode.cpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/mode.loup. mode over every type (hash map of '
             'value to count and first-occurrence row, ties won by the first occurrence as upstream), mode '
             'with ORDER BY, entropy (log2-based, bit-identical). Depends on: E18.24, E19.1. Tests: '
             'test/sql/aggregate/aggregates/test_mode.test, test/sql/aggregate/aggregates/test_entropy.test, '
             'test/sql/aggregate/aggregates/mode_test_all_types.test_slow, test/sql/aggregate/aggregates/mode_tpch.test_slow, '
             'test/sql/function/list/aggregates/mode.test, test/sql/function/list/aggregates/entropy.test. Done '
             'when: those pass unchanged.'),
            ('E19.17', 'mad (median absolute deviation)', F, 'p2',
             'Upstream: extension/core_functions/aggregate/holistic/mad.cpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/mad.loup. mad over numeric, DECIMAL, DATE, '
             'TIMESTAMP and TIME (interval results for temporal input), using the quantile state and the '
             'median-of-deviations interpolation of upstream. Depends on: E19.14. Tests: '
             'test/sql/aggregate/aggregates/test_mad.test, test/sql/function/list/aggregates/mad.test. Done when: '
             'those pass unchanged.'),
            ('E19.18', 'approx_quantile (replaces third_party/tdigest)', F, 'p2',
             'Upstream: extension/core_functions/aggregate/holistic/approximate_quantile.cpp, third_party/tdigest/. '
             'Loup: source/extension/core_functions/aggregate/holistic/approximate_quantile.loup, '
             'source/lib/tdigest/. The header-only t-digest (666 lines) rewritten in Loup with the same '
             'compression parameter, centroid merge order and interpolation, so results equal the reference for '
             'a fixed input order; scalar and list forms; state serialization. Depends on: E19.1. Tests: '
             'test/sql/aggregate/aggregates/test_approx_quantile.test. Done when: that file passes unchanged and '
             'benchmark/micro/aggregate/quantile/quantile_approx.benchmark is within 2x of the reference.'),
            ('E19.19', 'reservoir_quantile', F, 'p2',
             'Upstream: extension/core_functions/aggregate/holistic/reservoir_quantile.cpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/reservoir_quantile.loup. Reservoir sampling '
             'with the sample-size argument (default 8192) and the E02 random engine, so results after setseed '
             'match the reference; scalar and list forms and the bind errors. Depends on: E02, E19.14. Tests: '
             'test/sql/aggregate/aggregates/test_approx_quantile.test. Done when: the reservoir_quantile cases '
             'pass unchanged and benchmark/micro/aggregate/quantile/quantile_sampling.benchmark is within 2x of '
             'the reference.'),
            ('E19.20', 'approx_count_distinct (HyperLogLog)', F, 'p2',
             'Upstream: extension/core_functions/aggregate/distributive/approx_count.cpp, third_party/hyperloglog/. '
             'Loup: source/extension/core_functions/aggregate/distributive/approx_count.loup. On the HyperLogLog '
             "of src/common/types (E14, whose persisted statistics also need the legacy third_party/hyperloglog "
             'format; that library is ported once, in source/lib/hyperloglog, by whichever of E14 and this item '
             'lands first). Ertl estimator, hash of every type through the E02 hash, merge on combine. Depends '
             'on: E02, E14. Tests: test/sql/aggregate/aggregates/test_approximate_distinct_count.test, '
             'test/sql/function/list/aggregates/approx_count_distinct.test. Done when: those pass unchanged with '
             'estimates identical to the reference.'),
            ('E19.21', 'approx_top_k', F, 'p2',
             'Upstream: extension/core_functions/aggregate/holistic/approx_top_k.cpp. Loup: '
             'source/extension/core_functions/aggregate/holistic/approx_top_k.loup. Space-saving counters with '
             'the k-dependent capacity, string and generic (sort key) values, combine with equal k only, '
             'results in upstream order. Depends on: E19.1. Tests: test/sql/aggregate/aggregates/approx_top_k.test, '
             'test/sql/aggregate/aggregates/approx_top_k_big.test_slow. Done when: those pass unchanged.'),
        ]},
        {"key": 'E19.s5', "title": 'Histograms', "items": [
            ('E19.22', 'histogram', F, 'p1',
             'Upstream: extension/core_functions/aggregate/nested/histogram.cpp, '
             'extension/core_functions/include/core_functions/aggregate/histogram_helpers.hpp. Loup: '
             'source/extension/core_functions/aggregate/nested/histogram.loup. histogram(x) returning a MAP '
             'from value to count ordered by value (ordered map for fixed-size types, string and sort-key '
             'variants for others); also used by approx_top_k. Depends on: E19.1. Tests: '
             'test/sql/aggregate/aggregates/test_histogram.test, test/sql/aggregate/aggregates/test_histogram_3529.test, '
             'test/sql/aggregate/aggregates/histogram_test_all_types.test_slow, '
             'test/sql/aggregate/aggregates/histogram_tpch.test_slow, test/sql/function/list/aggregates/histogram.test, '
             'test/sql/function/list/aggregates/histogram_decimal.test. Done when: those pass unchanged.'),
            ('E19.23', 'Binned histogram, histogram_exact and is_histogram_other_bin', F, 'p2',
             'Upstream: extension/core_functions/aggregate/nested/binned_histogram.cpp. Loup: '
             'source/extension/core_functions/aggregate/nested/binned_histogram.loup. histogram(x, bins) with '
             'the other bin, histogram_exact, is_histogram_other_bin, and the histogram table macro (E06) '
             'built on equi_width_bins (E18). Depends on: E18.s8, E19.22. Tests: '
             'test/sql/aggregate/aggregates/test_binned_histogram.test, test/sql/aggregate/aggregates/histogram_exact.test, '
             'test/sql/aggregate/aggregates/histogram_table_function.test. Done when: those pass unchanged.'),
        ]},
        {"key": 'E19.s6', "title": 'Tests, sweep and performance', "items": [
            ('E19.24', 'Unit tests for aggregate states', T, 'p2',
             'Loup: tests/unit/function/aggregate/. What SQL does not reach directly: for every aggregate, '
             'update-then-combine in several splits equals a single update (exactly for integer and DECIMAL '
             'states, bit-identical for the fixed combine orders of floating states), state destructors run '
             'once, serialize/deserialize round trips for states that are persisted or shipped (approx_quantile, '
             'HLL, list), and the minmax-n heap on adversarial inputs. Depends on: E19.1. Done when: `loup test '
             'tests/unit/function/aggregate` passes in CI.'),
            ('E19.25', 'Aggregate function suite sweep', T, 'p1',
             'Tests: test/sql/aggregate/aggregates, '
             'test/sql/aggregate/quantile_fun.test, test/sql/function/list/aggregates. Done when: '
             'test/sql/aggregate/aggregates (91 files), test/sql/aggregate/quantile_fun.test and '
             'test/sql/function/list/aggregates (36, with E18.48) pass unchanged; the rest of test/sql/aggregate '
             '(grouping, DISTINCT, spilling) is swept by E10.'),
            ('E19.26', 'Aggregate performance against the reference', T, 'p2',
             'Run benchmark/micro/aggregate/*.benchmark, benchmark/micro/aggregate/quantile and the h2oai '
             'group-by queries (benchmark/h2oai) with tools/bench (E35). Depends on: E10, E35. Done when: each is '
             'within 2x of the reference DuckDB v1.5.6 build on the same machine and thread count, and the '
             'slowest five are profiled with the findings filed.'),
            ('E19.27', 'Native leak check over aggregates with owned state memory', T, 'p2',
             'Run test/sql/aggregate and test/sql/function/list/aggregates natively under tools/leakcheck (E35), '
             'with emphasis on string_agg, list, histogram, mode, quantile, mad, approx_top_k and arg_min/max(n) '
             'over many groups, aborted queries and spilled hash tables. Depends on: E35. Done when: zero leaks '
             'are reported, and test/sql/aggregate/aggregates/test_string_agg_many_groups.test_slow in a loop of '
             '100 keeps resident memory flat.'),
        ]},
    ],
}
