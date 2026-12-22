# Vectors and chunks (E03.1)

A `Vector` is an object, its values are raw memory in upstream's layout (values.md). Upstream's classes keep their names
and their jobs, one Loup class each: `Vector`, `DataChunk`, `ValidityMask`, `SelectionVector`, `VectorBuffer` and its
kinds, `VectorCache`, `UnifiedVectorFormat`.

## Forms

| Form | Data | Next to it |
| --- | --- | --- |
| flat | address of `capacity` values | validity; for VARCHAR a `VectorStringBuffer`, for nested types their children |
| constant | address of one value | validity of row 0 |
| dictionary | the child's data | selection vector, child, size and id of the dictionary |
| sequence | start, increment and count, as three INT64 | |
| FSST | compressed `string_t` | decoder and count (E14) |

## Decisions

- **Who owns memory.** A buffer object (`VectorBuffer`) owns an `AllocatedData`, or a pin of the buffer manager (E13),
  or one day a column of the runtime. Vectors share buffer objects by reference: `Reference`, `Slice` and a dictionary
  copy no value. The memory goes back with the last reference. `Vector.data` is only the address; the vector's
  `buffer` and `auxiliary` keep it alive.
- **Pointers inside, index and offset at the boundary.** A long string holds the address of its text, as in upstream;
  Arrow has a buffer number and an offset there. Row layouts (E04), blocks and FSST swizzle addresses the way upstream
  does, and an index would cost a lookup per string. Converting to Arrow (E27) or to a table of the runtime rewrites the
  16 bytes of long strings and shares everything else.
- **Validity** is Arrow's bitmap: 64-bit words, bit set = valid, absent as long as everything is valid. A mask object
  has the address of its words and the owner. Loops test whole words first (all valid, none valid) and take the address
  of the words, not the mask object.
- **Selection vectors** are 32-bit row numbers. An unset one stands for 0, 1, 2, ...: address 0, and loops with a
  selection come in two forms or go through `selected(sel, i)`. A constant vector's selection is a shared block of 2,048
  zeros.
- **Lists** are offset and length, 64 bits each (Arrow's LargeListView), over one child vector that grows on its own.
  Structs and arrays have children and no data of their own.
- **Changing a shared buffer.** Upstream leaves this to the caller, and so do we: who writes into a vector has made it
  or has reset it from its cache. `VectorCache.resetFromCache` gives a vector its first buffers back, so an operator
  allocates once and not per chunk.
- **Capacity** is 2,048 rows (STANDARD_VECTOR_SIZE); `Vector.resize` doubles where a caller needs more (lists, joins
  over nested values).
- **Objects per vector, none per row.** Making a flat vector costs three objects and one block, about 0.3 us, which is
  0.15 ns for each of 2,048 rows. A kernel takes addresses and a count, and is chosen once per vector (templates.md).
- **Verification** (`Vector::Verify`) is a function of its own that debug configurations and tests call; the scripted
  lane checks every access to a buffer besides.

## The columnar package of the runtime (asks A1 and A6)

Flat fixed-width data, validity, list views and struct children above *are* the Arrow layout. So there is no adapter
between the engine's loops and the memory: what E03.3 calls the adapter is `source/lib/columnar/`, which turns a chunk
into Arrow-shaped columns and back, and lends or borrows buffers through an owner object. When the runtime has tables,
their buffers get such an owner (E03.4) and nothing else changes. Constant, dictionary, sequence and FSST vectors are
made flat, or a dictionary array, on the way out.
