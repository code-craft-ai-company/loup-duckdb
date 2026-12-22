# Ownership (E02.1)

Loup objects are counted references. That covers most of upstream's pointers without a word:

| Upstream | Here |
| --- | --- |
| `unique_ptr<T>`, `shared_ptr<T>`, `buffer_ptr<T>` | a reference `T`, or `T?` where it can be null |
| `std::move(p)` of a `unique_ptr` | pass the reference; set the field to `None` where the old owner reads it again |
| `optional_ptr<T>` | `T?` |
| `reference<T>`, `T &` | `T` |
| `weak_ptr<T>` | an id looked up in the owner, or a field that the owner clears |
| `data_ptr_t` | an address (`int`) with its owner kept alive next to it (docs/design/memory.md) |
| `Cast<T>()` | `x as T`, bound to a name of its own |
| `Copy()` | a method `copy`; values that never change (`LogicalType`, `Value`) are shared instead |

**Cycles are never collected**, so every pointer to a parent needs an owner who cuts it. Rules, with one example each:

- *Catalog*: a `CatalogEntry` points to its set, a set to its catalog. The catalog clears its sets when the database
  closes, and an entry's `parent`/`child` version chain is cut by the clean-up of old versions, as upstream does.
- *Planner*: a `Binder` holds its parent; the parent does not hold the child, it only calls it. Bound column references
  name tables by index (`ColumnBinding`), never by pointer, so plans have no cycles.
- *Execution*: a `Pipeline` holds its `Executor` in upstream. Here the executor owns the pipelines, and
  `Executor.reset`, which ends every query, clears them. Global and local states belong to the operator call that made
  them.

What a destructor does upstream (unpin a block, close a file, free a buffer) goes into `finalize()` (`implements
Finalizable`), which runs at the last reference. Where the moment matters (a lock guard, an appender) there is a method
that is called in a `finally`.

A struct (`struct`) is a value that is copied; use it only for small results of two or three numbers. Lists and strings
are values as well: a list in a field is changed only by a method of the object that has it.
