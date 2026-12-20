"""E04 Vectorized kernels and row layout (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E04', "title": 'E04 Vectorized kernels and row layout',
    "start": '2027-02-15', "end": '2027-06-11',
    "segments": [
        {"key": 'E04.s1', "title": 'Kernel design and executors', "items": [
            ('E04.1', 'Design: C++ template kernels as Loup code', T, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/. '
             'Loup: source/common/vector_operations/. '
             'Upstream instantiates every executor (UnaryExecutor<INPUT, RESULT, OP>, BinaryExecutor, the operator structs '
             'AddOperator, TryCast, Equals ...) once per physical type, so the hot loops are monomorphic. Decide how that '
             'maps to Loup: generic functions, per-physical-type code emitted by a generator (E00), or hand-written '
             'specialisations for the fixed-width types; prototype UnaryExecutor and BinaryExecutor::Select both ways and '
             'measure interpreted (host.dual) and native cost per row. Also fix the error-reporting convention for TRY '
             'kernels (no exceptions in the loop, error collected into a CastParameters-like struct). '
             'Depends on: E00, E03. '
             'Tests: test/sql/vector_types. '
             'Done when: the chosen scheme is written in the module header of '
             'source/common/vector_operations/unary_executor.loup and a native build of the prototype adds two INTEGER vectors of 2048 rows within 2x of the reference.'),
            ('E04.2', 'Design: kernels over runtime-table columns (ask A1)', T, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/. '
             'Loup: source/common/vector_operations/. '
             'Kernels read inputs through UnifiedVectorFormat (data pointer, selection vector, validity words) and write '
             'flat results. Fix how that view is taken over E03 vectors that are views of runtime column buffers (ask A1): '
             'no per-row bounds checks in the native loop, validity read as 64-bit words, string_t read in place, and '
             'how a kernel writes into a result column without reallocating. Depends on ask A1. '
             'Depends on: E03. '
             'Tests: test/sql/vector_types. '
             'Done when: E04.3 and E04.4 are written against this view and no kernel copies its input.'),
            ('E04.3', 'Unary and generic executors', F, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/unary_executor.hpp, '
             'src/include/duckdb/common/vector_operations/generic_executor.hpp, '
             'src/include/duckdb/common/vector_operations/general_cast.hpp. '
             'Loup: source/common/vector_operations/unary_executor.loup, source/common/vector_operations/generic_executor.loup. '
             'Flat, constant and dictionary inputs, with and without selection vector; the operator wrappers (standard, '
             'with-validity, generic with data pointer); adds_nulls handling; the struct-based GenericExecutor used by '
             'nested-type functions. '
             'Depends on: E03. '
             'Tests: test/sql/vector_types/struct_vector_types.test_slow, test/sql/vector_types/list_vector_types.test_slow. '
             'Done when: unit tests in tests/unit/vector_operations cover each input vector type with and without NULLs '
             'and selection vectors, and the two vector_types tests pass once E18 functions run on it.'),
            ('E04.4', 'Binary, ternary, senary and septenary executors', F, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/binary_executor.hpp, '
             'src/include/duckdb/common/vector_operations/ternary_executor.hpp, '
             'src/include/duckdb/common/vector_operations/senary_executor.hpp, '
             'src/include/duckdb/common/vector_operations/septenary_executor.hpp. '
             'Loup: source/common/vector_operations/binary_executor.loup (and siblings). '
             'Execute and ExecuteWithNulls over constant/flat/generic combinations, and Select producing true_sel and '
             'false_sel with the exact counts and order upstream gives (filters and joins depend on the order). '
             'Depends on: E03. '
             'Tests: test/sql/function/operator/test_comparison.test, test/sql/conjunction/or_comparison.test. '
             'Done when: unit tests cover every left/right vector-type combination for Execute and Select.'),
            ('E04.5', 'Aggregate executor', F, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/aggregate_executor.hpp. '
             'Loup: source/common/vector_operations/aggregate_executor.loup. '
             'Unary and binary scatter/simple update, the constant-input shortcut (ConstantOperation with a count), '
             'Combine, Finalize, Destroy and the windowed entry points the aggregate functions (E19) and window (E12) use. '
             'Depends on: E03. '
             'Tests: test/sql/aggregate/aggregates/test_sum.test, test/sql/aggregate/aggregates/test_avg.test. '
             'Done when: sum/count/min/max of E19 are written on it and those tests pass.'),
            ('E04.6', 'Comparison, boolean and NULL vector operations', F, 'p1',
             'Upstream: src/common/vector_operations/comparison_operators.cpp, '
             'src/common/vector_operations/boolean_operators.cpp, src/common/vector_operations/null_operations.cpp, '
             'src/common/vector_operations/numeric_inplace_operators.cpp, '
             'src/include/duckdb/common/vector_operations/vector_operations.hpp, '
             'src/include/duckdb/common/operator/comparison_operators.hpp. '
             'Loup: source/common/vector_operations/comparison_operators.loup (and siblings). '
             'Comparison operator structs with the special cases (floats: NaN equal to NaN and greater than everything, '
             'intervals normalised before comparing, string_t prefix fast path), three-valued AND/OR/NOT, IS [NOT] NULL, '
             'AddInPlace. '
             'Depends on: E03. '
             'Tests: test/sql/function/operator/test_comparison.test, test/sql/function/operator/test_conjunction.test, '
             'test/sql/conjunction, test/sql/types/interval/test_interval_comparison.test, test/sql/types/float/nan_aggregate.test. '
             'Done when: those tests pass unchanged.'),
            ('E04.7', 'DISTINCT FROM and nested-type comparisons', F, 'p1',
             'Upstream: src/common/vector_operations/is_distinct_from.cpp. '
             'Loup: source/common/vector_operations/is_distinct_from.loup. '
             'IS [NOT] DISTINCT FROM and the Distinct*/NullsFirst comparisons for every type, including the positional '
             'comparison of STRUCT, LIST and ARRAY values (PositionComparator: definite then final pass, recursion over '
             'children with selection vectors). Ordering of nested values must equal the reference exactly (ORDER BY, '
             'min/max of lists use it). '
             'Depends on: E03. '
             'Tests: test/sql/types/struct/struct_comparison.test, test/sql/types/struct/unnamed_struct_comparison.test, '
             'test/sql/types/list/list_comparison.test, test/sql/types/list/list_comparison.test_slow, '
             'test/sql/join/inner/test_join_is_distinct.test, test/sql/aggregate/distinct/distinct_on_nulls.test. '
             'Done when: those tests pass unchanged.'),
            ('E04.8', 'Vector hashing', F, 'p1',
             'Upstream: src/common/vector_operations/vector_hash.cpp. '
             'Loup: source/common/vector_operations/vector_hash.loup. '
             'Hash and CombineHash for every physical type, nested types hashed element by element, NULL hash constant, '
             'constant/dictionary shortcuts. Values must be bit-identical with the reference: hash() is SQL-visible and '
             'radix partitioning (E04.24) takes partitions from these bits, which decides spill order. '
             'Depends on: E03. '
             'Tests: test/sql/function/generic/hash_func.test. '
             'Done when: hash_func.test passes and a unit test compares 10,000 hashes per type with values taken from '
             'the reference build (E00).'),
            ('E04.9', 'Vector copy, sequences, storage conversion and the cast entry point', F, 'p1',
             'Upstream: src/common/vector_operations/vector_copy.cpp, src/common/vector_operations/generators.cpp, '
             'src/common/vector_operations/vector_storage.cpp, src/common/vector_operations/vector_cast.cpp. '
             'Loup: source/common/vector_operations/vector_copy.loup (and siblings). '
             'VectorOperations::Copy with source/target offsets for nested vectors (list offsets rebased, validity '
             'copied bit-exactly), GenerateSequence, Write/ReadFromStorage, and TryCast/Cast entry points that call the '
             'cast function set (E18). '
             'Depends on: E03. '
             'Tests: test/sql/vector_types. '
             'Done when: unit tests copy every vector type with offsets and selection vectors and compare values.'),
        ]},
        {"key": 'E04.s2', "title": 'Scalar operators: casts and checked arithmetic', "items": [
            ('E04.10', 'Numeric-to-numeric casts', F, 'p1',
             'Upstream: src/include/duckdb/common/operator/numeric_cast.hpp, src/common/operator/cast_operators.cpp, '
             'src/include/duckdb/common/operator/cast_operators.hpp. '
             'Loup: source/common/operator/numeric_cast.loup, source/common/operator/cast_operators.loup. '
             'The bool, int8..int64, uint8..uint64, hugeint, uhugeint, float and double TryCast matrix (first third of '
             'cast_operators.cpp). Out-of-range errors carry the reference text ("Type INT64 with value 3000000000 can\'t '
             'be cast because the value is out of range for the destination type INT32"); float to integer rounds half '
             'away from zero; NaN and infinity rejected. '
             'Depends on: E03. '
             'Tests: test/sql/cast/float_integer_cast.test, test/sql/cast/double_float_cast.test, '
             'test/sql/cast/test_boolean_cast.test, test/sql/cast/boolean_autocast.test, test/sql/types/hugeint, '
             'test/sql/types/uhugeint, test/sql/types/unsigned. '
             'Done when: those tests pass unchanged.'),
            ('E04.11', 'String-to-number parsing casts', F, 'p1',
             'Upstream: src/include/duckdb/common/operator/integer_cast_operator.hpp, '
             'src/include/duckdb/common/operator/double_cast_operator.hpp, src/common/operator/cast_operators.cpp. '
             'Loup: source/common/operator/integer_cast_operator.loup, source/common/operator/double_cast_operator.loup. '
             'VARCHAR to integer types and hugeint (sign, whitespace, exponents, decimal points rounded away, '
             'underscores between digits, 0x/0b prefixes), and VARCHAR to float/double through the number parser of E32. '
             'Error text for invalid input identical ("Could not convert string \'x\' to INT32"). '
             'Depends on: E03, E32. '
             'Tests: test/sql/cast/string_to_integer_decimal_cast.test, test/sql/cast/string_to_integer_exponent_cast.test, '
             'test/sql/cast/test_exponent_in_cast.test, test/sql/cast/test_try_cast.test, test/sql/cast/test_string_cast.test. '
             'Done when: those tests pass unchanged.'),
            ('E04.12', 'Decimal casts', F, 'p1',
             'Upstream: src/include/duckdb/common/operator/decimal_cast_operators.hpp, src/common/operator/cast_operators.cpp. '
             'Loup: source/common/operator/decimal_cast_operators.loup. '
             'Decimal to and from every numeric type and VARCHAR (the decimal sections of cast_operators.cpp): width and '
             'scale overflow errors, rounding half away from zero when scale drops, the exact power-of-ten tables, and '
             'decimal to double that rounds like the reference (divide, not multiply by the inverse). '
             'Depends on: E03. '
             'Tests: test/sql/cast/decimal_cast.test, test/sql/cast/decimal_float_cast.test, '
             'test/sql/cast/decimal_integer_cast.test, test/sql/cast/float_decimal_cast.test, test/sql/types/decimal. '
             'Done when: those tests pass unchanged.'),
            ('E04.13', 'Temporal, UUID, blob, bit and geometry scalar casts', F, 'p1',
             'Upstream: src/common/operator/cast_operators.cpp. '
             'Loup: source/common/operator/cast_operators.loup. '
             'The remaining sections of cast_operators.cpp: date/time/time_ns/timetz/timestamp (s, ms, us, ns, tz) to '
             'each other and from VARCHAR (through E03 date/time parsers), interval, blob and bit to/from VARCHAR, UUID '
             'to/from VARCHAR and BLOB, pointer and geometry casts. The single upstream file (2,976 lines) is split over '
             'E04.10 to E04.13 by section; this item finishes it. '
             'Depends on: E03. '
             'Tests: test/sql/cast/timestamp_casts.test, test/sql/cast/timestamp_date_cast.test, '
             'test/sql/cast/test_bit_cast.test, test/sql/cast/test_string_binary_cast.test, test/sql/types/test_date_cast.test, '
             'test/sql/types/uuid. '
             'Done when: those tests pass unchanged.'),
            ('E04.14', 'Values to VARCHAR', F, 'p1',
             'Upstream: src/common/operator/string_cast.cpp, src/common/operator/convert_to_string.cpp, '
             'src/include/duckdb/common/operator/string_cast.hpp, src/include/duckdb/common/operator/convert_to_string.hpp. '
             'Loup: source/common/operator/string_cast.loup. '
             'StringCast for every scalar type: integers, hugeint, floats (shortest round-trip text from E32), decimals at '
             'their scale, dates and timestamps (BC years, infinity), intervals, blobs (\\xAA escapes), bits, UUIDs. Every '
             'result printed by the test suite goes through it, byte for byte. '
             'Depends on: E03, E32. '
             'Tests: test/sql/cast/test_string_cast.test, test/sql/types/float, test/sql/types/interval, test/sql/types/blob. '
             'Done when: those tests pass unchanged.'),
            ('E04.15', 'Checked arithmetic operators', F, 'p1',
             'Upstream: src/include/duckdb/common/operator/add.hpp, '
             'src/include/duckdb/common/operator/subtract.hpp, '
             'src/include/duckdb/common/operator/multiply.hpp, '
             'src/include/duckdb/common/operator/numeric_binary_operators.hpp, '
             'src/include/duckdb/common/operator/abs.hpp, src/include/duckdb/common/operator/negate.hpp, '
             'src/include/duckdb/common/operator/constant_operators.hpp, '
             'src/include/duckdb/common/operator/aggregate_operators.hpp, '
             'src/include/duckdb/common/operator/interpolate.hpp. Loup: source/common/operator/add.loup (and '
             'siblings). TryAdd/TrySubtract/TryMultiply for every integer width with the reference overflow '
             'text ("Overflow in addition of INT32 (2147483647 + 1)!"), hugeint/uhugeint, date/time/interval '
             'arithmetic, decimal add with width checks, abs/negate overflow. Loup integer arithmetic is '
             'checked: use explicit wrapping/overflow primitives, never rely on a trap. The function '
             'registrations (arithmetic.cpp) are E18. Depends on: E03, E18. Tests: test/sql/overflow, '
             'test/sql/function/operator/test_arithmetic.test, '
             'test/sql/function/operator/test_arithmetic_sqllogic.test, '
             'test/sql/function/operator/test_division_overflow.test, '
             'test/sql/function/operator/test_date_arithmetic.test. Done when: those tests pass unchanged.'),
        ]},
        {"key": 'E04.s3', "title": 'Row layout: TupleDataCollection', "items": [
            ('E04.16', 'Design: row format, heap pointers and pinning in Loup', T, 'p1',
             'Upstream: src/include/duckdb/common/types/row/. '
             'Loup: source/common/types/row/. '
             'Rows are bytes in buffer-managed blocks: fixed-size part with validity bytes, column values, aggregate '
             'states and a heap pointer; strings and nested values live in heap blocks and rows store raw pointers that '
             'are recomputed when a heap block is pinned at a new address (RecomputeHeapPointers). Decide the Loup '
             'representation (byte buffers from the buffer manager, typed loads/stores at offsets, pointers as addresses '
             'or as block/offset pairs), alignment, and who owns pins, so that spilling and reloading work. '
             'Depends on: E01, E13. '
             'Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. '
             'Done when: the representation is fixed in the module header of tuple_data_layout.loup and E04.17 to E04.24 '
             'follow it.'),
            ('E04.17', 'TupleDataLayout, states, segments and iterator', F, 'p1',
             'Upstream: src/common/types/row/tuple_data_layout.cpp, src/include/duckdb/common/types/row/tuple_data_states.hpp, '
             'src/common/types/row/tuple_data_segment.cpp, src/common/types/row/tuple_data_iterator.cpp. '
             'Loup: source/common/types/row/tuple_data_layout.loup (and siblings). '
             'Column offsets and widths, validity bytes, aggregate state offsets, all-constant/heap flags, sort-key '
             'layouts (SortKeyType); chunk parts, segments and the chunk iterator. '
             'Depends on: E03. '
             'Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. '
             'Done when: unit tests in tests/unit/row check offsets for every type mix against the reference layout.'),
            ('E04.18', 'TupleDataAllocator', F, 'p1',
             'Upstream: src/common/types/row/tuple_data_allocator.cpp. '
             'Loup: source/common/types/row/tuple_data_allocator.loup. '
             'Row and heap blocks through the buffer manager, Build/BuildChunkPart (how many rows fit, heap overflow '
             'into new blocks), pin properties (keep everything pinned, unpin after done, destroy after done), '
             'heap-pointer recomputation, handle release, partition index tagging. '
             'Depends on: E13. '
             'Tests: test/sql/aggregate/aggregates/test_aggregate_types.test. '
             'Done when: unit tests append past several blocks with large strings, unpin, re-pin elsewhere and read back.'),
            ('E04.19', 'TupleDataCollection: append, scan, combine', F, 'p1',
             'Upstream: src/common/types/row/tuple_data_collection.cpp. '
             'Loup: source/common/types/row/tuple_data_collection.loup. '
             'Append from DataChunks and unified formats, chunk states, cached cast vectors, Combine, Reset, parallel '
             'and sequential scans, Seek/FetchChunk, CopyRows and the Verify routines. '
             'Depends on: E03, E13. '
             'Tests: test/sql/aggregate/group/test_group_by.test. '
             'Done when: unit tests round-trip every LogicalType through append and scan.'),
            ('E04.20', 'Scatter and gather: fixed-size, strings and sort keys', F, 'p1',
             'Upstream: src/common/types/row/tuple_data_scatter_gather.cpp. '
             'Loup: source/common/types/row/tuple_data_scatter_gather.loup. '
             'Heap size computation for strings, Scatter/Gather for fixed-size types and VARCHAR (inline strings stay '
             'inline, long strings copied to the heap), validity initialisation, sort-key scatter and gather '
             '(the first half of the file). '
             'Depends on: E03. '
             'Tests: test/sql/join/inner/test_join_types.test_slow. '
             'Done when: unit tests scatter and gather every fixed-size type and strings across block boundaries.'),
            ('E04.21', 'Scatter and gather: nested types within collections', F, 'p1',
             'Upstream: src/common/types/row/tuple_data_scatter_gather.cpp. '
             'Loup: source/common/types/row/tuple_data_scatter_gather.loup. '
             'STRUCT, LIST, ARRAY and MAP rows: within-collection heap sizes, list/array scatter with child validity, '
             'structs nested in lists, collection-in-collection, the cast-to-array gathers. The upstream file is one '
             'unit of 1,966 lines split over E04.20 and this item. '
             'Depends on: E03. '
             'Tests: test/sql/types/nested/list, test/sql/types/nested/array, test/sql/types/nested/map. '
             'Done when: grouping and joining on nested keys of those tests give reference results.'),
            ('E04.22', 'RowMatcher and row aggregate operations', F, 'p1',
             'Upstream: src/common/row_operations/row_matcher.cpp, src/common/row_operations/row_aggregate.cpp, '
             'src/include/duckdb/common/row_operations/row_operations.hpp. '
             'Loup: source/common/row_operations/row_matcher.loup, source/common/row_operations/row_aggregate.loup. '
             'Row-against-vector key matching for every comparison (equal, not distinct, ordering for range joins) '
             'including nested types through VectorOperations, with no-match selection output; initialise, update, '
             'combine, finalize and destroy aggregate states stored in rows. '
             'Depends on: E03. '
             'Tests: test/sql/join/inner/test_join_is_distinct.test, test/sql/aggregate/distinct/test_distinct.test. '
             'Done when: unit tests compare RowMatcher with E04.6/E04.7 results on random data of every type.'),
            ('E04.23', 'Block iterator over row blocks', F, 'p2',
             'Upstream: src/include/duckdb/common/types/row/block_iterator.hpp. '
             'Loup: source/common/types/row/block_iterator.loup. '
             'Random-access iterator over in-memory and external (spilled) row blocks used by the sorted-run merger '
             '(E12) and the piecewise merge and ASOF joins (E11). '
             'Depends on: E13. '
             'Tests: test/sql/join/asof/test_asof_join.test. '
             'Done when: E12 sorted runs iterate with it.'),
            ('E04.24', 'PartitionedTupleData and radix partitioning', F, 'p1',
             'Upstream: src/common/types/row/partitioned_tuple_data.cpp, src/common/radix_partitioning.cpp. '
             'Loup: source/common/types/row/partitioned_tuple_data.loup, source/common/radix_partitioning.loup. '
             'Radix bits taken from the hash (E04.8) in the same bit positions as upstream, partition selection '
             'vectors, the fixed-size partition map, Repartition to more bits, RadixPartitionedColumnData and '
             'RadixPartitionedTupleData. '
             'Depends on: E03, E13. '
             'Tests: test/sql/aggregate/group/test_group_by_large_string.test. '
             'Done when: hash aggregate (E10) and hash join (E11) partition with it and unit tests check that '
             'repartitioning keeps every row.'),
        ]},
        {"key": 'E04.s4', "title": 'Columnar collections', "items": [
            ('E04.25', 'ColumnDataAllocator, segments and scan states', F, 'p1',
             'Upstream: src/common/types/column/column_data_allocator.cpp, '
             'src/common/types/column/column_data_collection_segment.cpp, '
             'src/include/duckdb/common/types/column/column_data_scan_states.hpp, '
             'src/include/duckdb/common/types/column/column_data_collection_iterators.hpp. '
             'Loup: source/common/types/column/column_data_allocator.loup (and siblings). '
             'Buffer-manager, in-memory and arena allocators, block metadata, string pointer swizzling and '
             'unswizzling, vector metadata chains per column, scan states and chunk/row iterators. '
             'Depends on: E03, E13. '
             'Tests: test/sql/settings/block_allocator_memory.test. '
             'Done when: unit tests append and scan through each allocator type.'),
            ('E04.26', 'ColumnDataCollection', F, 'p1',
             'Upstream: src/common/types/column/column_data_collection.cpp. '
             'Loup: source/common/types/column/column_data_collection.loup. '
             'Append with per-type copy functions (nested types, strings into the heap), scans (parallel, with column '
             'projection), Combine, FetchChunk, ResultEquals, Serialize/Deserialize, ToString. Used for materialised '
             'results, CTEs, window buffers and the sqllogictest runner itself. '
             'Depends on: E02, E03. '
             'Tests: test/sql/cte/materialized/materialized_cte_prepared.test. '
             'Done when: materialised query results (E24) are stored in it and unit tests round-trip every type.'),
            ('E04.27', 'ColumnDataConsumer, PartitionedColumnData and BatchedDataCollection', F, 'p1',
             'Upstream: src/common/types/column/column_data_consumer.cpp, '
             'src/common/types/column/partitioned_column_data.cpp, src/common/types/batched_data_collection.cpp. '
             'Loup: source/common/types/column/column_data_consumer.loup (and siblings). '
             'Consuming scans that free blocks as they go (used by hash join probe side), hash/radix partitioned '
             'columnar buffers (partitioned COPY, E21), batch-indexed collections for order-preserving inserts and '
             'batched results. '
             'Depends on: E03, E13. '
             'Tests: test/sql/copy/partitioned/hive_partitioned_write.test, test/sql/insert/insert_non_order_preserving.test_slow. '
             'Done when: E11 and E21 use them.'),
            ('E04.28', 'ColumnDataCollection as a runtime table (ask A1)', T, 'p2',
             'Upstream: src/include/duckdb/common/types/column/. '
             'Loup: source/common/types/column/runtime_table.loup. '
             'Expose a ColumnDataCollection as a Loup runtime table and build one from a runtime table without '
             'copying the columns whose layouts agree (fixed-width, validity, Utf8View strings). This is what E27 '
             'returns as a query result. Depends on ask A1. '
             'Depends on: E03, E27. '
             'Tests: test/sql/types/test_all_types.test_slow. '
             'Done when: every type of test_all_types round-trips through a runtime table.'),
            ('E04.29', 'If ask A6 is declined: kernels and collections over E03 buffers', T, 'p3',
             'Upstream: src/include/duckdb/common/types/column/. '
             'Loup: source/common/vector_operations/, source/common/types/column/. '
             'Write the unified-format view of E04.2 over the vector buffers E03 then owns (source/lib fallback of '
             'E03), and drop E04.28. '
             'Depends on: E03. '
             'Tests: test/sql/vector_types. '
             'Done when: E04.3 to E04.9 pass their tests on E03 buffers.'),
        ]},
        {"key": 'E04.s5', "title": 'Sort primitives and sort keys', "items": [
            ('E04.30', 'pdqsort in Loup (replaces third_party/pdqsort)', F, 'p2',
             'Upstream: third_party/pdqsort/. '
             'Loup: source/lib/pdqsort/pdqsort.loup. '
             'pdqsort_branchless as used by src/common/sort/sorted_run_merger.cpp: same partitioning scheme, insertion '
             'sort threshold and pattern-defeating shuffles, so that equal keys end in the same order as in the '
             'reference. '
             'Depends on: E03. '
             'Tests: test/sql/order/test_order_by.test. '
             'Done when: a property test sorts random arrays identically to the C++ original (fixtures from the '
             'reference build) and E12 uses it.'),
            ('E04.31', 'ska_sort radix sort in Loup (replaces third_party/ska_sort)', F, 'p2',
             'Upstream: third_party/ska_sort/. '
             'Loup: source/lib/ska_sort/ska_sort.loup. '
             'In-place MSD radix sort over fixed-size sort keys with the key-extraction callback sorted_run.cpp '
             'passes (byte width, skippable bytes, interruption check) and its fallback to comparison sort for small '
             'ranges. '
             'Depends on: E03. '
             'Tests: test/sql/order/test_order_large.test, test/sql/order/order_parallel_many_ties.test_slow. '
             'Done when: E12 sorted runs use it and the order of equal keys matches the reference fixtures.'),
            ('E04.32', 'vergesort in Loup (replaces third_party/vergesort)', F, 'p2',
             'Upstream: third_party/vergesort/. '
             'Loup: source/lib/vergesort/vergesort.loup. '
             'Run detection over presorted input with the quicksort/insertion-sort fallbacks of detail/, as used by '
             'sorted_run.cpp and sorted_run_merger.cpp. '
             'Depends on: E03. '
             'Tests: test/sql/order/test_order_by.test. '
             'Done when: E12 uses it and the reference fixtures sort identically.'),
            ('E04.33', 'Sort key types for the row format', F, 'p1',
             'Upstream: src/include/duckdb/common/sorting/sort_key.hpp, '
             'src/include/duckdb/common/sorting/sort_projection_column.hpp. '
             'Loup: source/common/sorting/sort_key.loup. '
             'Fixed-size sort keys (8, 16, 24 and 32 bytes) and variable-size keys with payload pointers, their '
             'comparison and the SortKeyType dispatch used by TupleData sort-key scatter (E04.20) and sorted runs (E12). '
             'Depends on: E03. '
             'Tests: test/sql/order/test_order_by.test. '
             'Done when: unit tests order random keys of each type like memcmp on the reference bytes.'),
            ('E04.34', 'create_sort_key encoding and decoding', F, 'p1',
             'Upstream: src/function/scalar/create_sort_key.cpp. '
             'Loup: source/function/scalar/create_sort_key.loup. '
             'Byte-comparable keys for every type (DESC inverts bytes, NULLS FIRST/LAST marker bytes, strings with '
             'escaping and terminator, nested types with list delimiters), the decoder back to values, and the '
             'create_sort_key() SQL function; used by sort, window, list_sort and arg_min/arg_max(N). Keys must be '
             'byte-identical to the reference (they are SQL-visible as BLOBs). '
             'Depends on: E03, E18. '
             'Tests: test/sql/function/blob/create_sort_key.test. '
             'Done when: create_sort_key.test passes unchanged.'),
        ]},
        {"key": 'E04.s6', "title": 'Unit tests, sweeps and performance', "items": [
            ('E04.35', 'Unit tests: executors and vector operations', T, 'p1',
             'Upstream: src/include/duckdb/common/vector_operations/. '
             'Loup: tests/unit/vector_operations/. '
             'Each executor and vector operation over flat, constant, dictionary and sequence inputs, with and without '
             'selection vectors and NULLs, and every TRY path; run interpreted and native. '
             'Depends on: E00. '
             'Tests: test/sql/vector_types. '
             'Done when: tests/unit/vector_operations passes on both lanes.'),
            ('E04.36', 'Unit tests: row and column collections', T, 'p1',
             'Upstream: src/include/duckdb/common/types/row/, src/include/duckdb/common/types/column/. '
             'Loup: tests/unit/row/, tests/unit/column/. '
             'Round-trip of every LogicalType (incl. nested and long strings) through TupleDataCollection and '
             'ColumnDataCollection, spilling under a small memory_limit and reading back, partition and repartition '
             'invariants, RowMatcher against VectorOperations on the same data. '
             'Depends on: E00, E13. '
             'Tests: test/sql/types/test_all_types.test_slow. '
             'Done when: tests/unit/row and tests/unit/column pass on both lanes.'),
            ('E04.37', 'Sweep: kernel-level suites pass unchanged', T, 'p1',
             'Upstream: src/common/vector_operations/. '
             'Loup: source/common/vector_operations/. '
             'test/sql/overflow (7 files), test/sql/conjunction (2), test/sql/vector_types (2), '
             'test/sql/function/operator (9) and the scalar-cast files of test/sql/cast (30, shared with E18). '
             'Depends on: E09, E18. '
             'Tests: test/sql/overflow, test/sql/conjunction, test/sql/vector_types, test/sql/function/operator, test/sql/cast. '
             'Done when: every file in those directories that the reference passes, passes.'),
            ('E04.38', 'Performance: kernels against the reference', T, 'p2',
             'Upstream: src/common/vector_operations/, src/common/operator/. '
             'Loup: source/common/vector_operations/. '
             'Run with the benchmark runner (E35) against reference DuckDB v1.5.6, same machine and threads. '
             'Depends on: E35. '
             'Tests: benchmark/micro/arithmetic/multiplications.benchmark, benchmark/micro/nulls/no_nulls_addition.benchmark, '
             'benchmark/micro/nulls/null_addition.benchmark, benchmark/micro/cast/cast_int32_int64.benchmark, '
             'benchmark/micro/cast/cast_string_int.benchmark, benchmark/micro/cast/cast_double_string.benchmark, '
             'benchmark/micro/cast/cast_decimal_double_1.benchmark, benchmark/micro/filter/choose_correct_filter_function.benchmark. '
             'Done when: each benchmark is within 2x of the reference (proposed factor) and recorded in tests/compat/perf.'),
            ('E04.39', 'Performance and leak check: row and column collections', T, 'p2',
             'Upstream: src/common/types/row/, src/common/types/column/. '
             'Loup: source/common/types/row/. '
             'Collection throughput under aggregation, join and result collection, and a native leak check (tools/leakcheck, '
             'E35) of 100,000 append/scan/spill/destroy cycles. '
             'Depends on: E10, E11, E35. '
             'Tests: benchmark/micro/groupby-parallel/many_groups_large_values.benchmark, '
             'benchmark/micro/join/hashjoin_highcardinality.benchmark, '
             'benchmark/micro/result_collection/batched_stream_query.benchmark. '
             'Done when: within 2x of the reference on those benchmarks and no memory growth across the cycles.'),
        ]},
    ],
}
