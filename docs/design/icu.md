# Time zones, calendars and the ICU extension (E31)

Upstream: `extension/icu`, 7000 lines of DuckDB's own code over ICU 66 (437 000 lines). ICU itself is not ported. What
DuckDB asks of it is: time zones, calendars, and collations.

## The library: `source/lib/icu`

- `timezone_data.loup` holds the 638 zones, their transitions and rules, as short texts of numbers.
  `tools/codegen/icu_data.loup` makes it from `zoneinfo64` in upstream's `stubdata.cpp`; it is never edited by hand. A
  zone that is another name of one is only the place of that one. New rules come with a new `stubdata.cpp`.
- `timezone.loup` is OlsonTimeZone with the rule after the last transition. A `TimeZone` never changes, so threads share
  it. Offsets come back as one number (`rawOffsetOf`, `savingOf`).
- `calendar.loup` is `icu::Calendar`: fields and the stamps that say which of them were set last, in memory of its own.
  `calendars/` has the kinds of calendars; `calendars.loup` finds them by name. The Gregorian calendar has no Julian
  dates, because DuckDB moves the change to the beginning of time. Only the table functions `range` and
  `generate_series` do not, so those have Julian dates before 1582, here as well.
- An error of ICU is a flag of the calendar (`takeFailure`), which the caller turns into DuckDB's message.

## The extension: `source/extension/icu`

- It is always built in, so `LOAD icu` has nothing to do. Its overloads are added to the functions that exist
  (`registerIcuFunctions` in `built_in_functions.loup`).
- `icu_datefunc.loup` has what all functions share: `IcuData`, the calendar bound to a call, and the ways between a
  calendar and microseconds. A calendar has a state, so every execution takes a copy (`calendarOf`).
- A calendar counts milliseconds. The microseconds inside of one stay beside it: `setInstant` gives them and `instantOf`
  takes them back.

## Casts that depend on the connection

Upstream registers functions in the `CastFunctionSet` of the database and binds them with the settings of the context.
Here a cast is not bound to a function, but looked up when it runs, so a session has to go with it:

- `ClientContext.castFunctions()` gives a `SessionCastFunctions` with the settings `TimeZone`, `Calendar` and
  `disable_timestamptz_casts` as they are now.
- `sessionFor(source, target)` gives a `SessionCasts` when either type has a time zone somewhere inside. It is kept with
  the bound cast, so a change of the setting is seen when a statement is bound again, as upstream.
- `CastParameters.session` takes it down to values inside of lists, structs, maps and variants. Without one the casts
  are the usual ones, in UTC, which is upstream's `DefaultCastAs`. `castFor(context, value, type)` is `Value::CastAs`
  with a context.

## Collations

- `tools/codegen/icu_data.loup` takes the `%%CollationBin` binaries of the locales, and the root's, out of upstream's
  `stubdata.cpp`. The rules in text form are not read: ICU as DuckDB builds it does not have them either.
- `collation_tables.loup` reads a binary into a `Tailoring`: runs of code points, contractions, prefixes and settings.
  `collation_marks.loup` has the combining classes and decompositions, `collation_elements.loup` turns a text into
  collation elements, `collation.loup` into a sort key, with all strengths up to the identical level.
- `collators.loup` finds the tables and settings of a name: `de_AT`, `de@collation=phonebook` or `de-u-ks-level1`.
- ICU's fast tables for Latin, its set of unsafe characters and the elements of root characters written into a tailoring
  only make it faster; they are left out. A text is brought into the order of its combining marks before anything else.
- The tables are read when a collation is first used, and stay in the database's `ObjectCache` (`icu_collate.loup`).
- Not supported: `colReorder` and `-u-kr-` with the names of scripts. ICU also misses a mark that is out of order after
  a supplementary mark in a contraction; we do not repeat that.

The tests with values of the reference are in `tests/unit/lib/icu`. The keys are only made natively: the interpreter
needs more than eight minutes to read the tables.
