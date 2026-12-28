# The binder

How a statement becomes a plan (E07.2). Upstream: `src/planner/binder.cpp`, `src/planner/binder/`,
`src/planner/expression_binder.cpp`, `src/planner/expression_binder/`, `src/planner/bind_context.cpp`,
`src/planner/table_binding.cpp`.

## Modules

Upstream has one class `Binder` whose methods stand in some eighty files, and likewise `ExpressionBinder`. A Loup class
is one module, and modules may not import each other in a circle. So:

- `BinderBase` (`source/planner/binder_base.loup`) has the state of a binder and, as abstract methods, the few entries
  through which the parts call each other: bind a query node, bind a table reference, make a child binder, plan a
  subquery.
- The methods of each upstream file are functions in the module of the same path, with the binder as their first
  argument: `Binder::Bind(JoinRef &)` is `bindJoinRef(binder, ref)` in `source/planner/binder/tableref/`.
- `Binder` (`source/planner/binder.loup`) extends `BinderBase`, imports all of them and answers the abstract methods.
- `ExpressionBinderBase` and `ExpressionBinder` are made the same way; the binders of clauses extend
  `ExpressionBinder`. The two base classes know each other, so both stand in `binder_base.loup`. A part that needs the
  binder of a clause asks the binder for one (`whereBinder()`, `constantBinder(clause)`, `plainBinder()`).

## Who holds whom

- A binder holds its parent, never a child. Its `BindContext` holds bindings and does not know the binder (upstream asks
  it for the binding mode only, which is an argument here).
- `GlobalBinderState` is shared by all binders of a statement, `QueryBinderState` by those of one query (a view starts a
  new one). An expression binder holds its binder, and the query state holds the active expression binders: a circle,
  cut by `close()`, which stands for the destructor and is called in a `finally`.
- A `CTEBinding` holds its bind state, and that holds the binder around the CTE and the one of its query. The global
  state knows these bindings; `GlobalBinderState.release()`, at the end of the statement whether it failed or not, drops
  their states and the active binders.
- A `TableBinding` and the scan of its table share a `ColumnIndexList` (`source/common/column_index.loup`): binding a
  column adds it to what the scan reads.

## Replacing expressions

Upstream passes `unique_ptr<ParsedExpression> &` and puts a `BoundExpression` where the syntax was. What failed stays as
it is, so when an outer query tries again, what the inner one has bound stays bound. Here a function that may replace
an expression returns what belongs in its place, and the caller stores it, also after an error. Walks over all children
take `childList()` and give the changed list to `setChildList()`.

A `BindResult` can say what the syntax became while it was bound (`replacement`, set by `standFor`): a macro's body or a
name with its table. If binding failed, that is what an outer query goes on with.

## Values of constant expressions

`evaluateScalar` of `source/execution/expression_executor.loup` is `ExpressionExecutor::EvaluateScalar`:
it runs the expression with the executor
for one row. It always gets the connection, because functions such as `current_timestamp` need it.

## SELECT

`source/planner/binder/query_node/bind_select_node.loup` goes in upstream's order: FROM, stars, the names of the list,
WHERE, the modifiers, GROUP BY, HAVING, QUALIFY, the list. `SelectBindState` holds what the clauses share: aliases, the
map from expressions to entries (`ParsedExpressionMap`, equality and hash of parsed expressions) and the original
expressions. The modifiers are bound twice: first an expression becomes the number of an entry, which ORDER BY may add
to the list, then, once the types are known, a reference to it (`bind_modifiers.loup`).

`plan_select_node.loup` builds the operators. A `PlanRoot` holds the plan so far, as a subquery in an expression puts
joins below the operator that is being planned.

## Subqueries and joins

A subquery in an expression is bound where it stands and planned with the operator that holds the expression
(`plan_subquery.loup`). One that uses no outer column becomes a cross product with one row, or a MARK join. One that
does becomes a `LogicalDependentJoin`, and `decorrelateIndependent` (`source/planner/subquery/`) turns those into delim
joins once the whole statement is bound, as `Planner::CreatePlan` does. The plans of upstream are kept and rewritten in
place, so no operator may stand twice in a plan.

`bind_joinref.loup` binds both sides with a binder each and puts their contexts together. While the right side is
bound a `LateralBinder` on the left one is active: if a column was found there the join is lateral, otherwise what the
right side uses of the queries around is one level too deep, and `reduceExpressionDepth` corrects it. A binder keeps
copies of `CorrelatedColumnInfo`, because these depths and bindings change. What a join does with its condition is in
`source/planner/operator/create_join.loup`, which the optimizer needs too.

## Set operations and CTEs

`BoundStatement.extra` of a set operation has the bound queries and their binders (`SetOperationParts`), because an
ORDER BY around it may name the columns and expressions of any of them. The operation itself drops duplicates with a
DISTINCT in front of the other modifiers.

A CTE is bound at its first use, with the expression binders that were active where the WITH stands
(`bind_cte_node.loup`). One that nobody uses is never bound and never in the plan.

## UNNEST, PIVOT and UNPIVOT

`bind_unnest_expression.loup` has the UNNEST of a SELECT list: the lists that it takes apart are kept by the
`BoundSelectNode`, and `plan_select_node.loup` makes a `LogicalUnnest` for each level. One that gives several columns
(a STRUCT, `recursive := true`) becomes a `BoundExpandedExpression`, which the SELECT list takes apart.

PIVOT and UNPIVOT are written out as other queries, which are bound in their place: UNPIVOT with `unpivot_list` and
`unnest` (`bind_unpivot.loup`), PIVOT with an aggregate that has a FILTER for each value, or above
`pivot_filter_threshold` values with the aggregate `list` and a `LogicalPivot` (`bind_pivot.loup`). For the last one the
binder makes a `PivotRef` of its own, which has the values already.

## Tables, views and table functions

`docs/design/table_functions.md`.

## Other statements

`source/planner/planner.loup` makes the plan of a statement; `Binder.bindStatement` hands each kind to its module in
`source/planner/binder/statement/`. What is not plain from upstream's files:

- **Preprocessor** (`source/planner/statement_preprocessor.loup`): before binding, a PRAGMA that stands for a query
  becomes the statements of that query. The functions that write these queries are in
  `source/function/pragma/pragma_query_functions.loup`; the pragmas that set a flag (`pragma_functions.loup`) call
  `ClientContextBase.setFlag` with upstream's name of the field until the configuration is there (E24).
- **What a statement needs and changes:** `noteRead` and `noteModification` (`bind_schema_or_catalog.loup`) keep the
  databases with their kinds of change in the `StatementProperties`.
- **Dependencies:** while a table, a view or a macro is bound, the `EntryListener` of the entry retriever hears of every
  entry that is looked up. `DependencyCollector` keeps those that the new entry needs.
- **Changes of rows:** `bind_insert`, `bind_update`, `bind_delete` and `bind_merge_into` share `bind_returning.loup`
  (RETURNING, the count, the row ids) and `bind_update_constraints.loup` (the columns that an UPDATE needs beside those
  that it sets). ON CONFLICT and OR REPLACE become a MERGE INTO (`generate_merge_into.loup`), whose two sides are bound
  before the join; a `BoundRefWrapper` carries them into it.
- **COPY:** a format is a `CopyFunction` (`source/function/copy_function.loup`), whose `CopyBody` has the functions that
  upstream keeps as pointers, with a `has…` for each one that can be missing. `bind_copy_options.loup` binds the
  options and compares them with those of the format. EXPORT is a COPY for each table below a `LogicalExport`, in an order in
  which foreign keys find their tables (`source/execution/operator/persistent/export_entries.loup`). The formats
  are in `source/function/table/copy_csv.loup`, `source/function/copy_blob.loup` and the JSON and Parquet extensions;
  the tests have some of their own (`tests/harness/copy_formats.loup`).

## Errors

An error that another scope may still repair comes back in a `BindResult`, or in a `BindError` that the caller passed
on; everything else is thrown, at the same places as upstream. `BindError.keepFirst` is for the children of an
expression, where the first error counts. Candidates and the order of the extra information are in
`source/planner/bind_result.loup`. An exception may leave active expression binders behind: code that catches one while
binding goes on puts the list back as it was.

## Order

| Upstream container | Order here |
| --- | --- |
| EXCLUDE, REPLACE, RENAME of a star | upstream's, made by the parser with `source/common/unordered_order.loup` |
| sets of USING columns (by address) | as they were added; upstream's order differs from run to run |
| `name_map` of a binding | never walked where it shows |
| table names, replacement scans | upstream's, through `unordered_order.loup`, when they are read |

## Limits

`max_expression_depth` (1000) counts three things with the same error: binders inside binders (`Binder::IncreaseDepth`),
expressions inside expressions (`StackCheck`), where a new expression binder starts 5 above the active one, and the
parser's own depth. Native stacks must hold what the limit allows (E07.51 measures it).

## Tests

`tests/unit/planner/bind_contexts.tsv` has bind contexts that the reference filled with random tables and asked for
names, with its answers and errors. `expression_binds.tsv` has random expressions with what each kind of binder made of
them: the bound tree, the correlated columns, or the error and its position.
`select_binds.tsv` has random queries over VALUES, with aggregates, windows, subqueries, joins, set operations, CTEs,
UNNEST, PIVOT and UNPIVOT, and over the tables, views and macros of `bind_entries.tsv` and table functions, with their
columns and their serialized plans after decorrelation, or the error.
`statement_binds.tsv` has the other statements, with what the reference plans for them: names, types, properties,
parameters and the serialized plan, or the error (`tests/harness/bound_statements.loup`). `/*deps*/` in front of a line
turns on the dependencies of views and macros. `other_entries.tsv` has the entries of a second database, for COPY FROM
DATABASE and EXPORT. The test also reads each plan back and writes it again. `preprocessed_statements.tsv` has statements and what the preprocessor makes of them.
