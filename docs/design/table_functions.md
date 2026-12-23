# Table functions

How functions in FROM are described, bound and run (E20.1), and how base tables are bound (E07.22, E07.23). Upstream:
`src/include/duckdb/function/table_function.hpp`, `src/planner/binder/tableref/bind_table_function.cpp`,
`src/planner/binder/tableref/bind_basetableref.cpp`, `src/planner/operator/logical_get.cpp`.

## Two objects instead of twenty pointers

Upstream's `TableFunction` holds some twenty pointers to functions. As with scalar functions (`functions.md`), two
objects stand for them (`source/function/table_function.loup`):

- `TableFunctionBody` is what runs: `initGlobal`, `initLocal`, and `execute`, or `inOut` and `inOutFinal` for a function
  that takes a table. One object serves all threads and has no fields that change; what a call needs is in its
  `GlobalTableFunctionState` and `LocalTableFunctionState`. `ReplacedTableBody` is the body of a function that never
  runs.
- `TableFunctionBinding` is what the binder and the optimizer ask: `bind`, `bindReplace`, `bindOperator`,
  `cardinality`, `describe`, `scannedTable`, `addVirtualColumns`, `serialize`, `deserialize`. A method `has...` says
  whether a function has one of them, where that makes a difference. The `key` is the name of upstream's bind function.

`TableFunctionBindInput` carries what upstream returns through references: the names and types that `bind` gives are
added with `addColumn` and `addName`, a replacement goes to `setReplacement` and a plan to `setPlan`. So no method
returns a list or an optional object, which leak natively.

## Binding a call

`bind_table_function.loup`, in upstream's order:

1. A name that is a macro becomes the query of the macro (`bind_table_macro_node.loup`), with the arguments in place of
   the parameters.
2. The arguments are bound without columns. `name := value` is a named parameter, a subquery is the input table (at most
   one), everything else a value. A function that takes a table may get expressions with columns of the FROM list to the
   left; the call then stands on top of a projection of them (`FROM t, range(t.a)`).
3. The overload is chosen as for scalar functions, named parameters and arguments get their casts.
4. `bindReplace` gives another table reference that is bound in place of the call (`query`, `query_table`),
   `bindOperator` a plan, and `bind` the columns of a `LogicalGet`.
5. `WITH ORDINALITY` adds its column: a function that runs without input gets a window on top, one with an input counts
   itself.

## Binding a table

`bind_basetableref.loup` looks for a name in this order: CTEs, tables and views of the catalog, replacement scans, and
then says what is missing. A table gives a `LogicalGet` with the scan function that its catalog entry answers with
(`TableCatalogEntry.getScan`); the ids of the columns are filled in while expressions are bound, so the table binding
and the `LogicalGet` share them. A view is parsed text, bound with a binder of its own that sees no CTEs of the
query, and its columns have to be those that it was made with.

`LogicalGet` in a serialized plan has the function and its bind data, or the inputs, from which it is bound again
(`serialize_logical_get.loup`).

## Where a function goes

`src/function/table/range.cpp` is `source/function/table/range.loup`. `registerTableFunctions` in
`source/function/built_in_functions.loup` adds the sets, in upstream's order.

## Tests

- `tests/unit/function/table_function_test.lpscr` runs calls against rows of the reference
  (`tests/harness/table_calls.loup` describes the data); a new function gets lines there.
- `tests/unit/planner/bind_entries.tsv` has tables, views and macros as the reference serialized them, and
  `select_binds.tsv` queries over them. `select_binder_test.lpscr` also reads each plan back.
