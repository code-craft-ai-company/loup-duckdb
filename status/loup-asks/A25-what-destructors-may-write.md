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

## Two costs of the runtime seen in the same profile (main f17bc6479, 168.8 G instructions)

1. The result of a virtual call of a `void` method goes to `__loup_runtime_any_release`, and so does that of a method
   whose name another class gives to one that returns a value (`reset`, `update`). It is always 0, which costs about 140
   instructions: `any_is_box`, the counted-value registry, the value-object registry. 16 million calls, 1.4 %; with
   be28d835a it was 4.6 million. **What we ask:** no release of what a `void` method answers, or at least
   `if (word == 0) { return 0; }` first in `any_release` and `any_drop_value`.
2. The table of kept registry leaves (`__loup_runtime_regc_tab`, 64 a registry) covers 1 MiB of addresses. Our objects lie
   further apart: 10.1 of 82 million look-ups walk the three levels, 1.0 %. **What we ask:** 1,024 leaves a registry.

With both changes TPC-DS takes 162.4 G instructions (3.8 % fewer).

3. The short ways of `loup_arc_alloc` and `loup_arc_release` are for programs without the object registry. One field of
   type `Any` anywhere turns it on, and then each object takes `arc_alloc_full`, `arc_release_full` and two calls for its
   bit. **What we ask:** where the leaf of the address is a kept one, set and clear the bit in place. A program that makes
   200,000 pairs of objects and asks them for their class: 259 M instructions in place of 308 M.
