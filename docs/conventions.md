# Coding conventions (E00.3)

How code in this repository maps to DuckDB v1.5.6 and how it is written. The decisions these rest on are in
`specs/compatibility-target.md` (D1-D11); the runtime pieces in `specs/loup-runtime.md`.

## Where code goes

| Upstream (`third_party/duckdb-1.5.6/`) | Here |
|---|---|
| `src/<area>/<path>.cpp` and `src/include/duckdb/<area>/<path>.hpp` | `source/<area>/<path>.loup` (one module for the pair) |
| `extension/<name>/...` (core_functions, json, parquet, icu, tpch, tpcds, autocomplete) | `source/extension/<name>/...`; the PEG grammar (`extension/autocomplete/grammar`, D3) goes to `source/parser/peg/grammar` |
| `tools/shell/` | `source/shell/` (entry point `source/shell/main.lphc`) |
| `third_party/<lib>/` | the Loup runtime (`specs/loup-runtime.md`), else `source/lib/<name>/`, else dropped |
| OS calls (files, threads, time, memory, environment) | `source/platform/` only (D2) |
| `test/` and `data/` | run in place, never copied or edited; our own tests are `tests/unit/<area>/*_test.lpscr` |

A large upstream file may become several modules in a directory named after it
(`source/planner/binder/statement/bind_create/`); a small header with no `.cpp` goes into the module that uses it most.
Module files and functions use upstream's names converted to Loup style: files and modules `snake_case` as upstream,
classes `PascalCase` as upstream, methods and functions `camelCase` (`BindCreateTable` -> `bindCreateTable`), constants
`UPPER_CASE`. Keep upstream's names otherwise, so a grep for the upstream name finds the port.

## The module header

Every module starts with its mode, then a comment naming the upstream files it ports, and anything it leaves out:

```loup
@mode(host.dual)

# Binder for CREATE TABLE.
# Upstream: src/planner/binder/statement/bind_create_table.cpp, src/include/duckdb/planner/binder.hpp
# (BindCreateTableInfo).
# Not ported here: ...
```

`tools/roadmap/coverage.py` counts an upstream path as covered when a roadmap item names it; the header is how a
reader finds the upstream behaviour to match. Read the upstream file before writing the port, and match what users can
see byte for byte (results, error text, EXPLAIN, settings, system views, CLI output, file bytes: D4).

## Module modes

| Mode | For |
|---|---|
| `@mode(host.dual)` | all shared engine logic: runs interpreted under `loup test` and compiles natively |
| `@mode(portable)` | constants and pure functions without lists or classes (`source/main/version.loup`) |
| `@mode(host.native)` | only entry points (`source/shell/main.lphc`) and `source/platform/host/` |
| `@mode(host.scripted)` | unit tests (`tests/unit/**/*_test.lpscr`) |

Modules import each other by their path under `source/` (`from main.version import (DUCKDB_VERSION);`):
`tools/env.sh` sets `LOUPPATH`.

## Names Loup reserves

A Loup class may never take a Loup built-in type name (`String`, `List`, `Exception`, `Result`, `Option`, `Map`,
`Array`, `Tuple`, `Dict`, `Thread`, ...): it shadows the built-in, and natively some of those names miscompile or leak
(loup-postgresql's list is `LOUP_BUILTIN_TYPE_NAMES` in `../loup-postgresql/tools/nodes/node_model.py`). Upstream
v1.5.6 (src and the targeted extensions) has three such classes:

| Upstream | Here | Why this name |
|---|---|---|
| `duckdb::Exception` (`common/exception.hpp`) | `DuckDBException` | the base of every DuckDB exception; subclasses keep their names (`CatalogException`, `BinderException`, ...) and derive from it. Error text comes from `ExceptionTypeToString`, never from the class name |
| `duckdb::String` (`common/types/string.hpp`) | `StringRef` | owning-or-borrowed string with inline short strings; `string_t` stays `StringT` |
| `Serializer::List`, `Deserializer::List` (`common/serializer/`) | `SerializerList`, `DeserializerList` | the list writer and reader of a serializer |

Upstream's names stay wherever they are visible (error messages, `typeof`, EXPLAIN, serialized type names).
`Value` and `Vector` are free in Loup and keep their names.

## Loup 1.36 pitfalls

loup-postgresql met these first; the repros are in `../loup-postgresql/status/loup-asks/`. Read the full list in
`../loup-postgresql/CLAUDE.md` before writing per-row code. The ones that shape everyday code here:

- `int` arithmetic is checked: overflow throws. Decide SQL overflow first (`TryAddOperator` and friends) and never
  rely on wrap-around; `bnot INT64_MIN` throws under `loup run` (write `-1 - x`).
- Lists are values: `var xs = o.items;` is a copy, so store changes back (`o.items = xs;`).
- `from`, `func`, `operator`, `macro`, `borrow`, `safe`, `unique`, `gen`, `del`, `portal` and `final`
  are keywords; `for (x in xs)` needs the parentheses; lists use `.length()`.
- Natively a value taken with `x!` that is stored anywhere must be bound to a `let` with its type written
  (`let c: T = x!;`); never assign a cast to an existing variable. `x!.method(…)` leaks the object it returns, also in
  `let next = x!.method(…)`: put `x!` in a `let` first. So do `Some(call().field)` and `if (c) { call() } else { y }`
  as an argument, and `call().field` inside an `if` expression: bind the result of the call first.
- Write the type of a `let` that takes an item of a list or a field, when a method is called on it that returns a list
  or takes one: `let child: LogicalOperator = op.children[i]; let bindings = child.columnBindings();`. Without the type
  the list is not given back.
- A method that writes a `var` field is a `modifier`; calling one on anything but `self` needs `safe { }`.
- A module-level `let` initialised from an imported const sees `None`: build such tables lazily.
- Natively every `Result`/`Option` return heap-allocates: keep them off per-row paths. So does a returned struct: a
  loop over rows works on ints and addresses (`grisuWrite` packs two numbers into one int for that reason).
- Natively a virtual call compares the class with every class that has a method of that name, one after the other
  (ask A18): up to 30 ns. Loops over rows belong inside the overridden method (`rows`, `updateRows`), not around it.
- A field of an object that is read in a loop counts a reference each time: `let rows = this.rows;` before the loop.
- `core.math`'s `sqrt` takes 550 ns natively; use `squareRoot` of `source/common/numeric.loup`.
- Floats: never call `core.math` directly; go through the libm adapter (`source/lib/libm`, ask A5, E18.24).
- Native leaks: bind a call's result before using it, do not pass a struct field straight to a method, no closures
  that capture lists or objects, no two top-level functions with the same name in different modules.
- Native leaks by form (ask A19, `status/loup-asks/repro-native-leaks-by-form.loup`), all with lists or objects: no
  `return if …`/`return match …` of a list or of an item of a local list, write statements; bind a new list (a call, a
  literal, a slice) to a `let` before giving it to a function whose result keeps it, and before `Some(…)`; bind the
  owner before reading a list or struct field of a call's result; no `+` with a list parameter; an order that needs
  other objects is a `NumberOrder` (`source/common/number_order.loup`), not a closure.
  Also: `let o: list[T]? = Some(xs);` before `f(o)`; `let found = other.method(); return found;` for a `string?`,
  `T?` or `list[T]?`; `let s = text!;` before `s.length()`; bind the option of a `match` that is used as a value; a
  recursive function does not return the list of its own call but fills a list that it made.
  Loup's main 711dce5fd (the toolchain of `tools/toolchain-main.txt`) has mended five of the repro's forms: a list, or an
  item of a list, returned by an `if`, a list from an `abstract func`, a closure, and the recursive list. The rules stay
  until the pinned toolchain has them all.
- A function that returns a list has **one** list variable that every `return` gives back (`out = []; return out;`, not
  `return [];` beside `return out;`): a local list that another `return` gives back is not freed at this one. The same
  holds for `return this.wanted;` beside `return out;`. A list chosen by an `if` inside a call's arguments leaks too.
- Give the receiver of a call a written type when it comes from a chain of fields
  (`let list: TableIndexList = table.info.indexes; list.entries()`): a receiver whose type the compiler does not know
  makes the call one by name, with the rule of the bare name below.
- The compiler can check itself: `LOUP_OWN_VERIFY=report` in the environment of a build prints a line for each count
  that a function still holds at one of its exits (`docs/internal/loup-drop-1.36.0-for-helios.md` in the loup
  repository).
- Three more forms: `call(...) as Class` leaks the object, so bind the call's result and cast the name; an element or a
  fresh list in a call's arguments whose result is an object, a list or a text (`letter(line.split(" ")[1])`, `f([a, b])`)
  leaks the list's elements; `return a.b.listMethod(...)` leaks the list when `listMethod` can be overridden.
- A bare method name is one name for the compiler: when any method called `statistics` gives an object it keeps, the fresh
  objects of all others called `statistics` stay in memory. Give methods that make something new a name of their own.
- `tools/leakcheck` runs each statement of `tests/leak/statements.sql` often and shows what each run leaves behind.
- Natively a `let` bound to an `if` expression needs its type written (`let s: string = if (b) { .. } else { .. };`),
  or the build refuses method calls on it (`status/loup-asks/repro-if-expression-type.loup`).
- `toLowerCase()` changes letters outside ASCII, upstream's `StringUtil::Lower` does not: use `lower` of
  `source/common/string_util.loup`.
- Natively the string (or list) that a method returns is freed by its caller only if **every** method of that name, in
  every class of the program, returns one: the compiler decides it by the bare name (`user_str_methods_g` in
  `codegen_llvm.loup` of the loup repository). Five `asString` methods that only threw made the texts of others leak
  (measured in the parser, not reproduced in a small program), as does an `abstract func`. So a `asString` that is not
  supported ends with `return` (`noText` of `source/common/exception.loup`), a base class gets a body (`return "";`,
  `return [];`), and no name returns a string in one class and something else in another. Abstract methods that return
  objects, `int`, `bool` or nothing are fine. A cast of a call's result (`o.copy() as T`) and a chain like
  `xs.slice(1, n).join(", ")` leak too: bind the result first (`status/loup-asks/repro-native-leaks.loup`).
- `thing.kind()` where `kind` is a field and not a method passes `loup check` and crashes natively
  (`status/loup-asks/A15-field-called-as-function.md`).
- `import io.fs` in a native program makes others leak in the same way: each buffer manager that wrote temporary files
  leaves three objects (measured; without the import none). The engine uses `source/platform/` and never imports it;
  a test that spills reads its files with `textOfFile` of `tests/harness/row_samples.loup`.
- `LOUP_ARC_LIVE=1` before a native program prints how many objects (`total`) and struct values (`vobj`) are still alive
  at its end: run the code 10 and 20 times and compare. It does not see lists and strings; for those compare the
  peak memory of 10,000 and 20,000 runs. The transformer (E05.2) leaked natively in these ways:
  - `out = this.f(…)` for a `var` that holds an object keeps the old object: `let next: T = this.f(…); out = next;`,
    and the same for the first value of such a `var`;
  - a list literal of variables, or an `if` expression, written directly as an argument: bind it to a `let` first;
  - `o.field = if (c) { a } else { b };` for a string, list or object keeps the old value of the field: bind the `if`
    to a typed `let` first;
  - a function that returns `tuple[T?, X]` with a struct `T` keeps that (and its strings): return `T?`, and
    give the rest by another function or an `edits` parameter (found in the dot commands of the shell);
  - a call's list or string written directly as an argument, or a `for` directly over it: bind it first;
  - a method inherited from another file that returns a list: use a function (`listItems`, `expressionsOf`), also as
    a wrapper around the method;
  - `safe { o.list.push(X(…)); }` on another object's list: give that object a `modifier` method that pushes;
  - `state.list.push(x);` through a `let state = this.state;`: again, give the object a `modifier` method that pushes;
  - `"text" + f()` with a string from another function: bind the call first;
  - a struct returned by a method (`QualifiedName` is a class for that reason).
  - a string or list argument of a method that subclasses share: make the method a function that takes the object
    (`copyWindow(this, …)`); the same for a method that returns a list of strings (`dottedNames(tree, …)`);
  - a list pushed into and then returned by a function that can also throw: `let made: list[X] = out; return made;`,
    also before the list goes into a field or a constructor;
  - `let xs = [one]` before a check that throws: check first. A cast (`as`) after the object was made and before a
    throw: cast in a function of its own;
  - `var out = a;` for a list, then `out = …` in a loop: the first copy stays. `return other;` while a local list
    exists: that list stays. Handle such a case before the list is made, or in a function of its own;
  - a `asString` that an abstract class only inherits from two levels up (`AlterInfo`): give it one of its own;
  - a field's list or string as a direct argument (`f(tree, self.g.actions)`) of a call that throws: bind it first.
  - an object read from a list (`let v = xs[i];`, `for (v in o.xs)`) when a later call in its scope throws: give the
    part that can throw a function of its own with `v` as a parameter;
  - an object made in the arguments of `super(...)`: bind it to a `let` before `super`;
  - an optional object that a constructor passes on to another constructor: set it with a method afterwards;
  - `return Some(list);` inside a `try`: return after it;
  - `keys = keys.slice(1, 2);` for a local `var`: the slice is never freed (into a field it is). Use a new `let`;
  - a list from a method that subclasses override, bound to a `let` in an inner block or a constructor and passed on to
    another call: get it in a small function of its own (`bindingsOf(op)`, `typesOfTable(table)`);
  - An optional list that a call gives and that is read where it is unpacked (`match (maybe(…)) { Some(all) => { for (x in
    all) …`, or `maybe(…)!`): write `func addTo(…, edits out: list[T]): bool`, or hand `all` whole to one function.
  - `out.push(sorted[i].node!)` of a local list `sorted` keeps `sorted`: `let group = sorted[i]; let node = group.node!;`.
  - `amounts = shortened(amounts);` and then `amounts.enumerate()` keeps both lists: loop over `0..amounts.length()`.
  - `let entry = indexes.find(…)!;` of a call whose result is fresh: the object keeps one holder too many (here a dropped
    table's blocks stayed in use). Use `match`.
  Small tests of single patterns often do not leak, so measure the real code. E05.59 measured it with a copy of the
  toolchain whose exit report also counts strings, lists and tuples.
- **Comparing types.** Upstream's `type == LogicalType::VARCHAR` compares the whole type: JSON, and a type of the user
  that is stored as a VARCHAR, are none. Here that is `t.isPlainText()` (and `t.isListOfTexts()`); `t.id ==
  LOGICAL_TYPE_ID_VARCHAR` is upstream's `type.id() == LogicalTypeId::VARCHAR`.
- **Reads that copy a list.** The compiler thinks that any destructor may write any field (ask A25), so natively, outside
  start-up code and other code that runs rarely:
  - `for (x in a.items)` copies `items`, and so does `f(a.items)` or `let items = a.items`: write
    `for (i in 0..a.items.length()) { let x = a.items[i]; …`, and pass `a` instead of its list. A loop over a local list
    or a parameter copies nothing.
  - `a.items[i + 1]`, `x[y[i]]`, `x[x.length() - 1]`, `x.push(i + 1)` hold and release the list, about 590 instructions:
    put the index or the value in a `let` first (numbers need this only with Loup before c245f6455).
  - The same holds for a call inside the brackets (`this.runs[this.runOf(name)]`).
  - Lists of lists: `rows.push(makeRow())` moves the row, `rows.push(row)` copies it and each of its objects;
    `rows[k].push(x)` and `rows[k][i] = x` work in place, `let row = rows[k]` copies, `for (x in this.rows[k])` does not.
  - A loop that reads a few numbers of large tables at each step, as the grammar's matcher does, keeps them in
    `RawNumbers` (`common.raw_numbers`): about 5 instructions for each instead of 60. Nothing checks a place there: -1,
    which a list may have forgiven, reads what lies before.
  - Never name a method `toString`, `to_string`, `render`, `repr`, `compareTo` or `hashCode`: the compiler takes it for one
    that any list read may call. Ours are called `asString` and `draw`.
  - An empty list costs some 800 instructions to make and free. Classes of which there are many share one empty object
    instead of holding a list each: `NO_CHILDREN` of `Value`, `NO_CHILD_STATES`, `NO_LOCAL_STATE`. A small class that holds
    the list can still be read as `x.children[i]`: `implements Index[int, T]` with `operator func [](i: int): T`.
  - A list that is a value of a dictionary (`known = dict[key]`) or that a call gives (`var out = bindings(x)`) is copied
    too: keep it in a small class, or fill a list of the caller (`edits out: list[T]`, called as `f(edits: out)`).
  Look for `value_copy` in the LLVM text of hot code; `value_hold` only counts one more holder.
- **Assigning a list that a call makes.** `this.types = this.resolveTypes();` moves the list; `let types =
  this.resolveTypes(); this.types = types;` copies it, element by element. (Not for a result of `if` or `match`: those
  need the typed `let`.)
- **Time that grows with the square.** Besides those copies: a text that grows by `out = out + part` in a loop (collect the
  parts and `join` them), and a function that gives a list literal of many constants, which it makes anew for each call
  (a `let` of the module). Measure a new statement at a size and at four times that size.
- `(1 << n) - 1` overflows for n = 63 and is 0 for n = 64: the lowest n bits, n from 1 to 64, are `shiftRight(-1, 64 - n)`.
- `addInt32`, `addInt64` and the like in `os.loops` give **true for an overflow**. A loop with an interpreted and a native
  form needs a test with every size that is used, run in both lanes (`tests/unit/native.loup`).
- A list of lists written as one literal, `[["a"], [], ["b", "c"]][k]`, crashed natively: use texts and `split`.
- `loup check <folder>` prints nothing and succeeds even when files have errors: check each file.
- Parameters are read-only, also their fields: copy one to a `let` first (`let target = p; safe { target.x = 1; }`).
- Natively a list literal of objects of different subclasses, and a `let` of the base type bound to an `if` of two
  subclasses, lose their type (`E_OWN_UNKNOWN_TYPE`): give each part the base type first.
- A struct (`struct`) lives on the heap natively: making one costs some 50 ns, so a loop over rows makes none. A
  function that returns `if (b) { makeStruct(...) } else { existing }` leaks the new one: write two `return`s. Nothing
  in the live count of objects shows it, only `vobj`.
- A struct bound by a `match` on an `Option` and passed on to a function from there leaks natively once per match,
  whether or not that branch runs: copy its fields to `let`s first and pass those.
- An object built inside the argument list of a call leaks natively when the callee throws: `f(path, Flags(1))`. Bind it
  first (`let flags = Flags(1); f(path, flags)`). Strings built there are freed. `tests/unit/native.loup` finds these.
- A list of objects made inside the argument list of a call, by a literal or by another call, leaks one reference for
  each object natively: `structType(names, [a, b])`, `f(allCastAs(values, t))`. Bind the list first. Lists of strings
  and numbers are fine.
- A field of a struct that a call returns leaks the struct natively when it is itself an argument:
  `store(divMod(a, b).quotient, out)`. Bind the field first (`let q = divMod(a, b).quotient;`).
- `value.isNull()` where `isNull` is a field is not an error: it works under `loup test` and crashes natively.
- A struct as a `pub let` field of a class leaked natively with every object of it in two classes of the storage
  (`MetadataHandle`, `MainHeader`), though not in small programs: use its fields, and look at `vobj`.
  In the whole program the finalizer of a class can take a struct field for an object and never free it, so numbers are
  the safe choice. Import each type a module names: one that is missing passes the check.
- `5 as string` crashes natively; a number's text is `n.to_string()`.
- `(a < b) as int` works only natively: under `loup test` it fails with "value is not an instance of 'int'". Shared code
  says `bit(a < b)` (os.numbers) or `storeBool(address, a < b)` (os.memory), which are no jumps natively either.
- A struct that an `abstract func` returns leaks natively, as a string or list does: give the method a body instead.
- A `var` that starts with one object and gets another inside an `if` and a `match` leaked the object natively (the type
  of a value in `deserialize_parser.loup`): move the choice into a function that returns.
  In `CTEInlining` the object was freed too early instead, and the next one took its place in the memory.
- So does a `var` of an object that a loop or an arm of a `match` assigns again (`low = value;`), and a method called on
  a list that a call returns (`plan.sources().length()`): both kept whole plans alive. Bind the list with `let`; return
  the choice from a function.
- `out = f(out);`, where `f` returns its parameter on one path and on another a `let` of an inner block, leaks the
  object natively, once for each call: `let next = f(out); out = next;` (small program, E08.3).
- `let current = found ?? Thing(x);` with an object that is made there ends the program natively once `current` goes
  back into `found` (small program, E08.35): look at the option with `match`, or make the object first.
- A field read off the result of a call (`parseJson(cell).text`) leaks the object natively: bind the object first.
- A call that throws inside the arguments of a call inside the arguments of a third one, `f(g(h(x), 2), y)`, leaks
  what the callers hold: bind the inner result first.
- A list field read off the result of a call leaks natively as soon as it is bound or looped over:
  `for (t in structInfo(x).childTypes)`. Bind the object first (`let info = structInfo(x);`).
- A loop over a list of objects, `for (entry in this.undo) { change(entry); }`, leaks the object natively when its body
  throws and the function catches that. Loop over the places and take the object in a function of its own.
- Two forms that E06.4 met: a loop over the list of objects that a call returns, `for (x in objects(y))`, and a list of
  objects, filled in a loop, whose function then throws. Bind the list; look for what can throw first.
- In the interpreter a big file stays costly after it was read: with 600 KB in the emulated memory every step of a test
  took about a second. Give the interpreter a small file of its own.
- Structs with string fields that went through the lists of the star expression leaked natively (not reduced to a
  repro): hold such records in a class whose fields are `let`.
- A method that returns what another method of the same name gave it leaks that natively (a `DataTable.partitions()`
  that returns `rows.partitions()`): give the inner method another name.
- Two functions of the same name in different modules, one returning an object and the other a number, leak natively:
  what the first returns is not freed (`typeOf` of the transformer and of a test, E06.8). Neither need be `pub`. Give
  them different names. One that returns a list and one that returns a text crash (`splitText` of `string_util.loup`
  and of a test, E07.8), also where the program calls only one of them. So do two that return options of different
  classes (`copyOptional` for parsed and for bound expressions, E07.9): search `source/` before naming a function.
  Even two that both return a `LogicalType` leaked once one of them called itself (`commonType`, E07.29).
- An object built in the arguments of `super(...)` leaks natively: let the constructor take it.
- So does an object built in the arguments of a call when another module has a class of the same name (`NotKernel` in
  `UnaryBody(NotKernel(size))`; found with the C API, which opens many databases). Search `source/` before naming a
  class; the LLVM text shows the renamed ones as `loup.__qtN_Name`.
- `connectionAt(handle).statement.names()`: the object that the function gave out stays when a method of its field
  returns a text, a list or an object. Bind the object first. A list of objects or texts that a call returns right into
  the arguments of another one is freed without its elements: bind it first, too.
- A text made inside `try` stays when what follows throws, and in some forms always: do the work in a function of its
  own that the `try` calls.
- Two classes whose methods have the same name and number of parameters, one returning nothing and the other a `bool`:
  the native build stops at calls of the first with `E_OWN_UNKNOWN_TYPE` once a program has both (`insert` of `TextMap`
  and of `ExpressionMap`, E07.9). Give one of them another name.
- `textOfFile` of `tests/harness/row_samples.loup` takes a minute for 40 KB in the interpreter. A test without a buffer
  manager reads its file with `fs.readText`.
- `super()` needs an explicit constructor in the base class natively. Import cycles are an error, so classes that hold
  each other share a module or a base class in a lower one.
- `loup build` does not see changes in modules found through `LOUPPATH`, only in the package's own files: delete the
  output and its `.loupbuild.fp` before measuring anything again.

- Natively, giving a field that is a list of objects a new list leaks its elements when the object is known by a base
  class there (`let f: SimpleFunction = scalar; f.setArguments(types)`). Change the elements one by one, or take the
  object by its own class. Lists of objects written in the arguments of a call (`f([e])`) leak too: bind them first.

- An `Option[E]`, where a value of the enum `E` holds an object, keeps that object natively: give `E` a value for
  "nothing" instead (`Outcome.Ended` of the test runner). And an enum that a method of an interface gives is freed by
  its caller only if no class of the program has another method of that name: call it `nextOutcome`, not `next`.

- Leaks of the SELECT binder (E07.27), each seen as an object that stays when a query fails or succeeds:
  - a list of objects that a function fills while calls can throw. Keep it in an object with a method that adds
    (`SelectedColumns`, `BoundValues`, `BoundOrderModifier`), and return the field at the end;
  - a field that is an object, or an element of a field's list, as an argument of a call that throws
    (`bindRow(clause, ref.values[i])`): bind it to a `let` first;
  - `super.f(...)` that returns an option of an object: call the function behind it instead;
  - an object built in the arguments of a call that returns it (`placed(BoundConstantExpression(v), ...)`);
  - an object built in the arguments of `super(...)` (`super(name, LogicalType(id))`): bind it to a `let` before it.
- A class with a method `sort` that returns something breaks `list.sort(f)` in the whole program natively
  (`E_OWN_UNKNOWN_TYPE` at a call of `sort`, E19.5). Take another name. The same error comes from a `match` that gives
  either of two parameters: write a function with two `return`s.
- A method of a class of ours named `add`, `append`, `push` or `set` is taken for that of a collection natively, and an
  object that is a parameter or a loop variable can leak as its argument: `all.add(index)` in `DataTable.addIndex` kept
  every index of a key, and with it the blocks of a dropped table. Use another name (`addIndex`, `addDependency`).
- `f(x) != y` and `f(x) == y` with objects leak the result of the call natively: bind it first (small program, E07.40).
  A list of objects from a call leaks as an argument of a method that can be overridden, not of a plain function.
  So does a new string whose class has subclasses: `let text = made(); this.refuses(text);`. Hand it to a function that
  calls the method (`refuseCast(this, text)`); each failed cast left its message in memory before. The same holds for the
  text of `x.returnType.asString()` where fields of that name have different types: write `let t: LogicalType = …` first.
- `for (x in if (c) { listOne() } else { listTwo() })` leaks the list natively: bind each list to a `let` of its own first.
- `field = if (c) { this.text } else { made }` leaks the new string natively; so does `if (c) { panic(text); }` for the
  local `text`, whichever way it goes. A `let` for the `if`, and `throw`, are fine.
- A list that one `return` gives out stays natively at every other `return` of the function
  (`if (c) { return []; } return out;`): use one `return`, or a function with `edits out: list[…]` that says whether.
  `field = if (c) { a } else { b }` keeps the list that the field had before: write an assignment in each branch.
- A method with a list as a parameter needs a name that no other class has: `DataTable.fetch(…, columns, …)` left the
  list with everything in it at each call, since other classes have a `fetch` (it kept dropped tables, and block
  verification failed). Hand a list of a virtual call or a list literal to a virtual method through a `let`.
- `catch (E as error) { if (…) { throw error; } }` leaks the error natively when it is not thrown again: keep it in an
  option and look at it after the `catch` (measured in a small program, E07.41).
- **A method called on an inherited field leaks a count of what it gives when that is an option or a list**, natively
  (`this.references.find(b)` where `references` is a field of the base class; found with a small program, E08). Bind the
  field with its type first: `let references: ReferencedColumns = this.references;`.
- More that leaks natively: a call on an element of a list that gives a list of objects
  (`op.children[0].columnBindings()`: bind the child); an element of a list inside the call of a `match`
  (`match (map.of(bindings[i]))`: bind it); `list.push(x.copy())` (bind the copy); an `if` expression that gives an
  object, as an argument (write a function); a cast of a call (`f(x) as T`: bind the call first).
- `this.one(task)`, where `one` puts its argument in a list and gives that to another method of the same object, leaks
  the argument natively. A plain function does not (`setTask` in `source/parallel/pipeline_event.loup`, E10).
- `.slice()` on a parameter that is a list of objects leaks the caller's list natively, whichever path the function
  takes: `let own = objects;` first, then `own.slice(…)` (small program, E28).
- A struct that is built in the arguments of a call, or assigned again to a `var`, leaks natively. Small ones can be
  numbers with their parts in the bits (`source/lib/re2/compile.loup`).
- A local list goes to a method through a variable of the class that declares it (`let anyJoin: LogicalJoin = join;`
  `anyJoin.setProjectionMap(0, kept);`): through a class that inherits the method it was never given back (ask A19).
- `let t = f(x);` of a `func f(…): string?` never gives the text back natively when a branch stands between it and its
  use: match the call itself, or return an object (`usedPattern` in `regexp_util.loup`).
- What leaked can be read from the memory of a native program at its exit: an object starts with the four bytes
  `4C 4F 53 4F`, its reference count, its weak count and the number of its class, and the program's text has
  `Name=C<number>#` for each class (the runtime's `loup_arc_alloc`). With gdb stopped at `exit_group`, the names and the
  counts of what is left show the cause much sooner than trying variants.
- Natively a class cannot have a field of the type `Regex?` (loup#587, the build stops): `source/lib/re2/re2.loup` keeps
  the pattern in a list.

- Natively a method named `finalize` is the destructor of its class, whatever its parameters are: the program ends
  with a segmentation fault when an object goes. Take another name.
- Interpreted (`loup run`, `loup test`), `out = out + x` in a method called through its base class can end the program
  with `IndexError: list index -5010079 out of range`, which no `catch` sees. The interpreter's append rewrite causes
  it, so `tools/env.sh` sets `LOUP_INTERP_NO_APPEND_REWRITE=1`. Native programs are not affected.

- Interpreted, `list.push` copies the whole list in some calls (the append rewrite is off), so building a list of tens
  of thousands of elements takes seconds. Keep the lists of code that unit tests run short, or gate the size on
  `hasThreads()`.

- A list constant of a module whose elements are constants of another module can be made before these are, and then
  holds `none`s (seen interpreted). Give such a list by a function.
- A program of more than about 2 million syntax nodes that uses `system.text` gets compiler errors in modules that are
  right: "function '__text_b64_val' expects 1 argument(s)", "the callee's default could not be located for lowering"
  (loup#2607, `status/loup-asks/A13-program-size.md`). Import `system.text`, `system.env` only in the tools.

When this project hits a new one, add it here and to `CLAUDE.md`, with a repro in `status/loup-asks/`.

## Tests and the reference

- Unit tests: `tests/unit/<area>/<module>_test.lpscr`, `@mode(host.scripted)`,
  `from debug.assert import (expectEq, expect);`, run with `tools/test.sh`.
- Expected values come from the reference build (`tools/build-reference.sh`, E00.6), never from memory: run the
  statement on the reference `duckdb` and paste its output.
- Upstream's sqllogictest files run in place against `build/duckdb` (E00.s4); a failing upstream test is fixed in
  the engine, never in the test.

## Reading the parse tree

- `choiceAt(node, i)` is the first child of child `i`. A group in brackets, `(A / B)`, is a list that holds the choice.
- A choice between variants of one rule (`X1 / X2`) leaves no node. `X / X` forces one where the code needs it.
- `childCount` counts the children, `selectedIndex` is the alternative a choice took.
- An expression level without an operator of its own is not in the tree (`isOperatorLevel` in `matcher.loup`): where
  the grammar says `BaseExpression` or `AdditiveExpression`, the node can be the `SingleExpression` inside. Ask for
  the rule before going down; a child too far gives a wrong answer, or no end. `Expression` itself always stays.
- `leafOf` and `nameText` of a node that starts with an empty optional never return: ask `hasAt` first.
- A child that does not exist reads as whatever stands there, and natively it can end the program.
- Natively a function that ends in `return bytesFromInts(z.out);`, where `z` is a local object that is not used
  afterwards, reads the list after `z` was freed: bind the field first (`let out = z.out;`).
- An import cycle is not reported by `loup check`. The interpreter then fails with "unsupported intrinsic or unknown
  function 'X$constructor$default$1'".
- A private function with the name of another module's function that has default arguments breaks the native build.
- A `let` bound to a `match`, or an `if` with `xs.slice(…)` in one branch, needs its type written as well.
- Natively an object made inside the arguments of `super(…)` (a constructor call, a list, a call that gives an object)
  is never freed: put it in a `let` before, which is allowed there. Nor is a struct that a field holds: keep its numbers
  in fields of their own, or in raw memory.
- Natively `list.filter(fn)` has no code for lists of objects (`E-CODEGEN-UNHANDLED-METHOD`): write a loop.
- `(1 << 63) - 1` throws: use `INT64_MAX >> (63 - bits)`.
- `enum` cannot be a folder or a file in a module's path (`enums` can).
- `safe { }` and `unsafe { }` are no expressions: assign to a variable inside them.
- A parameter `edits out: list[int]` is given as `f(edits: out)`.
- An `if` whose branches make objects of two subclasses is of type `Any` and does not build: assign to a variable that is
  declared with the base class.
- `wrapping int` does not mix with `int` constants: write `(CONST as wrapping int)`.
- A `const` list cannot hold `-9223372036854775808` or an imported constant: write `-9223372036854775807 - 1`.
- Ids of virtual columns are negative here, where upstream has numbers over 2^63.
- **What can throw between `acquire()` and `release()` of a lock needs `try { } finally { }`**: upstream's `lock_guard`
  gives the lock back, ours stays taken, and other threads then wait for ever.
- The parser's matcher, the catalog and all else that queries share is used by worker threads too: a table that grows
  needs a lock even where upstream has none, if upstream has one table per parser and we have one for all.
- Instructions in the loops of `source/platform/host/os` are written by name (Intel syntax, lower case, labels as
  `"next:"`), one on each line. Only the forms listed in `status/loup-asks/A18-switch-and-instructions.md` stay as
  `.byte` with the instruction in a comment.

Taking a key out of a `dict` costs about 75 instructions for each entry that the dictionary has (1.36.3, natively). A
dictionary that can become long and loses entries one by one keeps places in `IntPlaces` (`source/common/int_places.loup`).
`==` of two objects of classes asks whether they are the same object.
