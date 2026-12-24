# Joins

How joins run, and where the Loup modules differ from upstream (E11.1). Upstream: `src/execution/join_hashtable.cpp`,
`src/execution/operator/join/`, `src/execution/physical_plan/plan_*_join.cpp`.

## Which operator

`physical_plan/plan_join.loup` chooses as upstream's `PlanComparisonJoin`: without a condition a cross product, with `=`
or `IS NOT DISTINCT FROM` a hash join, else nested loops, and nested loops over blocks for any other condition. With at
least `nested_loop_join_threshold` rows on both sides ranges get a merge join, two ranges from `merge_join_threshold`
rows on an IE join. The operators give their rows in different orders, so the files with answers in
`tests/unit/execution/` say with which thresholds the reference made them. ASOF joins are planned in
`plan_asof_join.loup`; upstream's plan for a small left side, a nested loop with `arg_max_null`, waits for E19.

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

## Joins with ranges

`PhysicalRangeJoin` is the base of the merge join and the IE join: both have the ranges first among their conditions
and read sorted sides. A side is a `SortedJoinTable` (upstream's `GlobalSortedTable`), sorted by the first condition
with NULLs last; the first key is NULL where another key that needs a value is NULL, so that these rows are not looked
  at.

- **One function per kind of sort key** upstream; here `isKeyBefore` takes the kind as an argument.
- **Numbers of rows** in a block are a `RowNumbers`, eight bytes each. `sliceSortedPayload` fetches such rows.
- **The merge join** sorts each chunk of the left side and merges it with the blocks of the right side. SEMI, ANTI and
  MARK joins only come here with a single condition.
- **The IE join** is a source with stages: L1 has the rows of both sides in the order of the first condition, L2 the
  rows of L1 in the order of the second one, and `IEJoinUnion` goes over L2 with a bit for each row of L1. Threads take
  tasks of the current stage; the last one of a stage starts the next.

## ASOF joins

Both sides go through a `SortStrategy` (`docs/design/sort.md`): hash groups by the equality keys, each sorted by them
and then by the range. A group's tasks are in `AsOfHashGroup`, the search for the last row that is not behind the left
one in `AsOfProbe`. The rows of a group can have different equality keys, so `SortKeyPrefix` compares the first columns
of the two sort keys.

A stage without tasks is passed over at once. Upstream waits for it, and so `ASOF RIGHT JOIN` and `ASOF FULL JOIN` with
an empty left side never end in the reference; here they give the rows of the right side.
