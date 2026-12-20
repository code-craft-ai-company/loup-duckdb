"""E07 Binder and logical planner (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E07', "title": 'E07 Binder and logical planner',
    "start": '2027-03-15', "end": '2027-09-24',
    "segments": [
        {"key": 'E07.s1', "title": 'Loup design, planner entry, binder core and bindings', "items": [
            ('E07.1', 'Design: bound expression and logical operator trees in Loup', T, 'p1',
             'Upstream: src/include/duckdb/planner/expression.hpp, src/include/duckdb/planner/logical_operator.hpp, '
             'src/include/duckdb/planner/logical_operator_visitor.hpp, '
             'src/include/duckdb/planner/expression_iterator.hpp. '
             'Loup: source/planner/expression.loup, source/planner/logical_operator.loup. '
             'Decide how the C++ class trees (Expression with ExpressionClass/ExpressionType and Cast<T>, '
             'LogicalOperator with virtual ResolveTypes/GetColumnBindings/ParamsToString) become Loup classes, and '
             'how unique_ptr trees are rewritten in place: upstream replaces a child through a '
             'unique_ptr<Expression>& slot (VisitReplace, EnumerateChildren), while Loup lists are values that must '
             'be stored back and natively a downcast of a field is a borrow that dies when the field is overwritten. '
             'Also Copy() (deep copy), Equals and Hash (used by CSE and expression maps, so Hash must equal upstream '
             'where iteration order depends on it), and reference<>/optional_ptr pointers into trees. '
             'Depends on: E02, E03. '
             'Done when: a design note in specs/ is accepted and a prototype (BoundColumnRef, BoundFunction, '
             'LogicalFilter, LogicalProjection with a replace-in-place visitor) passes unit tests in '
             'tests/unit/planner/ both under loup test and natively.'),
            ('E07.2', 'Design: binder object graph, container order and recursion limits', T, 'p1',
             'Upstream: src/include/duckdb/planner/binder.hpp, src/include/duckdb/planner/bind_context.hpp, '
             'src/include/duckdb/planner/table_binding.hpp. '
             'Loup: source/planner/binder.loup. '
             'Binders form a parent chain (shared_ptr<Binder>, child binders per subquery, CTE bind states shared '
             'between binders, correlated columns moved up the chain); map that onto Loup ownership without cycles. '
             'List every place the binder iterates an unordered or case-insensitive container whose order is '
             'user-visible (BindContext using_columns, star expansion selected_set, TableBinding name_map, '
             'candidate lists in errors) and reproduce the libstdc++ order there (the reference is a Linux '
             'libstdc++ build). Deep recursion: Binder::IncreaseDepth and ExpressionBinder::StackCheck raise '
             '"Max expression depth limit of %lld exceeded. Use \"SET max_expression_depth TO x\" to increase '
             'the maximum expression depth." at the same depth as upstream, and the Loup stack must not overflow '
             'first. Depends on: E02, E06. '
             'Tests: test/sql/parser/expression_depth_limit.test, test/sql/parser/giant_query.test_slow. '
             'Done when: the design note is accepted and both tests pass.'),
            ('E07.3', 'Planner entry and Binder core', F, 'p1',
             'Upstream: src/planner/planner.cpp, src/planner/binder.cpp, src/include/duckdb/planner/bound_statement.hpp, '
             'src/include/duckdb/planner/bound_tokens.hpp, src/include/duckdb/planner/logical_tokens.hpp, '
             'src/include/duckdb/planner/extension_callback.hpp, src/include/duckdb/planner/planner_extension.hpp. '
             'Loup: source/planner/planner.loup, source/planner/binder.loup. '
             'Planner::CreatePlan (binding phase timing for the profiler, PARAMETER_NOT_RESOLVED gives one '
             '"unknown" column, operator-extension fallback, CheckTreeDepth, DecorrelateIndependent), '
             'PrepareSQLStatement, statement properties (read/modified databases, requires valid transaction, '
             'return type, always_require_rebind), Binder::Bind dispatch per statement/node/tableref, table index '
             'generation, bound views, replacement-scan registry and BindReturning. '
             'Depends on: E05, E06, E07.1, E07.2. '
             'Tests: test/sql/binder/separate_schema_tables.test, test/sql/binder/table_view_alias.test. '
             'Done when: SELECT over tables and views plans with the same names, types and statement properties as '
             'the reference.'),
            ('E07.4', 'BindContext, bindings and column lookup', F, 'p1',
             'Upstream: src/planner/bind_context.cpp, src/planner/table_binding.cpp, src/planner/binding_alias.cpp, '
             'src/include/duckdb/planner/column_binding.hpp, src/include/duckdb/planner/column_binding_map.hpp. '
             'Loup: source/planner/bind_context.loup, source/planner/table_binding.loup. '
             'Table, entry, dummy (macro/lambda) and CTE bindings; catalog.schema.table aliases; USING column sets; '
             'positional references (#1); generated-column expansion; virtual columns (rowid); ambiguity and '
             'not-found errors with "Candidate bindings" and did-you-mean suggestions, which must match upstream '
             'text and order. Depends on: E07.3. '
             'Tests: test/sql/binder/test_case_insensitive_binding.test, test/sql/binder/missing_column_error.test, '
             'test/sql/binder/alias_qualification_errors.test, test/sql/catalog/case_insensitive_binder.test, '
             'test/sql/catalog/did_you_mean.test, test/sql/select/test_schema_reference.test. '
             'Done when: the named tests pass unchanged.'),
        ]},
        {"key": 'E07.s2', "title": 'Bound expressions and logical operators', "items": [
            ('E07.5', 'Bound expressions: base, references, operators, expression iterator', F, 'p1',
             'Upstream: src/planner/expression.cpp, src/planner/expression_iterator.cpp, '
             'src/planner/expression/bound_between_expression.cpp, src/planner/expression/bound_case_expression.cpp, '
             'src/planner/expression/bound_columnref_expression.cpp, '
             'src/planner/expression/bound_comparison_expression.cpp, '
             'src/planner/expression/bound_conjunction_expression.cpp, '
             'src/planner/expression/bound_constant_expression.cpp, '
             'src/planner/expression/bound_expanded_expression.cpp, src/planner/expression/bound_expression.cpp, '
             'src/planner/expression/bound_operator_expression.cpp, '
             'src/planner/expression/bound_parameter_expression.cpp, '
             'src/planner/expression/bound_reference_expression.cpp, '
             'src/planner/expression/bound_subquery_expression.cpp, src/planner/expression/bound_unnest_expression.cpp, '
             'src/include/duckdb/planner/expression/bound_default_expression.hpp, '
             'src/include/duckdb/planner/expression/bound_parameter_data.hpp, '
             'src/include/duckdb/planner/expression/list.hpp. '
             'Loup: source/planner/expression/. '
             'Each class with ToString (the text EXPLAIN prints, e.g. "(a + 1)", "#0", "CAST(...)"), Equals, Hash, '
             'Copy, IsFoldable/IsVolatile/CanThrow/IsScalar, and the generated (de)serializers from E02; '
             'ExpressionIterator child enumeration and replacement for every class. '
             'Depends on: E07.1, E02. '
             'Tests: test/sql/explain/test_explain.test. '
             'Done when: unit tests in tests/unit/planner/ show ToString, Hash and Equals equal to recorded upstream '
             'values for every class, and Copy is Equals to the original.'),
            ('E07.6', 'Bound expressions: functions, aggregates, windows, casts, lambdas, nullability', F, 'p1',
             'Upstream: src/planner/expression/bound_function_expression.cpp, '
             'src/planner/expression/bound_aggregate_expression.cpp, '
             'src/planner/expression/bound_window_expression.cpp, src/planner/expression/bound_cast_expression.cpp, '
             'src/planner/expression/bound_lambda_expression.cpp, '
             'src/planner/expression/bound_lambdaref_expression.cpp, src/planner/expression_nullability.cpp. '
             'Loup: source/planner/expression/. '
             'Function and aggregate expressions carry bind data and must (de)serialize through the function '
             'serializer; BoundCastExpression::AddCastToType decides when a cast is elided, when TRY_CAST is kept and '
             'how parameters get their type; window frames (ROWS/RANGE/GROUPS, EXCLUDE, ORDER BY arguments) print '
             'and compare exactly; NotNullExpressionAnalyzer (used by top-N window elimination). '
             'Depends on: E07.5, E18. '
             'Tests: test/sql/explain/test_explain.test. '
             'Done when: unit tests in tests/unit/planner/ pass and EXPLAIN text for function, cast and window '
             'expressions equals the reference on the E08 parity corpus.'),
            ('E07.7', 'LogicalOperator base, visitor and deep copy', F, 'p1',
             'Upstream: src/planner/logical_operator.cpp, src/planner/logical_operator_visitor.cpp, '
             'src/planner/logical_operator_deep_copy.cpp. '
             'Loup: source/planner/logical_operator.loup, source/planner/logical_operator_visitor.loup. '
             'Column bindings and projection maps (MapBindings/MapTypes), ResolveOperatorTypes, estimated cardinality '
             'printed as "~N rows", ParamsToString for EXPLAIN, the visitor (VisitOperatorExpressions per operator '
             'type, VisitReplace for each bound expression class) and the deep copy that assigns fresh table '
             'indexes (used by the common-subplan and CTE optimizers). '
             'Depends on: E07.1, E07.5. '
             'Tests: test/sql/explain/test_explain.test. '
             'Done when: unit tests in tests/unit/planner/ cover visitor replacement and deep copy, and logical '
             'EXPLAIN of the explain tests matches the reference.'),
            ('E07.8', 'Logical operators: scans, joins, aggregates, ordering, set operations, CTEs', F, 'p1',
             'Upstream: src/planner/operator/logical_get.cpp, src/planner/operator/logical_aggregate.cpp, '
             'src/planner/operator/logical_any_join.cpp, src/planner/operator/logical_column_data_get.cpp, '
             'src/planner/operator/logical_comparison_join.cpp, src/planner/operator/logical_cross_product.cpp, '
             'src/planner/operator/logical_cteref.cpp, src/planner/operator/logical_delim_get.cpp, '
             'src/planner/operator/logical_distinct.cpp, src/planner/operator/logical_dummy_scan.cpp, '
             'src/planner/operator/logical_empty_result.cpp, src/planner/operator/logical_expression_get.cpp, '
             'src/planner/operator/logical_filter.cpp, src/planner/operator/logical_join.cpp, '
             'src/planner/operator/logical_limit.cpp, src/planner/operator/logical_materialized_cte.cpp, '
             'src/planner/operator/logical_order.cpp, src/planner/operator/logical_positional_join.cpp, '
             'src/planner/operator/logical_projection.cpp, src/planner/operator/logical_recursive_cte.cpp, '
             'src/planner/operator/logical_sample.cpp, src/planner/operator/logical_set_operation.cpp, '
             'src/planner/operator/logical_top_n.cpp, src/planner/operator/logical_unconditional_join.cpp, '
             'src/planner/operator/logical_unnest.cpp, src/planner/operator/logical_window.cpp, '
             'src/include/duckdb/planner/operator/logical_cte.hpp, src/include/duckdb/planner/operator/list.hpp. '
             'Loup: source/planner/operator/. '
             'LogicalGet is the hard one: column_ids vs projection_ids, virtual columns, table filters, the '
             'hand-written (de)serialization that re-binds the table function, and ParamsToString "Table:", '
             '"Projections:", "Filters:". Set operations are n-ary (bound_children). Join conditions, '
             'mark index, duplicate-eliminated columns and delim flipping print exactly. '
             'Depends on: E07.7, E07.s8. '
             'Tests: test/sql/explain/test_explain_table_scan.test, test/sql/explain/test_explain.test. '
             'Done when: every operator here resolves types and bindings like upstream and logical EXPLAIN on the '
             'E08 parity corpus is byte-identical.'),
            ('E07.9', 'Logical operators: DML, DDL and utility', F, 'p1',
             'Upstream: src/planner/operator/logical_copy_database.cpp, src/planner/operator/logical_copy_to_file.cpp, '
             'src/planner/operator/logical_create.cpp, src/planner/operator/logical_create_index.cpp, '
             'src/planner/operator/logical_create_table.cpp, src/planner/operator/logical_delete.cpp, '
             'src/planner/operator/logical_export.cpp, src/planner/operator/logical_extension_operator.cpp, '
             'src/planner/operator/logical_insert.cpp, src/planner/operator/logical_merge_into.cpp, '
             'src/planner/operator/logical_pragma.cpp, src/planner/operator/logical_prepare.cpp, '
             'src/planner/operator/logical_reset.cpp, src/planner/operator/logical_set.cpp, '
             'src/planner/operator/logical_simple.cpp, src/planner/operator/logical_update.cpp, '
             'src/planner/operator/logical_vacuum.cpp, src/include/duckdb/planner/operator/logical_create_secret.hpp, '
             'src/include/duckdb/planner/operator/logical_execute.hpp, '
             'src/include/duckdb/planner/operator/logical_explain.hpp, '
             'src/include/duckdb/planner/operator_extension.hpp. '
             'Loup: source/planner/operator/. '
             'COPY TO keeps its bind data and file options through (de)serialization; LogicalUpdate binds the extra '
             'columns needed for index and constraint checks (BindExtraColumns); LogicalVacuum carries the column '
             'list for ANALYZE; the extension operator hook stays available for built-in extensions only (D7). '
             'Depends on: E07.7. '
             'Tests: test/sql/explain/explain_all_statements.test. '
             'Done when: EXPLAIN of every statement kind in explain_all_statements.test matches the reference.'),
            ('E07.10', 'Plan verification: serializer round trip and verification configs', T, 'p1',
             'Loup: source/planner/planner.loup. '
             'Planner::VerifyPlan serializes and deserializes every SELECT plan when verify_serializer is on '
             '(NOT_IMPLEMENTED is tolerated, other errors are not), with the generated serialize_logical_operator, '
             'serialize_expression and serialize_table_filter code from E02; LogicalOperator::Verify checks '
             'Copy/Equals/Hash consistency for every expression. Run the binder-owned suites under '
             'test/configs/enable_verification.json (which also runs the E35 statement verifiers). '
             'Depends on: E02, E07.8, E07.9, E35. '
             'Tests: test/sql/binder, test/sql/subquery, test/sql/cte, test/sql/setops, test/sql/pivot. '
             'Done when: those directories pass unchanged with verify_serializer on and under '
             'test/configs/enable_verification.json, with exactly the upstream skip list.'),
        ]},
        {"key": 'E07.s3', "title": 'Expression binding', "items": [
            ('E07.11', 'ExpressionBinder core and clause binders', F, 'p1',
             'Upstream: src/planner/expression_binder.cpp, src/planner/expression_binder/where_binder.cpp, '
             'src/planner/expression_binder/constant_binder.cpp, src/planner/expression_binder/check_binder.cpp, '
             'src/planner/expression_binder/alter_binder.cpp, src/planner/expression_binder/column_alias_binder.cpp, '
             'src/planner/expression_binder/insert_binder.cpp, src/planner/expression_binder/update_binder.cpp, '
             'src/planner/expression_binder/returning_binder.cpp, src/planner/expression_binder/relation_binder.cpp, '
             'src/planner/expression_binder/try_operator_binder.cpp, src/planner/expression_binder/index_binder.cpp. '
             'Loup: source/planner/expression_binder.loup, source/planner/expression_binder/. '
             'BindExpression dispatch, correlated-column fallback to parent binders (depth), error combination '
             '(CombineMissingColumns picks which error wins when several binders fail), NULL-type exchange to '
             'INTEGER for results, and the per-clause restrictions with their exact messages ("WHERE clause cannot '
             'contain aggregates!", "aggregate functions are not allowed in check constraints" and the rest). '
             'Depends on: E07.4, E07.5. '
             'Tests: test/sql/binder/alias_qualification_where.test, test/sql/binder/alias_where_side_effects.test, '
             'test/sql/binder/test_null_type_propagation.test, test/sql/binder/column_ref_as_alias.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.12', 'Column references, struct dot paths and SQL value functions', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_columnref_expression.cpp, '
             'src/planner/binder/expression/bind_positional_reference_expression.cpp. '
             'Loup: source/planner/binder/expression/bind_columnref_expression.loup. '
             'QualifyColumnName with many dots (catalog.schema.table.column.field... resolved against bindings, then '
             'struct_extract), implicit struct packing of a table alias (SELECT t FROM t), SQL value functions '
             '(current_date, current_timestamp, user and others) when no column matches, lambda parameter '
             'shadowing, and select-list alias references in WHERE/GROUP BY. '
             'Depends on: E07.11. '
             'Tests: test/sql/binder/test_implicit_struct_pack.test, test/sql/binder/test_alias.test, '
             'test/sql/select/test_multi_column_reference.test, test/sql/select/test_positional_reference.test, '
             'test/sql/parser/test_value_functions.test, test/sql/binder/test_postitional_ref_order_binding.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.13', 'Operators, comparisons, CASE, BETWEEN, casts, COLLATE, type expressions', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_between_expression.cpp, '
             'src/planner/binder/expression/bind_case_expression.cpp, '
             'src/planner/binder/expression/bind_cast_expression.cpp, '
             'src/planner/binder/expression/bind_collate_expression.cpp, '
             'src/planner/binder/expression/bind_comparison_expression.cpp, '
             'src/planner/binder/expression/bind_conjunction_expression.cpp, '
             'src/planner/binder/expression/bind_constant_expression.cpp, '
             'src/planner/binder/expression/bind_operator_expression.cpp, '
             'src/planner/binder/expression/bind_type_expression.cpp, src/planner/collation_binding.cpp. '
             'Loup: source/planner/binder/expression/, source/planner/collation_binding.loup. '
             'Comparison type resolution (BoundComparisonExpression::BindComparison: string literal vs number, '
             'integer literal types, decimal widths), collation propagation into comparisons and IN, COALESCE/IN '
             'operator typing, IS [NOT] DISTINCT FROM, GROUPING() and the collation callbacks (nocase, noaccent, '
             'ICU from E31). Depends on: E07.11, E18. '
             'Tests: test/sql/collate (24), test/sql/binder/integer_literal_binding.test, '
             'test/sql/binder/string_literal_binding.test, test/sql/binder/test_in_with_collate.test, '
             'test/sql/binder/similar_to.test, test/sql/binder/not_similar_to.test, test/sql/cast. '
             'Done when: the named binder tests and test/sql/collate pass unchanged (collations that need ICU '
             'once E31 is in).'),
            ('E07.14', 'Function call binding and overload resolution', F, 'p1',
             'Upstream: src/function/function_binder.cpp, src/planner/binder/expression/bind_function_expression.cpp. '
             'Loup: source/function/function_binder.loup, source/planner/binder/expression/bind_function_expression.loup. '
             'BindFunctionFromArguments picks the overload with the lowest total implicit-cast cost and reports '
             '"Could not choose a best candidate function" / "No function matches the given name and argument '
             'types" with the candidate list exactly as upstream; varargs, ANY, templated and NULL arguments; '
             'bind and bind_expression callbacks; function chaining (x.f()); schema-qualified functions; '
             'json arrow operators vs lambdas. Depends on: E07.11, E07.15, E18. '
             'Tests: test/sql/binder/function_chaining_19035.test, test/sql/binder/test_function_chaining_alias.test, '
             'test/sql/parser/function_chaining.test, test/sql/function/generic. '
             'Done when: the named tests pass unchanged and error text for failed overloads equals the reference.'),
            ('E07.15', 'Implicit cast cost rules', F, 'p1',
             'Upstream: src/function/cast_rules.cpp. '
             'Loup: source/function/cast_rules.loup. '
             'ImplicitCast cost tables per source/target type (numeric ladders, VARCHAR literal casts, '
             'DECIMAL width rules, nested types, ENUM, the old_implicit_casting setting); costs are SQL-visible '
             'through overload resolution and can_cast_implicitly. Depends on: E03. '
             'Tests: test/sql/function/generic/can_cast_implicitly.test, test/sql/binder/old_implicit_cast.test, '
             'test/sql/binder/old_implicit_cast_template.test. '
             'Done when: a unit test in tests/unit/planner/ compares the full source x target cost matrix with '
             'one dumped from the reference build, and the named tests pass.'),
            ('E07.16', 'SELECT-list, GROUP BY, HAVING and QUALIFY binders', F, 'p1',
             'Upstream: src/planner/expression_binder/base_select_binder.cpp, '
             'src/planner/expression_binder/select_binder.cpp, src/planner/expression_binder/select_bind_state.cpp, '
             'src/planner/expression_binder/projection_binder.cpp, src/planner/expression_binder/group_binder.cpp, '
             'src/planner/expression_binder/having_binder.cpp, src/planner/expression_binder/qualify_binder.cpp, '
             'src/planner/expression_binder/aggregate_binder.cpp. '
             'Loup: source/planner/expression_binder/. '
             'Group references by alias, by position and by expression; "column must appear in the GROUP BY '
             'clause or be used in an aggregate function"; HAVING without GROUP BY; QUALIFY over windows; aliases '
             'reused inside the same select list (incremental aliases). Depends on: E07.11. '
             'Tests: test/sql/binder/alias_qualification_group_by.test, test/sql/binder/alias_qualification_having.test, '
             'test/sql/binder/alias_qualification_qualify.test, test/sql/binder/alias_qualification_select_projection.test, '
             'test/sql/binder/group_by_incremental_alias.test, test/sql/binder/group_by_qualification.test, '
             'test/sql/binder/test_having_alias.test, test/sql/binder/test_select_clause_alias.test, '
             'test/sql/binder/column_value_alias_group.test, test/sql/binder/duplicate_alias.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.17', 'Aggregate and window expression binding', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_aggregate_expression.cpp, '
             'src/planner/binder/expression/bind_window_expression.cpp. '
             'Loup: source/planner/binder/expression/. '
             'Aggregates: DISTINCT, FILTER, ORDER BY arguments (dropped when the aggregate is order-insensitive or '
             'functionally dependent on the groups), percentile fractions negated for DESC, nested-aggregate and '
             'aggregate-in-WHERE errors. Windows: return type per window function, RANGE frame type checks, '
             'IGNORE NULLS, EXCLUDE, DISTINCT/ORDER BY arguments in windowed aggregates, window inside aggregate '
             'errors. Depends on: E07.16, E19, E12. '
             'Tests: test/sql/aggregate (with E19), test/sql/window (with E12). '
             'Done when: every binder error in test/sql/aggregate and test/sql/window matches upstream text.'),
            ('E07.18', 'Star expansion: *, COLUMNS(), EXCLUDE, REPLACE, RENAME, unpacked *COLUMNS', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_star_expression.cpp, '
             'src/planner/binder/expression/bind_unpacked_star_expression.cpp. '
             'Loup: source/planner/binder/expression/bind_star_expression.loup. '
             'COLUMNS with a regex (regexp_full_match semantics, \\1 renames through RE2 Extract), with a lambda, '
             'with a list; * SIMILAR TO; qualified t.*; struct.*; star in WHERE (BindWhereStarExpression); '
             'unpacked *COLUMNS inside function arguments. Depends on: E07.4, E28. '
             'Tests: test/sql/parser/test_columns.test, test/sql/parser/test_columns_lists.test, '
             'test/sql/parser/test_columns_order.test, test/sql/parser/test_columns_prepared.test, '
             'test/sql/parser/test_columns_unpacked.test, test/sql/parser/test_columns_where.test, '
             'test/sql/parser/columns_aliases.test, test/sql/parser/columns_issue9867.test, '
             'test/sql/parser/star_expression.test, test/optimizer/union_exclude.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.19', 'Macros and lambdas', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_macro_expression.cpp, '
             'src/planner/binder/query_node/bind_table_macro_node.cpp, src/planner/binder/expression/bind_lambda.cpp. '
             'Loup: source/planner/binder/expression/, source/planner/binder/query_node/bind_table_macro_node.loup. '
             'Macro expansion with default and named parameters, overloaded macros, recursion detection, table '
             'macros; lambda binding with captures and index parameter, both arrow syntax (deprecated, warns) and '
             'lambda x: syntax; DummyBinding for parameters. Depends on: E07.14, E06. '
             'Tests: test/sql/catalog/function, test/sql/function/list/lambdas, test/sql/subquery/lateral/lateral_join_macro.test. '
             'Done when: test/sql/catalog/function and test/sql/function/list/lambdas pass unchanged.'),
            ('E07.20', 'UNNEST binding', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_unnest_expression.cpp. '
             'Loup: source/planner/binder/expression/bind_unnest_expression.loup. '
             'UNNEST and unlist in the select list with recursive := true and max_depth, struct unnesting into '
             'columns, nested UNNEST levels, "UNNEST not supported here" errors, and the interaction with '
             'aggregates (unnest of an aggregate result). Depends on: E07.16. '
             'Tests: test/sql/types/struct/unnest_struct.test, test/sql/types/struct/unnest_column_names.test, '
             'test/sql/types/nested/unnest_range_plan.test, test/sql/subquery/scalar/test_unnest_subquery.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.21', 'Parameters and prepared statements', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_parameter_expression.cpp, '
             'src/planner/binder/statement/bind_prepare.cpp, src/planner/binder/statement/bind_execute.cpp, '
             'src/planner/bound_parameter_map.cpp. '
             'Loup: source/planner/bound_parameter_map.loup, source/planner/binder/statement/. '
             'Positional ($1, ?) and named ($name) parameters, type inference from context and its failure '
             '(PARAMETER_NOT_RESOLVED), rebind when a parameter type changes, EXECUTE with fewer/more values '
             'errors, PREPARE of every statement kind. Depends on: E07.3, E24. '
             'Tests: test/sql/prepared (36). '
             'Done when: test/sql/prepared passes unchanged.'),
        ]},
        {"key": 'E07.s4', "title": 'Table references', "items": [
            ('E07.22', 'Base tables, views, replacement scans and AT clause', F, 'p1',
             'Upstream: src/planner/binder/tableref/bind_basetableref.cpp, src/planner/binder/tableref/bind_subqueryref.cpp, '
             'src/planner/binder/tableref/bind_emptytableref.cpp, src/planner/binder/tableref/bind_bound_table_ref.cpp, '
             'src/planner/binder/tableref/bind_column_data_ref.cpp, src/planner/binder/tableref/bind_delimgetref.cpp, '
             'src/include/duckdb/planner/tableref/bound_at_clause.hpp, src/include/duckdb/planner/tableref/list.hpp. '
             'Loup: source/planner/binder/tableref/. '
             'Catalog lookup through the search path, CTE names shadowing tables, views bound in their own binder '
             'with recursion detection and column aliases, replacement scans (a file path as a table name becomes '
             'read_csv/read_parquet/read_json; extension autoload is a no-op for static extensions, D7), '
             '"Table with name x does not exist!" with suggestions, AT (VERSION/TIMESTAMP) clause. '
             'Depends on: E07.4, E06. '
             'Tests: test/sql/catalog/view, test/sql/binder/order_by_view.test, test/sql/select/test_select_qualified_view.test, '
             'test/sql/parser/table_at_clause.test, test/sql/cte/cte_with_replacement_scan.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.23', 'Table functions, named parameters and table in-out functions', F, 'p1',
             'Upstream: src/planner/binder/tableref/bind_table_function.cpp, '
             'src/planner/binder/tableref/bind_named_parameters.cpp, '
             'src/planner/expression_binder/table_function_binder.cpp. '
             'Loup: source/planner/binder/tableref/bind_table_function.loup. '
             'Literal parameters folded to constants, named parameters type-checked ("Invalid named parameter"), '
             'table-parameter functions taking a subquery, in-out functions, return names deduplicated, '
             'table macros reached through a function call, column aliases on the result. '
             'Depends on: E07.22, E20. '
             'Tests: test/sql/table_function (with E20). '
             'Done when: binder errors in test/sql/table_function match upstream and the directory passes once E20 '
             'provides the functions.'),
            ('E07.24', 'VALUES lists, SHOW, DESCRIBE and SUMMARIZE', F, 'p1',
             'Upstream: src/planner/binder/tableref/bind_expressionlistref.cpp, src/planner/binder/tableref/bind_showref.cpp, '
             'src/planner/binder/statement/bind_summarize.cpp. '
             'Loup: source/planner/binder/tableref/, source/planner/binder/statement/bind_summarize.loup. '
             'VALUES type unification across rows (MaxLogicalType per column; the "VALUES lists must all be the same length" '
             'check is in the E05 transformer), DESCRIBE/SHOW of a query or table with its fixed column set, SUMMARIZE rewritten into an '
             'aggregate query over UNNEST (approx_unique, avg, std, q25/q50/q75, null_percentage). '
             'Depends on: E07.22. '
             'Tests: test/sql/show_select (10), test/sql/cte/cte_describe.test, test/sql/parser/values_list_without_brackets.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.25', 'Joins: USING, NATURAL, LATERAL, POSITIONAL, ASOF, SEMI/ANTI and join planning', F, 'p1',
             'Upstream: src/planner/binder/tableref/bind_joinref.cpp, src/planner/binder/tableref/plan_joinref.cpp, '
             'src/planner/expression_binder/lateral_binder.cpp, src/include/duckdb/planner/tableref/bound_joinref.hpp. '
             'Loup: source/planner/binder/tableref/. '
             'USING/NATURAL column sets with the primary binding per join type (COALESCE for FULL), duplicate '
             'USING columns, lateral detection, CreateJoin splitting conditions into comparison/any joins, pushing '
             'single-side filters into children, ON TRUE/FALSE elimination, ASOF needing one inequality, '
             'correlated conditions. Depends on: E07.4, E07.8. '
             'Tests: test/sql/join/natural, test/sql/join/positional, test/sql/join/semianti, '
             'test/sql/binder/test_alias_map_in_subquery.test, test/sql/catalog/case_insensitive_using.test, '
             'test/optimizer/using_optimizer.test, test/sql/parser/join_alias.test. '
             'Done when: the named tests pass unchanged (execution of the joins is E11).'),
            ('E07.26', 'PIVOT and UNPIVOT', F, 'p1',
             'Upstream: src/planner/binder/tableref/bind_pivot.cpp, src/planner/operator/logical_pivot.cpp, '
             'src/include/duckdb/planner/tableref/bound_pivotref.hpp. '
             'Loup: source/planner/binder/tableref/bind_pivot.loup. '
             'PIVOT through filtered aggregates below pivot_filter_threshold and through list aggregates plus '
             'LogicalPivot above it, pivot_limit ("Pivot column limit of %llu exceeded"), ENUM-driven IN lists, '
             'multiple pivots, column naming rules (value_aggregate), UNPIVOT with INCLUDE NULLS, multiple value '
             'columns, COLUMNS(*) in the unpivot list. Depends on: E07.27, E05. '
             'Tests: test/sql/pivot (35), benchmark/pivot/unpivot_struct_input.benchmark. '
             'Done when: test/sql/pivot passes unchanged.'),
        ]},
        {"key": 'E07.s5', "title": 'Query nodes', "items": [
            ('E07.27', 'SELECT node binding and planning', F, 'p1',
             'Upstream: src/planner/binder/query_node/bind_select_node.cpp, src/planner/binder/query_node/plan_select_node.cpp, '
             'src/planner/binder/query_node/plan_query_node.cpp, src/planner/binder/query_node/bind_statement_node.cpp, '
             'src/planner/binder/statement/bind_select.cpp, src/include/duckdb/planner/query_node/bound_select_node.hpp, '
             'src/include/duckdb/planner/bound_query_node.hpp, src/include/duckdb/planner/query_node/list.hpp. '
             'Loup: source/planner/binder/query_node/. '
             'Clause order (FROM, WHERE, GROUP BY incl. GROUP BY ALL and grouping sets, HAVING, windows, QUALIFY, '
             'select list, modifiers), the projection/aggregate/window table indexes, SAMPLE clauses, unnest '
             'planning, the "SELECT list is empty after resolving * expressions!" and DISTINCT ON checks, and the plan shape (filter, aggregate, '
             'window, unnest, projection, prune) that the optimizer then sees. '
             'Depends on: E07.16, E07.22. '
             'Tests: test/sql/select (9), test/sql/sample/table_samples, test/sql/binder/test_string_alias.test, '
             'test/sql/binder/alias_error_10057.test. '
             'Done when: the named tests pass unchanged and unoptimized logical EXPLAIN (explain_output=all) '
             'matches the reference on the E08 parity corpus.'),
            ('E07.28', 'Result modifiers: ORDER BY, LIMIT, OFFSET, LIMIT PERCENT, DISTINCT ON', F, 'p1',
             'Upstream: src/planner/bound_result_modifier.cpp, src/planner/expression_binder/order_binder.cpp. '
             'Loup: source/planner/bound_result_modifier.loup, source/planner/expression_binder/order_binder.loup. '
             'ORDER BY ALL, by position, by alias and by expression (extra projected columns), collation-aware '
             'ordering, LIMIT/OFFSET as constants or expressions (non-constant LIMIT becomes an expression), '
             'percentages, "ORDER BY non-integer literal has no effect" setting, and DISTINCT ON targets. '
             'Depends on: E07.27. '
             'Tests: test/sql/binder/alias_qualification_order_by.test, test/sql/collate/collate_order_by_alias.test, '
             'test/sql/limit (with E09), test/sql/order (with E12). '
             'Done when: binder errors in test/sql/order and test/sql/limit match upstream and the named binder '
             'tests pass.'),
            ('E07.29', 'Set operations and UNION BY NAME', F, 'p1',
             'Upstream: src/planner/binder/query_node/bind_setop_node.cpp, src/planner/binder/query_node/plan_setop.cpp, '
             'src/include/duckdb/planner/query_node/bound_set_operation_node.hpp. '
             'Loup: source/planner/binder/query_node/. '
             'N-ary UNION/EXCEPT/INTERSECT with ALL, result type unification and casts pushed into children '
             '(CastLogicalOperatorToTypes), BY NAME matching with NULL fill, ORDER BY over set operations by alias '
             'or position, alias gathering for the result names. Depends on: E07.27, E07.28. '
             'Tests: test/sql/setops (24). '
             'Done when: test/sql/setops passes unchanged.'),
        ]},
        {"key": 'E07.s6', "title": 'Subqueries, CTEs and generated columns', "items": [
            ('E07.30', 'Subquery binding and planning', F, 'p1',
             'Upstream: src/planner/binder/expression/bind_subquery_expression.cpp, '
             'src/planner/binder/query_node/plan_subquery.cpp, src/planner/subquery/has_correlated_expressions.cpp, '
             'src/planner/subquery/rewrite_correlated_expressions.cpp, src/planner/joinside.cpp, '
             'src/planner/operator/logical_dependent_join.cpp, '
             'src/include/duckdb/planner/subquery/recursive_dependent_join_planner.hpp. '
             'Loup: source/planner/subquery/, source/planner/binder/query_node/plan_subquery.loup. '
             'Uncorrelated scalar (with the scalar_subquery_error_on_multiple_rows setting), EXISTS, ANY/ALL/IN as '
             'mark joins; correlated subqueries as dependent joins with or without duplicate elimination '
             '(PerformDuplicateElimination per type); LATERAL joins; JoinSide classification. '
             'Depends on: E07.25, E07.8. '
             'Tests: test/sql/subquery/scalar, test/sql/subquery/any_all, test/sql/subquery/exists, '
             'test/sql/subquery/table, test/sql/subquery/test_offset.test. '
             'Done when: the named directories pass unchanged.'),
            ('E07.31', 'Dependent join flattening (decorrelation)', F, 'p1',
             'Upstream: src/planner/subquery/flatten_dependent_join.cpp. '
             'Loup: source/planner/subquery/flatten_dependent_join.loup. '
             'Push the dependent join down through every operator kind (filter, projection, aggregate with '
             'grouping sets and COUNT(*) fix-up, cross product, comparison/any/ASOF joins by side, LIMIT/OFFSET via '
             'row_number windows, window, set operations, DISTINCT, expression get, materialized and recursive '
             'CTEs, CTE refs), delim join conditions and DecorrelateIndependent for plans with independent '
             'subqueries; error "not supported" cases verbatim. Depends on: E07.30. '
             'Tests: test/sql/subquery/complex, test/sql/subquery/lateral, test/sql/subquery/test_neumann.test. '
             'Done when: the named tests pass unchanged and the decorrelated plans (logical EXPLAIN, unoptimized) '
             'equal the reference.'),
            ('E07.32', 'CTEs: non-recursive, materialized and lazily bound', F, 'p1',
             'Upstream: src/planner/binder/query_node/bind_cte_node.cpp. '
             'Loup: source/planner/binder/query_node/bind_cte_node.loup. '
             'CTE bind states bound lazily on first reference, MATERIALIZED / NOT MATERIALIZED, automatic '
             'materialization candidates for the optimizer, CTEs in DML, CTE name and column alias rules, '
             '"Duplicate CTE binding" errors (duplicate names in one WITH are an E05 parser error). Depends on: E07.27. '
             'Tests: test/sql/cte/test_cte.test, test/sql/cte/lazy_cte_bind.test, test/sql/cte/lazy_cte_bind_correlated.test, '
             'test/sql/cte/test_cte_in_cte.test, test/sql/cte/cte_schema.test, test/sql/cte/materialized. '
             'Done when: the named tests pass unchanged.'),
            ('E07.33', 'Recursive CTEs, USING KEY and correlated recursion', F, 'p1',
             'Upstream: src/planner/binder/query_node/bind_recursive_cte_node.cpp, src/planner/subquery/rewrite_cte_scan.cpp. '
             'Loup: source/planner/binder/query_node/bind_recursive_cte_node.loup, source/planner/subquery/rewrite_cte_scan.loup. '
             'UNION vs UNION ALL recursion, USING KEY (with the deprecation warning for UNION), recurring tables, '
             'errors for aggregates or ORDER BY in the recursive part, and rewriting CTE scans under correlated '
             'recursion. Depends on: E07.32, E07.31. '
             'Tests: test/sql/cte/test_recursive_cte_union.test, test/sql/cte/test_recursive_cte_union_all.test, '
             'test/sql/cte/test_recursive_cte_recurring.test, test/sql/cte/recursive_cte_key_variant.test_slow, '
             'test/sql/cte/test_correlated_recursive_cte.test_slow, test/sql/cte/recursive_cte_error.test. '
             'Done when: the named tests pass unchanged.'),
            ('E07.34', 'Generated columns', F, 'p2',
             'Loup: source/planner/binder/statement/bind_create_table.loup, source/planner/table_binding.loup. '
             'Virtual generated columns are expanded at bind time (TableBinding::ExpandGeneratedColumn), checked '
             'for cycles through the column dependency manager (E06), rejected in constraints, indexes and '
             'INSERT/UPDATE targets with upstream messages; stored generated columns are rejected as upstream does. '
             'Depends on: E07.4, E07.39, E06. '
             'Tests: test/sql/generated_columns (39), test/sql/join/pushdown/pushdown_generated_columns.test. '
             'Done when: test/sql/generated_columns passes unchanged.'),
        ]},
        {"key": 'E07.s7', "title": 'Statements', "items": [
            ('E07.35', 'INSERT binding: column lists, DEFAULT, BY NAME, ON CONFLICT, RETURNING', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_insert.cpp. '
             'Loup: source/planner/binder/statement/bind_insert.loup. '
             'Column-count mismatch messages, DEFAULT inside VALUES, INSERT BY NAME/POSITION, INSERT OR REPLACE / '
             'OR IGNORE and ON CONFLICT, which v1.5.6 rewrites into a MERGE INTO statement (GenerateMergeInto) with '
             'conflict-target checks against the table indexes, RETURNING. Depends on: E07.37, E16. '
             'Tests: test/sql/insert (17), test/sql/upsert (46), test/sql/returning (7). '
             'Done when: binder errors in the named directories match upstream; the directories pass with E16.'),
            ('E07.36', 'UPDATE and DELETE binding', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_update.cpp, src/planner/binder/statement/bind_delete.cpp. '
             'Loup: source/planner/binder/statement/. '
             'UPDATE SET with FROM, DEFAULT, row-id columns, updates that must become delete+insert (index or '
             'list columns), DELETE USING, RETURNING. Depends on: E07.27, E16. '
             'Tests: test/sql/update (35), test/sql/delete (22). '
             'Done when: binder errors in the named directories match upstream; the directories pass with E16.'),
            ('E07.37', 'MERGE INTO binding', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_merge_into.cpp. '
             'Loup: source/planner/binder/statement/bind_merge_into.loup. '
             'WHEN [NOT] MATCHED [BY SOURCE|TARGET] actions with conditions, UPDATE SET *, INSERT * / BY NAME, '
             'DELETE, DO NOTHING, ERROR, the join between source and target and the action ordering. '
             'Depends on: E07.36. '
             'Tests: test/sql/merge (22). '
             'Done when: binder errors in test/sql/merge match upstream; the directory passes with E16.'),
            ('E07.38', 'CREATE binding: schema, view, sequence, macro, type, index, secret; catalog search', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_create.cpp, '
             'src/include/duckdb/planner/parsed_data/bound_create_function_info.hpp. '
             'Loup: source/planner/binder/statement/bind_create.loup. '
             'BindSchemaOrCatalog and search-path resolution (temp, main, attached catalogs), view binding to '
             'record names/types, macro parameter checks, CREATE TYPE incl. ENUM from a query ("The query must '
             'return a single column"), user type resolution (BindLogicalType), CREATE INDEX only on base tables, '
             'CREATE SECRET expressions without parameters. Depends on: E07.27, E06. '
             'Tests: test/sql/create (16), test/sql/catalog/test_schema.test, test/sql/catalog/test_temporary.test, '
             'test/sql/catalog/sequence. '
             'Done when: the named tests pass unchanged.'),
            ('E07.39', 'CREATE TABLE binding, constraints and defaults', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_create_table.cpp, src/include/duckdb/planner/bound_constraint.hpp, '
             'src/include/duckdb/planner/constraints/, '
             'src/include/duckdb/planner/parsed_data/bound_create_table_info.hpp. '
             'Loup: source/planner/binder/statement/bind_create_table.loup, source/planner/constraints/. '
             'CREATE TABLE AS, column defaults, NOT NULL/CHECK/UNIQUE/PRIMARY KEY/FOREIGN KEY binding (FK target '
             'lookup, type equality, matching key columns), USING COMPRESSION validation, generated columns, '
             'and the checkpoint variant used when reloading a database. Depends on: E07.38, E06, E17. '
             'Tests: test/sql/constraints (50), test/sql/catalog/table, test/sql/catalog/test_create_from_select.test. '
             'Done when: binder errors in the named tests match upstream; they pass with E16 and E17.'),
            ('E07.40', 'COPY, EXPORT and COPY DATABASE binding', F, 'p2',
             'Upstream: src/planner/binder/statement/bind_copy.cpp, src/planner/binder/statement/bind_export.cpp, '
             'src/planner/binder/statement/bind_copy_database.cpp. '
             'Loup: source/planner/binder/statement/. '
             'The binder side only (E21 writes the operators and file functions): COPY option lists per copy '
             'function (full option list, boolean options, FORMAT detection from the extension), COPY TO with '
             'PARTITION_BY/PER_THREAD_OUTPUT/USE_TMP_FILE/RETURN_FILES, COPY FROM into a table with column list, '
             'EXPORT DATABASE ordering of schema objects and the generated load.sql, COPY FROM DATABASE schema '
             'and data. Depends on: E07.27, E21. '
             'Tests: test/sql/export (22), test/sql/copy_database (11), test/sql/copy/csv. '
             'Done when: binder errors in the named directories match upstream; they pass with E21.'),
            ('E07.41', 'Utility statements and statement preprocessor', F, 'p1',
             'Upstream: src/planner/binder/statement/bind_drop.cpp, src/planner/binder/statement/bind_simple.cpp, '
             'src/planner/binder/statement/bind_attach.cpp, src/planner/binder/statement/bind_detach.cpp, '
             'src/planner/binder/statement/bind_set.cpp, src/planner/binder/statement/bind_pragma.cpp, '
             'src/planner/binder/statement/bind_load.cpp, src/planner/binder/statement/bind_call.cpp, '
             'src/planner/binder/statement/bind_extension.cpp, src/planner/binder/statement/bind_update_extensions.cpp, '
             'src/planner/binder/statement/bind_vacuum.cpp, src/planner/binder/statement/bind_explain.cpp, '
             'src/planner/binder/statement/bind_relation.cpp, src/planner/binder/statement/bind_logical_plan.cpp, '
             'src/planner/statement_preprocessor.cpp. '
             'Loup: source/planner/binder/statement/, source/planner/statement_preprocessor.loup. '
             'DROP (with CASCADE, IF EXISTS), ALTER (bind_simple: add index, alter types, rename), transactions, '
             'ATTACH/DETACH, SET/RESET (variables and settings), PRAGMA binding and pragma-to-query replacement in '
             'the preprocessor, LOAD (no-op for built-in extensions, D7), CALL, VACUUM/ANALYZE column lists, '
             'EXPLAIN [ANALYZE], relation and logical-plan statements. Depends on: E07.27, E24. '
             'Tests: test/sql/alter (107), test/sql/vacuum (2), test/sql/pragma, test/sql/explain/explain_all_statements.test. '
             'Done when: binder errors in the named directories match upstream and explain_all_statements.test '
             'passes.'),
        ]},
        {"key": 'E07.s8', "title": 'Table filters', "items": [
            ('E07.42', 'Table filters: constant, conjunction, IN, NULL, struct, optional, expression', F, 'p1',
             'Upstream: src/planner/table_filter.cpp, src/planner/table_filter_state.cpp, src/planner/filter/constant_filter.cpp, '
             'src/planner/filter/conjunction_filter.cpp, src/planner/filter/in_filter.cpp, src/planner/filter/null_filter.cpp, '
             'src/planner/filter/struct_filter.cpp, src/planner/filter/optional_filter.cpp, '
             'src/planner/filter/expression_filter.cpp, src/include/duckdb/planner/filter/list.hpp. '
             'Loup: source/planner/filter/, source/planner/table_filter.loup. '
             'TableFilterSet keyed by column (ordered map), CheckStatistics for zone-map pruning against segment '
             'statistics (E14), ToString as printed in EXPLAIN "Filters:" lines, Equals/Copy, ToExpression, and '
             'per-scan filter state. Depends on: E07.5, E14. '
             'Tests: test/sql/filter (14), test/optimizer/zonemaps.test. '
             'Done when: test/sql/filter passes unchanged and EXPLAIN filter text matches the reference.'),
            ('E07.43', 'Runtime table filters: dynamic, bloom and selectivity-optional', F, 'p1',
             'Upstream: src/planner/filter/dynamic_filter.cpp, src/planner/filter/bloom_filter.cpp, '
             'src/planner/filter/selectivity_optional_filter.cpp. '
             'Loup: source/planner/filter/. '
             'Filters filled in while the query runs (min/max from a hash join build, bloom filters over join '
             'keys) and filters that switch themselves off when their selectivity is poor; thread-safe updates '
             'from the build side while scans read them (E09 threading model). '
             'Depends on: E07.42, E09. '
             'Tests: test/optimizer/pushdown/join_filter_pushdown.test, test/sql/filter/filter_cache.test. '
             'Done when: the named tests pass and benchmark/micro/pushdown/join_filter_varchar_pushdown.benchmark '
             'runs within 2x of the reference.'),
        ]},
        {"key": 'E07.s9', "title": 'Unit tests, suite sweeps, performance and leaks', "items": [
            ('E07.44', 'Binder and planner unit tests', T, 'p1',
             'Loup: tests/unit/planner/. '
             'Where sqllogictest cannot reach: BindContext lookups and ambiguity, ColumnBinding maps, '
             'Expression Copy/Equals/Hash/ToString per class against recorded upstream values, visitor replace and '
             'deep copy with fresh table indexes, implicit cast cost matrix, LogicalOperator::Verify invariants '
             '(upstream checks these only in DEBUG builds). Depends on: E07.s2. '
             'Done when: tools/test.sh runs them green under loup test and natively.'),
            ('E07.45', 'Sweep: test/sql/binder passes unchanged', T, 'p1',
             'Tests: test/sql/binder (38). '
             'Done when: all 38 files pass unchanged under the Loup runner, including with '
             'test/configs/peg_parser_strict.json.'),
            ('E07.46', 'Sweep: test/sql/subquery passes unchanged', T, 'p1',
             'Tests: test/sql/subquery (89). '
             'Done when: all 89 files pass unchanged under the Loup runner.'),
            ('E07.47', 'Sweep: test/sql/cte passes unchanged', T, 'p1',
             'Tests: test/sql/cte (62). '
             'Done when: all 62 files pass unchanged (the materialized subdirectory needs E08 CTE inlining).'),
            ('E07.48', 'Sweep: test/sql/setops, test/sql/select and test/sql/sample pass unchanged', T, 'p1',
             'Tests: test/sql/setops (24), test/sql/select (9), test/sql/sample (22). '
             'Done when: all 55 files pass unchanged (sampling execution is E09).'),
            ('E07.49', 'Sweep: test/sql/pivot, test/sql/generated_columns and test/sql/prepared pass unchanged', T, 'p1',
             'Tests: test/sql/pivot (35), test/sql/generated_columns (39), test/sql/prepared (36). '
             'Done when: all 110 files pass unchanged.'),
            ('E07.50', 'Sweep: test/sql/filter, test/sql/collate and test/sql/join binding pass unchanged', T, 'p2',
             'Tests: test/sql/filter (14), test/sql/collate (24), test/sql/join (115). '
             'Done when: test/sql/filter and test/sql/collate pass unchanged, and no file in test/sql/join fails '
             'on a binder error (execution of the joins is E11).'),
            ('E07.51', 'Performance: bind and plan time against the reference', T, 'p2',
             'Loup: tests/compat/perf/. '
             'Measure the planner_binding and planner phases (PRAGMA enable_profiling, json) on the 99 TPC-DS and '
             '22 TPC-H queries, benchmark/micro/view/many_values.benchmark (a 1000-row VALUES view), '
             'test/sql/cte/test_giant_union_all.test_slow and benchmark/micro/lambdas/list_transform_select.benchmark. '
             'Depends on: E26, E35. '
             'Done when: total binding plus planning time is within 2x of the reference build on the same machine.'),
            ('E07.52', 'Leak check: repeated binding, prepared statements and binder errors', T, 'p2',
             'Loup: tests/compat/leak/. '
             'Run PREPARE/EXECUTE of the TPC-DS queries 10,000 times and every failing statement of test/sql/binder '
             'in a loop under tools/leakcheck (E35); the error paths matter most (natively a raise edge can free '
             'or leak lent fields). Depends on: E35. '
             'Done when: resident memory is flat after warm-up and leakcheck reports no growth.'),
        ]},
    ],
}
