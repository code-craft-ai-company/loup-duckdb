# Casts (E18.8)

How `source/function/cast/` does what upstream's `src/function/cast/` does.

| Upstream | Here |
| --- | --- |
| `cast_function_t` | none: `castVector` (`value_cast.loup`) looks at the two types for each vector |
| `BoundCastInfo` | the two types and `session`, which is what the casts of ICU and of extensions keep |
| `CastParameters` | `CastParameters` of `default_casts.loup` |
| `TryCast::Operation<S, T>` | a `CastKernel` for a value, with `rows` or `allRows` for a whole vector where that pays |
| `CastFunctionSet` | `CastFunctionSet`; the connection has a subclass that knows the settings and the time zone |
| `CastFunctionSet::RegisterCastFunction` | `CastRegistry`, asked before the casts of the engine |

- **No bound function.** The choice is made again for each vector. For INTEGER to DOUBLE that is 1,640 instructions
  for 2,048 rows, 3 % of the cast itself (callgrind, 2026-12-28), so binding it would not pay. What is chosen anew as
  well is how the fields of two STRUCTs match and which member of a UNION is the target; that was not measured. Errors
  that upstream finds while it binds (`checkNestedCast`) are found in `getCastFunction` here too.
- **One kernel for CAST and TRY_CAST.** A kernel says for each row whether there is a value. If not, it told
  `CastParameters.assignError` why: that throws for a CAST, and for a TRY_CAST and for readers of files it keeps the
  first message. After the first failure a TRY_CAST makes no more messages (`failsAgain`). Nothing is allocated for a
  row that can be cast.
- **Where the error is.** `queryLocation` is the place of the cast in the statement, `sourceName` and `sourceLocation`
  those of what is cast. Inside of a nested value (`isInside`) the message names no column, as upstream's does not.
- **Nested values.** `nested_casts.loup` casts the children as vectors of their own through a `ChildCaster`, so that
  the module does not have to import `value_cast.loup`, which imports it. `nullifyParent` makes the value around one
  that failed NULL. Texts of nested values are written straight from the vectors (`nested_to_text.loup`).
- **Casts of the connection.** TIMESTAMP WITH TIME ZONE to text and back, and all that need a calendar, are methods of
  `SessionCasts`. Upstream's `DefaultCastAs` does without them, and so does a `CastParameters` whose `session` is
  None.
