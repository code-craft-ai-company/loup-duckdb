# Sorting and windows

How rows are sorted, who uses it, and where the Loup modules differ from upstream (E12). Upstream: `src/common/sort/`,
`src/common/sorting/`, `src/execution/operator/order/`, `src/function/window/`,
`src/execution/operator/aggregate/physical_window.cpp`.

## The sort

| Upstream | Here |
|---|---|
| `Sort` and its states | `source/common/sort/sort.loup` |
| what `Sort` knows about keys, payload and result | `SortShape` in `sort_shape.loup` |
| `SortedRun`, `SortedRunScanState` | `sorted_run.loup` |
| `SortedRunMerger` | `sorted_run_merger.loup` |
| `SortKey<...>` | `source/common/sorting/sort_key.loup` |
| `block_iterator_t`, `ExternalBlockIteratorState` | `PinnedRows`, `ScannedRows` in `types/row/block_iterator.loup` |

- **A key is an address** of up to four words and maybe a payload pointer; `sortKeyType` says which. Upstream has a
  class for each kind and templates over them, here functions take the kind.
- **Equal keys.** A query without a full order still has to give its rows as the reference does, so the sorts are the
  same algorithms with the same thresholds, and the heap functions of Top-N are those of libstdc++.
- Runs that do not fit into memory are written to disk block by block and merged; `debug_force_external` makes every
  sort do so.

## Strategies

A window, an ASOF join and others need groups of rows. `SortStrategy` hides how they come: `HashedSort` divides rows by
the hash of PARTITION BY and sorts each group, `FullSort` sorts all, `NaturalSort` keeps them as they come.
`strategy_factory.loup` chooses; it is a module of its own, for the strategies import their base class. Their states are
made from the client context, for nothing in them needs more.

## Windows

`PhysicalWindow` sorts, and then each hash group goes through the stages SORT, MATERIALIZE, MASK, SINK, FINALIZE and
GETDATA, whose tasks the threads share. `PhysicalStreamingWindow` does functions that need no sort, chunk by chunk.
`plan_window.loup` puts functions with the same partitions and orders into one operator.

- A function is a `WindowExecutor` with a global and a local state, as upstream; the states are plain classes.
- Bounds of frames are computed a chunk at a time by `WindowBoundariesState`. Numbers of rows in trees are always
  BIGINT; upstream takes 32 bits where that is enough.
- Aggregates choose among four ways as upstream: a constant for the whole partition, a segment tree, a merge sort tree
  for DISTINCT, or the state's own `window` function. `EvaluateSubFrames` gets a callback per row upstream; here the
  caller gives `SubFrames`.
- `row_number(ORDER BY ...)` and its kind use a `WindowTokenTree`, `first_value(x ORDER BY ...)` and `lead` a
  `WindowIndexTree`, both over the merge sort tree in `source/execution/merge_sort_tree.loup`.

## Checks

`tests/unit/execution/{order,window}_queries.tsv` have the answers of the reference, with and without the optimizer, and
run a second time with `debug_force_external`.
