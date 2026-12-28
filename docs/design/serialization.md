# Serialization

How catalog entries, WAL entries, plans and syntax trees are written and read (E02.19 to E02.22). Upstream:
`src/common/serializer/`, `src/include/duckdb/common/serializer/`, `src/storage/serialization/`.

## The two formats

`Serializer` and `Deserializer` (`source/common/serializer/`) are what everything is written against: properties with a
number and a name, objects, lists, nullable values, numbers, texts, blobs. `BinarySerializer` is the format of files
and the WAL (numbers of fields, no names); `JsonSerializer` that of `json_serialize_sql` and `json_serialize_plan`
(names, no numbers). A property with its default value is left out unless `serializeDefaultValues` is set; the binary
reader sees that by looking at the number of the next field.

A binary field is its number (16 bits, little-endian) and its value. An object ends with the number 0xFFFF. Integers of
all widths are LEB128, signed or not by their type; a 128-bit integer is its upper and its lower half; FLOAT and DOUBLE
are raw; text and blobs follow their size; a list follows its length; a nullable value follows a byte 0 or 1; an enum
is its number. A `ByteStream` takes the bytes: memory, or a file through a buffer.

C++ picks how to write a value by its type, through templates. Here the caller does: `writeSigned`, `writeUnsigned`,
`writeString`, and a method for each common kind of property (`signedWithDefault`, `stringsWithDefault`, ...). The name
of an enum's value is passed next to its number, because only the JSON format needs it.

## Class hierarchies

Upstream writes the members of the base class, among them the type of the object, and then calls the virtual
`Serialize` of the subclass; `Deserialize` of the base class reads those and switches on the type. Here both halves are
functions over the whole hierarchy: `writeExpressionProperties(e)` writes the members of `ParsedExpression`, then
switches on the class; `readExpressionProperties()` is its mirror. The classes know nothing of serialization.

The reason is that types, values and expressions hold each other, and Loup allows no import cycles: a type can hold an
expression (a type name that is not resolved yet), an expression a value, a value a type. So the serialization of the
parser's classes, types and values is one module for each direction:
`source/storage/serialization/serialize_parser.loup` and `deserialize_parser.loup`. What needs types writes them
through `ParserSerializer(s).writeType(t)`: vectors and chunks (`serialize_vector.loup`), later constraints, the
parser's infos, table filters, and the logical operators, which get modules of their own because nothing below them
needs them.

What a statement or a catalog entry says has two more modules for each direction, on top of the parser's:
`serialize_create_info.loup` for `CreateInfo` with its columns and constraints, and `serialize_parse_info.loup` for the
other infos, some of which hold a `CreateInfo`. The plans use both.

The JSON specifications of upstream (`src/include/duckdb/storage/serialization/*.json`) are followed by hand until the
generator of E00.35 exists. A class marked `custom_implementation` there has hand-written parts upstream, too; here it
is a function that the switch calls, as `writeUnboundTypeProperties`.

## Versions

`Serializer.shouldSerialize(v)` says whether the target knows what serialization version `v` brought. Everything that
writes for older versions is at the place where upstream has it. A plain `BinarySerializer(stream, 1, "")` has version
1, which is what upstream's default options have (the WAL is written with them).

Versions before 7 know no unresolved types: the name of a built-in type, with its parameters, is written as that type
(`tryDefaultBind` of `source/catalog/default/bind_default_types.loup`), any other name as a user type. A cast in the
list of a PIVOT is computed then, too.

## What readers need from outside

Upstream's `SerializationData` is a set of stacks that whoever calls `Deserialize` fills: the client context, the
database, the catalog, bound parameters, the type of an enclosing value, a compression method, an enum such as the type
of the enclosing expression. In most places the value is pushed directly around one call. There it is an argument here:
`readValue(parentType)` is the first case. The context, the database, the catalog and the parameters are needed deep
inside plans and catalog entries. There they are fields of the reader class of those modules, set when it is made,
because there is one of each per call from outside. So nothing is popped, and what is missing is seen by the compiler.
Plans have it as `PlanContext` (`source/planner/plan_context.loup`): it finds the tables and schemas that a plan names,
and asks the binder at work for what is bound anew, the constraints of a table and what CREATE TABLE says.

## Checks

`tests/unit/types/serialize_test.lpscr` reads entries of WAL files that the reference build wrote and writes them
again: the bytes are the same. `tests/unit/storage/serialize_info_test.lpscr` does that with the infos of statements
and catalog entries, for the latest version and for v0.10.2, and `tests/unit/planner/` with expressions and plans. The
parser's half is checked with the reference's `json_serialize_sql` (E05.59). When a new class gets its serialization,
take a WAL or a database file of the reference with it.
