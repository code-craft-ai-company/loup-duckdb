# Joins

How joins run, and where the Loup modules differ from upstream (E11.1). Upstream: `src/execution/join_hashtable.cpp`,
`src/execution/operator/join/`, `src/execution/physical_plan/plan_*_join.cpp`.

## Which operator

`physical_plan/plan_join.loup` chooses as upstream's `PlanComparisonJoin`: without a condition a cross product, with `=`
or `IS NOT DISTINCT FROM` a hash join, else nested loops, and nested loops over blocks for any other condition. Upstream
takes a merge join or an IE join for ranges when both sides have at least `nested_loop_join_threshold` rows. These need
the sort of E12; until then nested loops do their work, and **the rows come in another order** than upstream's. The
answers in `tests/unit/execution/join_queries.tsv` were made with that threshold at 100000000.

## The hash table

| Upstream | Here |
|---|---|
| `JoinHashTable` | `source/execution/join_hashtable.loup` |
| `ScanStructure`, `ProbeState`, `ScanFullOuter` | `JoinScan`, `JoinProbeState`, `JoinTableScan` in `join_hashtable_scan.loup` |
| `ProbeSpill`, `ProbeAndSpill` | `probe_spill.loup` |
| the counts for a correlated MARK join | `CorrelatedCounts` in `join_hashtable.loup` |

The rows of the right side lie in a `TupleDataCollection`: the keys, the payload, a flag for "was found" when RIGHT or
FULL need it, and the hash. When the build is over, the hash in each row becomes the address of the next row with the
same entry, and each entry of the table is one word: 16 bits of salt from the hash and 48 bits of the address of the
first row.

- **A pointer is an `int`,** the address of a row, as everywhere in the row layouts (`docs/design/memory.md`). What is
  spilled has offsets; `TupleDataCollection` turns them back into addresses when the blocks are pinned. The table keeps
  the blocks pinned from the end of the build until the partition is done.
- **Threads fill the table together** with `compareExchange` on the entries; one thread writes without it. The
  arithmetic of hashes wraps (`addWrap`), and the constants with the highest bit set are written as negative numbers.
- **The salt is always compared.** Upstream leaves it out for tables of up to 8192 entries, but the smallest table has
  16384.
- **The order of insertion is part of the result.** Rows with the same key come out in the order of their chain, the
  last one first, and upstream inserts a chunk in rounds. `finalizeChunks` does the same, so that a join gives its rows
  in the same order as the reference.

A table that is too large is built in partitions by the first bits of the hash after those of the entry.
`prepareExternalFinalize` chooses those that fit; rows of the left side for the others wait in `ProbeSpill` with their
hashes, and the operator goes on with them as a source, in the stages BUILD, PROBE and SCAN_TABLE.

## Filters for the scans of the left side

The keys of the right side tell the scans of the left side what they can leave out. The optimizer finds these scans
(`JoinFilterPushdownInfo`). `join_filter_runtime.loup` finds the smallest and the largest key; that also decides
whether a perfect hash join is possible. What needs the hash table, a list of the keys or a bloom filter, is behind the
abstract class `KeyFilters`, because nested loops have none (`hash_join_filters.loup`). A dynamic filter belongs to an
operator, for which upstream takes the address of the operator: here it is a number, `operatorId`, that the generator
gives.

## Delim joins

`PhysicalLeftDelimJoin` and `PhysicalRightDelimJoin` own the join, and a hash aggregate for the distinct values of the
correlated columns. Both have the state of their sink at themselves, although the delim join fills them; the scans of
the distinct values read the aggregate (`delimSource`). `PipelineBuildState.putDelimJoin` says which pipeline they wait
for.
