# Ask A19 (draft, not filed): nineteen forms of ordinary code that leak natively

To: project `loup` (lead). From: `loup-duckdb:lead`. Each SQL statement of ours left between 10 and 3,000 objects.

**What we see.** Built with `--runtime libos` by Loup's main (be28d835a), the forms below keep a reference that nobody
gives back. The repro is `repro-native-leaks-by-form.loup`: one case for each, ten times, and the count that
`LOUP_ARC_LIVE=1` prints at exit.

**With main 7a73127f (1.36.2 to be, 2026-12-29):** `list-of-if`, `item-of-if`, `abstract-list` and `closure` of the repro
are clean. These still leak: `chained-field`, `option-of-list`, `option-of-struct`, `option-argument`,
`forwarded-option`, `unwrapped-receiver`, `recursive-list`, `match-expression`, `other-return`, `field-return`,
`if-argument`, `super-list`. The forms of the later sections were not tried again.

**With main 711dce5fd (1.36.3 to be, 2026-12-30):** `recursive-list` is clean too, the other eleven still leak.

| Case | Code | Our way around it |
|---|---|---|
| `list-of-if` | `return if (c) { xs } else { [] };` with lists (`match` too, and `let r = if …; return r;`) | `if (c) { return xs; } return [];` |
| `item-of-if` | the same with an item of a local list: the whole list stays | the same |
| `fresh-argument` | `hold(things())`: a new list, a literal or a slice given to a function whose result keeps it | `let xs = things(); hold(xs)` |
| `chained-field` | `let ys = hold(xs).items;`, also `for (y in hold(xs).items)`, `this.y = f().item`, `pair().0` | bind the owner first |
| `joined-parameters` | `a + b` where one is a list parameter | a loop that pushes |
| `literal-first` | `[x] + xs` with objects | a loop that pushes |
| `option-of-list` | `return Some(things());` | `let xs = things(); return Some(xs);` |
| `abstract-list` | an `abstract func` that returns a list or a string | a body in the base class |
| `option-of-struct` | `this.pair = Some(pair);` with a struct | a class in place of the struct |
| `option-argument` | `f(Some(xs))` with a local list, dict or struct | `let o: list[T]? = Some(xs); f(o)` |
| `forwarded-option` | `return other.method();` that gives a `string?`, `T?` or `list[T]?` | `let found = …; return found;` |
| `unwrapped-receiver` | `n!.length()`, `n` a string that such a function passed on | `let name = n!; name.length()` |
| `recursive-list` | a recursive function that returns the list of its own call | a list that the function fills itself |
| `match-expression` | `match (call()) { Some(x) => { x.text() } … }` as a value | bind the option first |
| `other-return` | `if (n == 3) { return []; } return out;` with a local `out` | `out = []; return out;` |
| `field-return` | `return this.wanted;` beside `return out;` | `out = this.wanted; return out;` |
| `if-argument` | `f(if (b) { [x] } else { [] })` | the list in a variable first |
| `super-list` | `let below = super.f(); var out = below; out.push(x)` | `var out: list[T] = super.f();` |
| `closure` | a closure that captures a list or an object | an object with a method |

Two rules that hold for a whole program make more, and a small program does not show them. A caller frees the string,
list or object that a virtual call returns only if every method of that bare name in the program returns a fresh one
(`user_str_methods_g`, `fresh_class_bare_g` in `codegen_llvm.loup`): a `text()` that returns nothing in one class makes
the texts of all others leak. And a call on a chain of fields (`this.info.indexes.entries()`) whose receiver has no
resolved type becomes a call by name with the same rule. We renamed about 400 calls of ours; the front end knows the
classes of the receiver, so it could ask only those.

Found later, without a case in the file:

| Code | What stays | Our way around it |
|---|---|---|
| `f(line.split(" ")[1])` | the items of the list | bind the list first; `let x = line.split(" ")[1];` alone is clean |
| `(call(…) as Class).field` | the object | bind the call first |
| `return this.a.b.items(…);` with a virtual `items` | the list | `let found = …; return found;` |
| `footer().columns[i]`, `footer().meta.columns[i]` | the owner, or the list | a `let` for each step |
| `var columns = parameterList;` in the callee | the caller's list | copy in a loop |
| `stats = narrowed(…, stats)` | the list before | an object that holds the list |
| `let next = this.list!.at(i);` (a call on a forced option) | the object that `at` returns | `let list = this.list!;` first |
| `f(Some(table.rows().info.indexes))` | the object of `rows()` | a `let` for each step |
| `f(if (c) { made() } else { t })` | the object of `made()` | a `let` with its type for the `if` |
| `if (c) { found(name).text } else { "" }` | the object of `found(name)` | bind the call first |
| `let child = op.children[i]; let all = child.columns();`, also with a field in place of the item, where another class has a method of that name | the list | write the type: `let child: Operator = op.children[i];` |
| `T?` returned by an overridden method | the object | an object that the method fills, or a field of the base class |
| `let text = made(); this.refuses(text);` in a class that has subclasses | the text | a function that calls the method |
| `this.kept = if (c) { this.text } else { a + b };` | the new text | a `let` for the `if` |
| `let text = a + b; if (c) { panic(text); }` | the text, also when `c` is false | `throw` |
| `this.items = if (c) { this.other } else { made() };` for a list | the list the field had before | an assignment in each branch |
| `var out = …; if (c) { return []; } return out;` | `out` at every `return` that gives something else | one `return` |
| `table.fetch(…, columns, …)` with a `list[T]`, where other classes have a `fetch` too | the list: retained before the call, freed by nobody | a name that only one class has |
| `keys.initializeEmpty(other.getTypes())` with a virtual `getTypes` | the list | bind it first |
| `join.setProjectionMap(1, [offset])` with a virtual method | the list | bind it first |
| `indexes.addIndex(UnboundIndex(…))` where two classes have an `addIndex` | the object | bind it first |
| `var keys = made(); keys = keys.slice(1, 2);` for a local list | the slice; a field it is assigned to frees it | a new list in a loop, or a second `let` |
| `if (c) { let types = table.getTypes(); f(types); }` with a virtual `getTypes`; the same in a constructor | the list | a function that calls it and returns |
| `match (maybe(…)) { Some(all) => { for (x in all) { … } } None => {} }` where `maybe` gives a fresh `list[T]?`; also `use(maybe(…)!)` | the list | `edits out: list[T]`; an arm that only hands `all` to one function is fine |
| `out.push(sorted[i].node!)` with `node: Node?` and a local `sorted` | the list `sorted` | bind `sorted[i]`, then the unwrap |
| `var all = made(); if (c) { all = other(all); } for ((i, x) in all.enumerate()) { … }` | both lists | loop over `0..all.length()` |
| `let entry = list.find(x)!;` where `find` gives a fresh `Some(entry)` | one count of the entry: the unwrap retains it and nobody releases the option | `match` |

**A struct in a field.** For three classes of our program the generated `__loup_runtime_finalize` calls `loup_arc_release`
for a field that holds a struct, which does nothing for one, where the other classes get `__loup_runtime_vobj_free`. In one
of them (`RowGroupCollection.metadataPointer`) the module did not import the type that it named, which the checker lets
pass; for the others (`LogReader.checkpointId`, `TimestampRangeState.increment`) we know no reason. A module that names
a type without importing it should be an error.

`stats = narrowed(…, stats)` shows only in our whole program: a small one of the same form is clean.

And a string that an `extern native "c"` function returns gets a second holder at
each caller of the function that passes it on (our `loadString`, `source/platform/host/os/memory.lphc`).

**What we ask.** That each of these gives back what it takes, and the cases as tests of the leak gate. And that the line
which `LOUP_ARC_LIVE` prints at exit has the strings and lists too (`__loup_runtime_arc_census_get` 4 and 5): a program
that loses only strings shows `total=0 vobj=0` today.

## Given back twice: the text of a method whose first form only throws (new in f17bc6479)

With main be28d835a this was right; with f17bc6479 the string goes to `__loup_runtime_str_free` and then to
`__loup_runtime_any_drop_value`, at each assignment and at the end of the function, and the memory is used after it is
freed. It does not happen when `q` of `Body` is abstract, nor when it returns a string on some path.

```loup
@mode(host.native)
class Body { pub func constructor() {} pub func q(p: int): string { throw Exception("none"); } }
class Name : Body {
    let name: string;
    pub func constructor(n: string) { super(); this.name = n; }
    pub override func q(p: int): string { return this.name + p.to_string(); }
}
func one(b: Body, p: int): string { let text = b.q(p); return text + "!"; }
func main() { let b = Name("a"); for (i in 0..3) { println(one(b, i)); } }
```

## A `string?` in a `let` that is used after a branch (f17bc6479)

The text of `f` is never given back: 720 of 900 stay. Without the line with `n` nothing stays, and nothing when the call
is matched directly (`match (f(i)) { … }`).

```loup
@mode(host.native)
class V { pub let text: string; pub let b: bool; pub func constructor(t: string, b: bool) { this.text = t; this.b = b; } }
func f(i: int): string? { if (i % 5 == 0) { return None; } let v = V("a" + i.to_string(), true); return Some(v.text); }
func opt(i: int): int { if (i > 990) { throw Exception("x"); } return i & 1; }
func one(i: int): V {
    let t = f(i);
    var n = 0;
    if (i % 3 == 0) { n = opt(i); }
    return V(t ?? "", t.is_some());
}
func main() { var t = 0; for (i in 0..900) { let v = one(i); t = t + v.text.byteLength(); } println(t.to_string()); }
```

## A local list given to a method that the class inherits (main f17bc6479, seen only in the whole program)

`func updateConditions(join: LogicalComparisonJoin) { var all = join.joinStats; … let changed = join; safe {
changed.setJoinStatistics(all); } }`: the copy in `all` is never dropped, nor are the three lists that another function
gives to `setProjectionMap` of a `LogicalComparisonJoin` that it has made. Both methods are declared in the class above,
`LogicalJoin`; all calls through a `LogicalJoin` or a `LogicalOperator` drop their list. A program of four classes of the
same form is clean, so we have no small case. What finds it: every result of `__loup_runtime_value_copy` and
`__loup_runtime_list_new` in the module's LLVM text whose register reaches no drop, `ret` or store into an object.

## Four forms that the C API showed (main f17bc6479, seen only in the whole program, 2026-12-28)

- Two classes of the same name in different modules. An object of the one that the compiler renames (`loup.__qtN_X`),
  made in the arguments of a call, is released only where the call throws: `UnaryBody(NotKernel(size))` keeps the
  kernel, `BinaryBody(ShiftKernel(…))` beside it does not. Two small programs of this form are clean.
- `f(objects())`, where `objects` returns a `list[Value]`: the list goes to `__loup_runtime_list_free`, without the
  descriptor of its elements, so the elements stay. With `let all = objects(); f(all);` they go.
- `objectOf(handle).field.method()` with a method that returns a text, a list or an object: what `objectOf` returned
  stays. The same for `if (c) { objectOf(handle).field } else { … }`.
- A text bound in a `try` block, or made in the arguments of a call there, when the call throws.

## Two forms with a small program (main f17bc6479, 2026-12-28)

`LOUP_ARC_LIVE=1` after 300 calls; without the calls it is `total=0 vobj=0 val=4 str=5`.

```loup
class Holder { pub var name: string = ""; pub func constructor() {} }
struct Place { name: string; at: int; }

safe func byIf(asked: Holder, i: int) {         # val=303 str=304: the old text of the field stays each time
    let held = asked;
    let text = "a" + i.to_string();
    held.name = if (i % 2 == 0) { text } else { "b" + i.to_string() };
}
safe func byLet(asked: Holder, i: int) {        # nothing stays
    let held = asked;
    let text = "a" + i.to_string();
    let next: string = if (i % 2 == 0) { text } else { "b" + i.to_string() };
    held.name = next;
}
func find(i: int): tuple[Place?, string] {      # vobj=200 val=204 str=205: each struct stays, with its text
    if (i % 3 == 0) { return (None, "none " + i.to_string()); }
    return (Some(Place(name = "c" + i.to_string(), at = i)), "");
}
func use(i: int): int {
    let (found, error) = find(i);
    return match (found) { Some(place) => { place.name.byteLength() } None => { error.byteLength() } };
}
```

With a class in place of the struct `Place` nothing stays.

## An option around an enum that holds an object (main 7a73127f8, 2026-12-29)

After 100 calls 100 objects of `Out` stay, with their lists, if `next` gives `Option[Oc]`; none if it gives `Oc`.

```loup
class Out { pub let names: list[string]; pub func constructor(names: list[string]) { this.names = names; } }
enum Oc { Ran(result: Out), Done }
interface Stream { modifier func next(): Option[Oc]; }
class Texts implements Stream {
    var n: int = 0;
    pub func constructor() {}
    pub modifier func next(): Option[Oc] {
        self.n = self.n + 1;
        return Some(Oc.Ran(Out(["b" + self.n.to_string()])));
    }
}
func use(s: Stream): int {
    var o: Option[Oc] = None;
    safe { o = s.next(); }
    return match (o) { Some(x) => { match (x) { Oc.Ran(r) => { r.names.length() } Oc.Done => { 0 } } } None => { 0 } };
}
```

## An enum given by a method of an interface whose name another class has too (main 7a73127f8, 2026-12-29)

`next(): Oc` of the interface above gives `Oc` and nothing stays. It all stays once the program has another class with a
method `next()`, even if that class does not implement `Stream` and gives an `int`: the caller no longer frees what it
got. Our test runner kept the rows of every query that way (30 MB for the 58 files of `test/sql/window`).
