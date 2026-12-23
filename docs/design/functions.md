# Functions

How scalar functions are described, chosen, bound and run (E18.1 to E18.3). Upstream:
`src/include/duckdb/function/{function,function_set,scalar_function,function_binder}.hpp`,
`src/include/duckdb/execution/expression_executor_state.hpp`.

## Classes instead of pointers to functions

Upstream's `ScalarFunction` holds up to ten pointers to functions. Here two objects stand for them:

- `ScalarBody` (`source/function/scalar_function.loup`) is what runs for each chunk: `execute(arguments, state,
  result)`. For the common cases there are `UnaryBody`, `BinaryBody` and `TernaryBody` around a kernel, and `NopBody`
  for a function whose result is its argument. `UnboundBody` stands where upstream has a null pointer because the bind
  function chooses.
- `ScalarBinding` is everything else: `bind`, `initLocalState`, `bindLambda`, `bindExpression`, `serialize` and
  `deserialize`. The class itself has none of them; a function that needs some has a subclass. Where it matters whether
  there is one, a method `has...` says so. Upstream compares the pointers when it compares functions, so a binding has
  a `key`, the name of upstream's bind function.

**One body serves all threads.** So a body and the kernel in it have no fields that change. A kernel that needs
something of the call, mostly the result vector for the text it makes, is made by `execute` for the chunk. What has to
stay from chunk to chunk is in the local state, a `FunctionLocalState` in the `ExpressionState`.

What binding found out is a `FunctionData`; `NoFunctionData` stands for upstream's null pointer, so nobody has to unwrap
an option (those of objects leak natively when a method returns them).

## Changes while a call is bound

A bind function gets the function and the arguments and may change both. The function is a copy that belongs to the
call: `ScalarFunctionSet.functionAt` and `ScalarFunction.copy` make it. The arguments are an `ArgumentList`, since a
list that is passed is a value in Loup. `eraseArgument` takes an argument out of both.

## Choosing an overload

`FunctionBinder` (`source/function/function_binder.loup`) does it for all kinds of functions from the list of their
`SimpleFunction`s: the overload with the smallest sum of cast costs (`source/function/cast_rules.loup`), an error when
two cost the same. The order of the candidates in that error is upstream's: the first of the cheapest comes last.
`FunctionChoice` has the place or the error; `bindFunctionEntry` throws the error.

After that, in this order: template types get what the arguments say, the bind function runs, template types that are
still open are an error, collations go to the result or into the arguments, and arguments get casts.

`pushCollation`, upstream's `CollationBinding`, is in the same class, because either needs the other: a collation is a
call of a function, and a call can need collations.

## Where a function goes

`source/` mirrors upstream: `src/function/scalar/string/length.cpp` is `source/function/scalar/string/length.loup`, and
`extension/core_functions/scalar/math/numeric.cpp` is `source/extension/core_functions/scalar/math/numeric.loup`. A
module has one function without arguments for each of upstream's `...Fun::GetFunctions`, `lengthFunctions()` for
`LengthFun`, that returns the set. Aliases and descriptions come from the generated lists (E18.5).

`length.loup` (kernels over text and lists), `numeric.loup` (`abs`: a body for each type, a bind function for DECIMAL)
and `list_extract.loup` (a body of its own, template types, a bind function that changes an argument) are examples of
the three kinds.

## How a function gets into the catalog

`tools/codegen/function_lists.loup` reads upstream's 33 `functions.json` and writes `function_list_data.loup` in
`source/function` and `source/extension/core_functions`: names, aliases, and what `duckdb_functions()` tells about them,
in upstream's order (`check` compares it with upstream's `function_list.cpp`). `internalFunction` and `coreFunction` in
the two `function_list.loup` have the overloads by name; a function that they do not have is left out of the catalog.
**So porting a function ends with a line there.** `registerBuiltInFunctions` (`built_in_functions.loup`) fills the
schema: first the stand-ins for functions that several extensions have overloads of, then the two lists. Adding
`core_functions` replaces the stand-ins and, as upstream, makes such an entry forget what it is another name of.

## Functions in serialized plans

`function_serialization.loup` writes the name, the types and, if the function has any, its own data; reading looks the
function up in the catalog and binds it again. An expression with functions therefore needs a session to be read:
`ExpressionDeserializer` has an optional one.

## Tests

- `tests/unit/function/function_binder_test.lpscr` compares choices, errors and bound calls with those of the
  reference's `FunctionBinder` for made-up overloads.
- `tests/unit/function/scalar_function_test.lpscr` runs functions on values that the reference ran them on too, each
  time with flat, dictionary and constant arguments (`tests/harness/scalar_calls.loup` describes the data). A new
  function gets lines there.

## Written natively

What cost time here, beyond `docs/conventions.md`:

- A kernel that finds two numbers for each row stores its result itself instead of returning a struct (`substring`).
- Bodies and bindings are found by name through the base class, so methods of `ScalarBinding` never return a list or a
  string.
- A function that is changed by its base class (`SimpleFunction`) gets its arguments one by one with `setArgument`.
