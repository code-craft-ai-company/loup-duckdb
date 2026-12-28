# The ART index (E17.1)

`source/execution/index/art/` works on the bytes that upstream has, as they go to the file as they are.

- **A node is an `int`**: upstream's `IndexPointer` with the kind of the node and the gate bit in the highest byte,
  then the offset and the number of the buffer. 0 is no node. A row id can be in it itself (`NODE_TYPE_LEAF_INLINED`).
- **`Node &` is a place**: the address of the 8 bytes that hold the node, which are the slot of a child in its parent,
  or one of five cells of the `ArtMemory` (the root, and places for nodes that have none yet). What replaces a node
  writes to the place, so a grown or shrunk node needs nobody to tell its parent.
- **Node structs are offsets.** There are no typed views: `node.loup` reads and writes the counts, keys and children
  of Node4 to Node256 and of the leaves at their places in the segment. Upstream's templates over the kinds of nodes
  are functions with a branch for each kind.
- **Segments** come from nine `FixedSizeAllocator`s, one for each size. A segment is known by its pointer; its address
  is only good while its buffer is in memory. A buffer comes from the file when it is first asked for, as a copy, and
  is pinned from then on until it is released.
- **The order of the buffers** shows in the file and decides which one is filled next. Upstream has them in hash
  tables, so `fixed_size_allocator.loup` walks them in the order of the reference build (`common.unordered_order`).
- **Building** (`art_builder.loup`) and **merging** (`art_merger.loup`) keep what is left to do in lists instead of
  recursion.
- **Locks.** All work on a tree is done under the lock of its `BoundIndex` (upstream's `IndexLock`); a scan takes it
  for each call.
