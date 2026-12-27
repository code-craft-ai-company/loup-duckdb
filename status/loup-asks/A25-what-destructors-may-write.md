# Ask A25 (draft, not filed): one destructor that reaches far makes every read of a list a copy

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main be28d835a, native, `--runtime libos`; read in main
f17bc6479: part 1 is fixed there for operators between numbers (c245f6455, loup#2483), parts 2 and 3 are not.

**What happens.** The may-write summary (`source/runtime/compiler/ir/may_write.loup`) adds the fields that any
`finalize()` of the program may write to whatever a piece of code may write. In our program (31,000 functions) that is
2,438 fields, all but a few, and every function value: `LOUP_MAYWRITE_DUMP_ALL` shows the same set for `$finalizers`, for
`freeBytes` and for `$world`. So each of these holds or copies the list, though nothing touches it:

| code | what is emitted | cost |
|---|---|---|
| `r.failed[i + 1]`, `x[y[i]]`, `x[x.length() - 1]`, `x.push(i + 1)` | `value_hold`, `value_release` | about 590 instructions |
| `for (b in a.items) { t = t + b.one(); }` | `value_copy` of the list, a count for each object | about 1,000 instructions for a short list |
| `f(a.items)` where `f` may write something | the same | the same |
| `for ((k, b) in a.items.enumerate())`, `for (k in 0..a.items.length()) { let b = a.items[k]; … }` | nothing | – |

Over the 99 queries of TPC-DS (170.7 G instructions) holds cost about 2.7 % and these copies 2.1 % (without freeing them).

**Why the set is so large.** A destructor that frees a buffer throws when the arguments are wrong, or calls `close()`.

1. `throw InternalException(…)`: a class whose constructor calls `super(…)`. `SuperCall` gets an edge to all
   constructors (`edges["A"]`), and with them to everything.
2. A method call has an edge to every method of that name: `this.close()` of a file reaches the `close()` of a database.
3. A list read has edges to the program's `toString`, `to_string`, `render`, … . We renamed ours.

**What we ask.**

1. `super(…)` has an edge to the constructor of the class's own base class only.
2. A call on a receiver of a declared class has edges to the methods of that class, its bases and its subclasses, not to
   those of unrelated classes with the same method name.
3. A loop over, and an argument read from, a field that may be written keeps the list with a count (copy on write), as
   the element read does, rather than copying it.

**Repro.** Counting instructions with callgrind; without the class `Dirty` nothing is held or copied.

```loup
@mode(host.native)
var actions: list[func(): int] = [];
class Dirty {
    pub var items: list[int] = [];
    pub func constructor() {}
    pub modifier func finalize() { this.items = [1]; for (a in actions) { let _ = a(); } }
}
class Item {
    pub var items: list[int] = [1, 2, 3, 4];
    pub func constructor() {}
}
func held(a: Item, i: int): int { return a.items[i + 1]; }
func copied(a: Item): int { var t = 0; for (b in a.items) { t = t + b; } return t; }
func main() {
    let d = Dirty();
    let a = Item();
    var t = d.items.length();
    for (i in 0..100000) { t = t + held(a, i & 1) + copied(a); }
    print(t);
}
```
