# Aggregates

How aggregate functions keep their states and what runs on them (E19.1). Upstream:
`src/include/duckdb/function/{aggregate_function,aggregate_state}.hpp`,
`src/include/duckdb/common/vector_operations/aggregate_executor.hpp`,
`src/include/duckdb/function/aggregate/{distributive_function_utils,sort_key_helpers,minmax_n_helpers}.hpp`. How a
function is described, chosen and bound is the same as for scalar functions: `docs/design/functions.md`.

## A state is bytes

A hash aggregate has the states in its rows (`TupleDataCollection`), a window in memory of its own. So a state is an
address and a number of bytes, never an object. **The number is upstream's `sizeof`**, because it decides how wide the
rows are, and with that when a hash table is split. What the bytes mean is up to the function.

What does not fit goes into the arena of the call (`AggregateInput.arena`), which lives as long as the states. A string
in a state is a `string_t`: a short one stands there itself, a long one lies in the arena. The few functions whose
state holds memory of its own (`histogram`, `mode`, `quantile`, `approx_top_k`, `bitstring_agg` and their like) say so
with `hasDestructor`, and `destroyAll` frees it.

## The classes

| Class | What it stands for |
| --- | --- |
| `AggregateFunction` | the overload: types, `orderDependent`, `distinctDependent`, a body and a binding |
| `AggregateBody` | the size of a state, `canAggregate`, `canWindow`, and `functions(bindInfo)` |
| `StateFunctions` | the callbacks of one bound call: `initialize`, `update`, `updateOne`, `combine`, `finish` |
| `AggregateBinding` | `bind`, `serialize`, `deserialize`; `key` is the name of upstream's bind function |
| `AggregateKernel` | what upstream's templates get as `OP` and `STATE`: one value into one state |

`AggregateBody.functions` is asked once for each call with the `FunctionData` that binding found, so the callbacks need
no such parameter. One `StateFunctions` serves all threads: its fields do not change. The method that ends a state is
called `finish` and `resolve`, not `finalize`: that name is the native destructor of a class.

`KernelFunctions` runs an `AggregateKernel` over the vectors with the loops of `aggregate_executor.loup`, which know
constant vectors (`count` rows at once), NULLs that a function skips, and dictionaries. A function that has to see whole
vectors is a subclass of `StateFunctions`: `count`, the nested types in `min` and `first` (`SortKeyFunctions` compares
sort keys), `min(x, n)` (`HeapFunctions`).

`updateOne` is upstream's `simple_update`, all rows into one state. By default it calls `update` with a constant vector
of states. `AggregateBody.hasSimpleUpdate` says whether upstream has that callback: the planner takes the ungrouped
aggregate only when every function has it.

## Order of results

`min(x, n)` keeps the values in a heap, and which of several equal ones stay depends on how the heap moves them. So
`AggregateHeap` does what libstdc++'s `push_heap`, `pop_heap` and `sort_heap` do, step by step. Sums of DOUBLE add in
the order of the rows. Changes in this order are changes in results.

## Hash tables (E10)

`GroupedAggregateHashTable` keeps a row for each group in a `PartitionedTupleData`: the values of the group, its hash,
and the states. The table itself has an entry of 8 bytes for each place, 16 bits of the hash and 48 of the address of
the row (`ht_entry.loup`). When it grows only the entries are made again. The order in which groups come out depends on
the hashes, on the width of a row and on when the table grew or was left; all of that is upstream's, so results without
an ORDER BY come in upstream's order. `queries_test` compares it.

`RadixPartitionedHashTable` is the global part: each thread fills a table of its own; the rows go into partitions by
bits of their hash, and each partition is combined by one task. `TemporaryMemoryManager` tells how much memory it may
use before it asks for more partitions ("external").

| Operator | When |
| --- | --- |
| `PhysicalUngroupedAggregate` | no groups, and every function has a simple update |
| `PhysicalPerfectHashAggregate` | the statistics of the groups give at most 2^12 combinations |
| `PhysicalPartitionedAggregate` | the source comes partitioned by the groups, as files in hive partitions do |
| `PhysicalHashAggregate` | everything else: GROUP BY, grouping sets, DISTINCT |

DISTINCT aggregates first put their arguments in a radix table of their own (`DistinctAggregateData`; those with the
same arguments share one) and update the states from that at the end. DISTINCT and UNION are hash aggregates with
`first(…)` of the columns that are not compared. A recursive CTE with UNION or USING KEY has one
`GroupedAggregateHashTable` that lives as long as the query.

A state that needs a destructor is destroyed once: when its row was read, when it went into another table, or in
`destroyStates` when the table goes.

## Bound calls

`BoundAggregateExpression` has the function, the arguments, `FILTER`, `ORDER BY` and DISTINCT;
`FunctionBinder.bindAggregateFunction` makes it, and `bindAggregateExpression` does so for the SELECT list: arguments
are bound in the query itself, and only when that fails in the queries around it. `BoundWindowExpression` is a window
function or an aggregate over a window. Both are serialized as upstream does it, functions by name and types
(`docs/design/functions.md`).

`ORDER BY` in an aggregate that does not depend on the order is dropped when the call is bound. The others are wrapped
by `source/function/aggregate/sorted_aggregate_function.loup`: a state keeps its rows, and sorts them when it is
finalized. `first`, `last` and `any_value` with an order become `arg_min`, `arg_max` of a sort key in the optimizer.

## arg_min, arg_max

Upstream has a class per pair of types. Here one kernel copies values of any size, and one keeps the best key: numbers
as they are, everything else as a sort key (`arg_min_max.loup`). With a count, a state is a heap of keys and values
(`minmax_n_helpers.loup`), as for `min(x, n)`.

## Exported states

`EXPORT_STATE` gives the bytes of a state, and `combine` and `finalize` go on with them
(`source/function/scalar/system/aggregate_export.loup`).

## Tests

`tests/unit/function/aggregate_function_test.lpscr` runs the callbacks on rows for which the reference's gave the
answers: rows spread over four states, all rows in one state, and the states of two halves combined; with flat and
with dictionary vectors, NULLs and all types (`tests/harness/aggregate_calls.loup` describes the data). It also compares
the size of a state. A new function gets lines there.

`tests/unit/execution/aggregate_hashtable_test.lpscr` fills hash tables by themselves and counts the states that are
made and destroyed. `queries_test.lpscr` runs whole queries, with and without the optimizer
(`aggregate_queries.tsv`: the answers of the reference).
