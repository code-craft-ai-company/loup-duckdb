"""E18 Scalar functions and casts (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E18', "title": 'E18 Scalar functions and casts',
    "start": '2027-05-03', "end": '2028-01-28',
    "segments": [
        {"key": 'E18.s1', "title": 'Function framework, registry, binding and macros', "items": [
            ('E18.1', 'Loup design: scalar kernels, callbacks and FunctionData without C++ templates', T, 'p1',
             'Upstream: src/include/duckdb/function/scalar_function.hpp, src/include/duckdb/function/function.hpp. '
             'Loup: docs/design/functions.md, source/function/kernel.loup. Decide how the C++ template kernels '
             '(UnaryExecutor/BinaryExecutor instantiated per physical type, GetScalarUnaryFunction<OP>(type)) '
             'become Loup code: one generic kernel per physical-type class over the E03 vector buffers, or '
             'generated per-type kernels; how bind, bind_extended, init_local_state, statistics, serialize and '
             'bind_lambda callbacks become function values; how virtual FunctionData (Equals, Copy) maps to a Loup '
             'interface; how result strings are written into a vector (StringVector::AddString / EmptyString + '
             'Finalize) and NULL handling (DEFAULT vs SPECIAL_HANDLING). Per-row paths must not return Result or '
             'Option (each heap-allocates natively): errors go through the CastParameters-style error slot or '
             'throw once per chunk. Depends on: E03, E04. Done when: reviewed, and the string length, abs and '
             'list_extract kernels are written on it and pass their tests.'),
            ('E18.2', 'Function objects, function sets and function serialization', F, 'p1',
             'Upstream: src/function/function.cpp, src/function/scalar_function.cpp, '
             'src/function/function_set.cpp, src/include/duckdb/function/function_set.hpp, '
             'src/include/duckdb/function/function_serialization.hpp. Loup: source/function/function.loup, '
             'source/function/scalar_function.loup, source/function/function_set.loup. SimpleFunction, '
             'BaseScalarFunction, ScalarFunction with stability, null handling and errors flags; '
             'Function::CallToString (the text of every "No function matches" and candidate error); '
             'FunctionSerializer writes a function by name, arguments and bind data so plans and WAL entries '
             "round-trip; the CompressionFunction callback struct that E14's codecs implement. Depends on: "
             'E03, E05, E14. Tests: test/sql/function/generic/test_stats.test. Done when: unit tests for '
             'CallToString output and function equality pass.'),
            ('E18.3', 'Overload resolution, implicit cast costs and template types', F, 'p1',
             'Upstream: src/include/duckdb/function/function_binder.hpp, '
             'src/include/duckdb/function/cast_rules.hpp. Loup: source/function/function_binder.loup. '
             'BindFunctionCost and varargs cost, ties raising the "Could not choose a best candidate function" '
             'error with the candidate list in upstream order, CastToFunctionArguments, collation propagation '
             '(PushCollations / PropagateCollations), template type inference and substitution '
             '(ResolveTemplateTypes, CheckTemplateTypesResolved), BindScalarFunction and '
             'BindAggregateFunction. The implicit cast cost table of cast_rules.cpp is SQL-visible through '
             'can_cast_implicitly and every overload choice, so it is ported number for number. Depends on: '
             'E07, E18.s2. Tests: test/sql/function/generic/can_cast_implicitly.test, '
             'test/sql/function/generic/test_least_greatest.test, '
             'test/sql/function/numeric/test_type_resolution.test, test/sql/types/null. Done when: those files '
             'pass and a unit table of ImplicitCast(from, to) for every type pair matches the reference.'),
            ('E18.4', 'Built-in function registry and core_functions registration', F, 'p1',
             'Upstream: src/function/built_in_functions.cpp, src/function/register_function_list.cpp, '
             'src/include/duckdb/function/register_function_list_helper.hpp, src/function/function_list.cpp, '
             'src/include/duckdb/function/function_list.hpp, src/include/duckdb/function/built_in_functions.hpp, '
             'extension/core_functions/function_list.cpp, extension/core_functions/core_functions_extension.cpp, '
             'extension/core_functions/include/core_functions/function_list.hpp, '
             'extension/core_functions/include/core_functions_extension.hpp. Loup: '
             'source/function/built_in_functions.loup, source/extension/core_functions/function_list.loup. '
             'BuiltinFunctions::Initialize order (table scan, SQLite, read, table, arrow, pragma, copy functions, '
             'then the nocase/noaccent/nfc collations), StaticFunctionDefinition lists with alias_of, '
             'descriptions, examples and categories (all shown by duckdb_functions()), and the '
             'extension-overload placeholders. core_functions is statically linked (D7): it registers at '
             'database start and `LOAD core_functions` is a no-op. Depends on: E06, E24. Tests: '
             'test/sql/table_function/duckdb_functions.test_slow. Done when: the set of (name, type, parameters, '
             'return type, alias_of) rows of duckdb_functions() equals the reference dump.'),
            ('E18.5', 'Generated function declaration lists (generated)', T, 'p1',
             'Upstream: src/include/duckdb/function/scalar/*_functions.hpp, '
             'src/include/duckdb/function/aggregate/distributive_functions.hpp, '
             'extension/core_functions/include/core_functions/scalar/*_functions.hpp, '
             'extension/core_functions/include/core_functions/aggregate/*_functions.hpp, '
             'src/function/scalar/*/functions.json, src/function/aggregate/distributive/functions.json, '
             'extension/core_functions/scalar/*/functions.json, extension/core_functions/aggregate/*/functions.json. '
             'Loup: source/function/generated/, source/extension/core_functions/generated/. Generated, not '
             "hand-written: run E00's port of scripts/generate_functions.py over the 33 functions.json files to "
             'emit the Loup declarations (name, parameters, description, example, categories, aliases) and the '
             'two static function lists, in upstream order. Depends on: E00. Done when: regeneration is '
             'deterministic, checked in CI, and the emitted names and aliases equal the reference '
             'duckdb_functions() list.'),
            ('E18.6', 'Scalar and table macros', F, 'p1',
             'Upstream: src/function/macro_function.cpp, src/function/scalar_macro_function.cpp, '
             'src/function/table_macro_function.cpp, src/include/duckdb/function/macro_function.hpp. Loup: '
             'source/function/macro_function.loup. Macro overloads by parameter count and default parameters, '
             'BindMacroFunction argument matching and its error texts, typed macro parameters, the dummy binding '
             'used by lambdas, ToSQL (what duckdb_functions() and EXPORT DATABASE print), and serialization of '
             'positional parameters across storage versions. Depends on: E05, E06, E07. Tests: '
             'test/sql/catalog/function. Done when: test/sql/catalog/function (32) passes unchanged.'),
            ('E18.7', 'Unit tests for the function framework', T, 'p2',
             'Loup: tests/unit/function/. Unit tests where sqllogictest does not reach: cost of each overload '
             'candidate for a fixed set of calls, template type resolution, CallToString for varargs and '
             'named parameters, FunctionData Equals/Copy for every bind data type, and function serialization '
             'round trips. Depends on: E18.2, E18.3. Done when: `loup test tests/unit/function` passes in CI.'),
        ]},
        {"key": 'E18.s2', "title": 'Casts', "items": [
            ('E18.8', 'Loup design: cast dispatch, cast state and cast errors', T, 'p1',
             'Upstream: src/include/duckdb/function/cast/default_casts.hpp, '
             'src/include/duckdb/function/cast/cast_function_set.hpp. Loup: docs/design/casts.md. How '
             'BoundCastInfo (function, cast data, local-state init) and CastParameters (strict, error_message, '
             'nullify_parent, cast source location) map to Loup; TRY_CAST and implicit casts share one kernel '
             'with an error slot instead of a per-row Result; how the conversion error text and its query '
             'location reach the client. Depends on: E04, E18.1. Done when: reviewed and E18.9 is written on '
             'it.'),
            ('E18.9', 'Cast function set, default dispatch and simple casts', F, 'p1',
             'Upstream: src/function/cast/cast_function_set.cpp, src/function/cast/default_casts.cpp, '
             'src/include/duckdb/function/cast/bound_cast_data.hpp, src/function/cast/type_cast.cpp, '
             'src/function/cast/pointer_cast.cpp, src/function/cast/blob_cast.cpp, src/function/cast/bit_cast.cpp, '
             'src/function/cast/uuid_casts.cpp. Loup: source/function/cast/. GetDefaultCastFunction per source '
             'type, user-registered casts with relaxed type matching (MapCastInfo), ImplicitCastCost, '
             'TRY_CAST and TRY(), NULL-type and aggregate-state casts, BLOB, BIT and UUID to and from VARCHAR. '
             'Depends on: E04, E18.8. Tests: test/sql/cast/test_try_cast.test, test/sql/cast/cast_error_location.test, '
             'test/sql/cast/dot_function_missing_error.test, test/sql/cast/test_string_binary_cast.test, '
             'test/sql/cast/test_bit_cast.test, test/sql/cast/test_boolean_cast.test, '
             'test/sql/cast/boolean_autocast.test, test/sql/types/uuid, test/sql/types/blob, test/sql/types/bit. '
             'Done when: those files pass unchanged.'),
            ('E18.10', 'Numeric, DECIMAL and BIGNUM casts', F, 'p1',
             'Upstream: src/function/cast/numeric_casts.cpp, src/function/cast/decimal_cast.cpp, '
             'src/function/cast/bignum_casts.cpp. Loup: source/function/cast/numeric_casts.loup, '
             'source/function/cast/decimal_cast.loup, source/function/cast/bignum_casts.loup. Integer, float and '
             'DECIMAL widths among each other with rounding (half away from zero for DECIMAL scale-down), '
             "overflow messages with the value and both types, DECIMAL to VARCHAR with trailing zeros kept, "
             'BIGNUM to and from every numeric type and VARCHAR. Depends on: E03, E04, E32. Tests: '
             'test/sql/cast/decimal_cast.test, test/sql/cast/decimal_float_cast.test, '
             'test/sql/cast/decimal_integer_cast.test, test/sql/cast/double_float_cast.test, '
             'test/sql/cast/float_decimal_cast.test, test/sql/cast/float_integer_cast.test, '
             'test/sql/cast/test_exponent_in_cast.test, test/sql/cast/string_to_integer_decimal_cast.test, '
             'test/sql/cast/string_to_integer_exponent_cast.test, test/sql/types/decimal, test/sql/types/bignum, '
             'test/sql/types/hugeint, test/sql/types/uhugeint, test/sql/types/float, test/sql/types/numeric, '
             'test/sql/types/unsigned. Done when: those files pass unchanged.'),
            ('E18.11', 'VARCHAR to scalar and nested types', F, 'p1',
             'Upstream: src/function/cast/string_cast.cpp, src/function/cast/vector_cast_helpers.cpp, '
             'src/include/duckdb/function/cast/vector_cast_helpers.hpp. Loup: source/function/cast/string_cast.loup, '
             'source/function/cast/vector_cast_helpers.loup. The string-literal grammar for LIST, STRUCT, MAP and '
             'ARRAY: brackets and braces, quoting and backslash escapes, NULL vs \'NULL\', whitespace trimming, '
             'unnamed structs, nested levels, and error texts for malformed input; VARCHAR to every numeric, '
             'temporal and ENUM type through the E04 cast operators. Depends on: E04, E18.9. Tests: '
             'test/sql/cast/string_to_list_cast.test, test/sql/cast/string_to_list_escapes.test, '
             'test/sql/cast/string_to_list_roundtrip.test, test/sql/cast/string_to_map_cast.test_slow, '
             'test/sql/cast/string_to_map_escapes.test, test/sql/cast/string_to_nested_types_cast.test_slow, '
             'test/sql/cast/string_to_struct_cast.test, test/sql/cast/string_to_struct_escapes.test, '
             'test/sql/cast/string_to_struct_roundtrip.test, test/sql/cast/string_to_unnamed_struct.test, '
             'test/sql/cast/test_string_cast.test, test/sql/types/string. Done when: those files pass unchanged.'),
            ('E18.12', 'Date, time and ENUM casts', F, 'p1',
             'Upstream: src/function/cast/time_casts.cpp, src/function/cast/enum_casts.cpp. Loup: '
             'source/function/cast/time_casts.loup, source/function/cast/enum_casts.loup. DATE, TIME, TIME_NS, '
             'TIMETZ, TIMESTAMP_S/MS/NS, TIMESTAMP and TIMESTAMPTZ (UTC only without ICU) among each other and to '
             'VARCHAR, infinity handling, ENUM to VARCHAR and to other ENUMs (values missing in the target are '
             'errors, or NULL under TRY_CAST). Depends on: E03, E04. Tests: test/sql/cast/timestamp_casts.test, '
             'test/sql/cast/timestamp_date_cast.test, test/sql/types/date, test/sql/types/time, '
             'test/sql/types/timestamp, test/sql/types/interval, test/sql/types/enum. Done when: those files '
             'pass unchanged.'),
            ('E18.13', 'LIST, ARRAY, STRUCT and MAP casts', F, 'p1',
             'Upstream: src/function/cast/list_casts.cpp, src/function/cast/array_casts.cpp, '
             'src/function/cast/struct_cast.cpp, src/function/cast/map_cast.cpp, '
             'src/function/cast/nested_to_varchar_cast.cpp, src/include/duckdb/function/cast/nested_to_varchar_cast.hpp. '
             'Loup: source/function/cast/. Child casts bound recursively; STRUCT casts by name with the '
             'unnamed-struct and missing-field rules; LIST to ARRAY size checks; STRUCT to MAP; nested values to '
             'VARCHAR with quoting of strings that need it (the text the shell prints). Depends on: E18.11. '
             'Tests: test/sql/cast/struct_to_map.test, test/sql/types/list, test/sql/types/struct, '
             'test/sql/types/map, test/sql/types/nested. Done when: those files pass unchanged.'),
            ('E18.14', 'UNION casts', F, 'p2',
             'Upstream: src/function/cast/union_casts.cpp, src/function/cast/union/from_struct.cpp. Loup: '
             'source/function/cast/union_casts.loup. Member-to-union casts with the unique-member rule, '
             'union-to-union by tag name, STRUCT to UNION, and the ambiguity errors. Depends on: E18.13. Tests: '
             'test/sql/types/union. Done when: test/sql/types/union passes unchanged.'),
            ('E18.15', 'Casts into VARIANT', F, 'p2',
             'Upstream: src/function/cast/variant/to_variant.cpp, '
             'src/include/duckdb/function/cast/variant/to_variant_fwd.hpp, '
             'src/include/duckdb/function/cast/variant/primitive_to_variant.hpp, '
             'src/include/duckdb/function/cast/variant/array_to_variant.hpp, '
             'src/include/duckdb/function/cast/variant/list_to_variant.hpp, '
             'src/include/duckdb/function/cast/variant/struct_to_variant.hpp, '
             'src/include/duckdb/function/cast/variant/union_to_variant.hpp, '
             'src/include/duckdb/function/cast/variant/variant_to_variant.hpp. Loup: '
             'source/function/cast/variant/. Every type to VARIANT: the keys, children and values dictionaries '
             'and the binary value encoding exactly as v1.5.6 lays them out, because VARIANT columns are stored '
             'on disk and in Parquet. Depends on: E03. Tests: test/sql/types/variant. Done when: '
             'test/sql/types/variant passes and variant bytes equal the reference for a seeded value set.'),
            ('E18.16', 'Casts out of VARIANT and VARIANT to and from JSON', F, 'p2',
             'Upstream: src/function/cast/variant/from_variant.cpp, src/function/cast/variant/to_json.cpp, '
             'src/include/duckdb/function/cast/variant/json_to_variant.hpp. Loup: source/function/cast/variant/. '
             'VARIANT to every type with TRY semantics, VARIANT to JSON text and JSON to VARIANT. Upstream uses '
             "yyjson; here the runtime's JSON library (depends on ask A2, through E22). Depends on: E18.15, E22. "
             'Tests: test/sql/function/variant/variant_extract_try_cast.test, test/sql/types/variant. Done when: '
             'those files pass unchanged.'),
            ('E18.17', 'If ask A7 is declined: VARIANT and JSON casts on the E22 fallback JSON library', T, 'p3',
             "Loup: source/function/cast/variant/. Point E18.16's JSON reading and writing at the source/lib JSON "
             'reader and writer E22 writes when ask A7 is declined; number text and escaping must stay '
             'byte-identical. Depends on: E22. Done when: E18.16 passes on the fallback library.'),
            ('E18.18', 'Cast suite and cast performance', T, 'p1',
             'Tests: test/sql/cast. Done when: test/sql/cast (30 files) passes unchanged, and '
             'benchmark/micro/cast/*.benchmark (31) run by tools/bench (E35) are within 2x of the reference '
             'DuckDB v1.5.6 build on the same machine and thread count.'),
        ]},
        {"key": 'E18.s3', "title": 'Operators and math', "items": [
            ('E18.19', 'Addition, subtraction and multiplication kernels', F, 'p1',
             'Upstream: src/function/scalar/operator/add.cpp, src/function/scalar/operator/subtract.cpp, '
             'src/function/scalar/operator/multiply.cpp. Loup: source/function/scalar/operator/. Checked '
             'integer and hugeint arithmetic with the exact "Overflow in addition of INT32 (2147483647 + 1)!" '
             'texts, DECIMAL(38) overflow, DATE + INTEGER, DATE/TIME/TIMESTAMP +/- INTERVAL, interval '
             'arithmetic, and the unchecked variants chosen when statistics prove no overflow. Depends on: E03, '
             'E04. Tests: test/sql/function/operator/test_arithmetic.test, '
             'test/sql/function/operator/test_date_arithmetic.test, test/sql/overflow. Done when: those pass '
             'unchanged.'),
            ('E18.20', 'Arithmetic operator binding: +, -, *, /, //, %', F, 'p1',
             'Upstream: src/function/scalar/operator/arithmetic.cpp, src/include/duckdb/function/scalar/operators.hpp. '
             'Loup: source/function/scalar/operator/arithmetic.loup. Overload sets per type, DECIMAL result '
             'width and scale rules, statistics propagation that picks the overflow-free kernel, float vs '
             'integer division and the integer_division setting, division by zero giving NULL, modulo sign '
             'rules, the integer division overflow (INT_MIN // -1), and arithmetic aliases (add, subtract, '
             'multiply, divide, mod). Depends on: E18.19, E14. Tests: '
             'test/sql/function/operator/test_arithmetic_sqllogic.test, '
             'test/sql/function/operator/test_division_overflow.test, test/sql/function/numeric/test_mod.test, '
             'test/sql/function/numeric/decimal_mod.test, test/sql/function/numeric/test_fdiv_fmod.test, '
             'test/sql/function/numeric/test_arithmetic_aliases.test, '
             'test/sql/settings/integer_division_setting.test. Done when: those pass unchanged.'),
            ('E18.21', 'Bitwise operators and BIT functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/operators/bitwise.cpp, '
             'extension/core_functions/scalar/bit/bitstring.cpp. Loup: '
             'source/extension/core_functions/scalar/operators/bitwise.loup, '
             'source/extension/core_functions/scalar/bit/bitstring.loup. &, |, xor, ~, <<, >> on all integer '
             'widths and BIT strings (shift out-of-range errors, unequal BIT lengths), get_bit, set_bit, '
             'bit_position, bitstring. Depends on: E03. Tests: test/sql/function/operator/test_bitwise_ops.test, '
             'test/sql/function/operator/test_bitwise_ops_types.test, test/sql/types/bit. Done when: those pass '
             'unchanged.'),
            ('E18.22', 'Math functions I: rounding, sign and integer functions (numeric.cpp)', F, 'p1',
             'Upstream: extension/core_functions/scalar/math/numeric.cpp. Loup: '
             'source/extension/core_functions/scalar/math/numeric.loup. This one upstream file is 1,746 lines, '
             'split by content: this item ports abs/@ (with statistics propagation), sign, signbit, ceil/ceiling, '
             'floor, round, round_even, trunc (all with the DECIMAL variants that change scale), even, '
             'factorial/!, gcd, lcm, bit_count, isnan, isinf, isfinite (also on DATE and TIMESTAMP), nextafter. '
             'Depends on: E03, E04. Tests: test/sql/function/numeric/abs.test, '
             'test/sql/function/numeric/test_floor_ceil.test, test/sql/function/numeric/test_round.test, '
             'test/sql/function/numeric/test_round_even.test, test/sql/function/numeric/test_round_integers.test, '
             'test/sql/function/numeric/test_trunc.test, test/sql/function/numeric/test_trunc_precision.test, '
             'test/sql/function/numeric/test_even.test, test/sql/function/numeric/test_factorial.test, '
             'test/sql/function/numeric/test_gcd_lcm.test, test/sql/function/numeric/test_bit_count.test, '
             'test/sql/function/numeric/test_is_nan.test, test/sql/function/numeric/test_sign_bit.test, '
             'test/sql/function/numeric/test_nextafter.test, test/sql/function/numeric/test_unary.test. Done '
             'when: those pass unchanged.'),
            ('E18.23', 'Math functions II: transcendental and floating-point functions', F, 'p1',
             'Upstream: the second half of numeric.cpp, the core_functions math file E18.22 carries '
             '(its lines are counted there). Loup: source/extension/core_functions/scalar/math/numeric.loup. '
             'sin, cos, tan, cot, asin, acos, atan, atan2, sinh, cosh, tanh, asinh, acosh, atanh, exp, ln, log, '
             'log2, log10, pow/power/**/^, sqrt, cbrt, gamma, lgamma, degrees, radians, pi: domain errors '
             '("cannot take logarithm of zero", out-of-range input to asin) exactly as upstream, NaN and infinity '
             'results, all on the E18.24 libm so printed doubles match. Depends on: E18.24, E32. Tests: '
             'test/sql/function/numeric/test_trigo.test, test/sql/function/numeric/test_pow.test, '
             'test/sql/function/numeric/test_gamma.test, test/sql/function/numeric/test_invalid_math.test, '
             'test/sql/function/numeric/test_pg_math.test, test/sql/function/numeric/test_geomean.test. Done '
             'when: those pass unchanged.'),
            ('E18.24', 'libm with glibc-identical results, from the runtime (ask A5)', T, 'p1',
             'Loup: source/lib/libm/ (adapter). DuckDB calls the C math library (std::sin, std::exp, std::lgamma, '
             "std::pow, ...); the reference build links glibc, and tests print doubles, so results must be "
             "glibc's bits. Loup's core.math on the libOS lane is not glibc-accurate. Decided 2026-12-19: ask "
             'Loup for a glibc-identical libm in the runtime (A5, E00.48); until it lands, source/lib/libm is a '
             'thin adapter that callers use, so the switch is local. What DuckDB needs: the functions of '
             'E18.23 plus nextafter, log2, cot, tgamma and lgamma sign rules, fmod, ldexp and nearbyint. Also used by E19 (stddev, kurtosis, regression), E14 (ALP) and E32. Depends on ask A5. '
             'Done when: a differential test over 10^6 seeded arguments per function matches the '
             'reference build bit for bit (known glibc non-correctly-rounded cases listed), interpreted and '
             'native.'),
            ('E18.25', 'Operator and numeric suites', T, 'p1',
             'Tests: test/sql/function/operator, test/sql/function/numeric. Done when: '
             'test/sql/function/operator (9 files) and test/sql/function/numeric (28) pass unchanged, and '
             'benchmark/micro/arithmetic/multiplications.benchmark is within 2x of the reference.'),
            ('E18.65', 'If ask A5 is declined: the pure-Loup libm in source/lib/libm', T, 'p3',
             'Loup: source/lib/libm/. If ask A5 is declined: reuse the pure-Loup libm of the sibling '
             'loup-postgresql project (source/port/libm*.loup: exact, glibc-algorithm and CORE-MATH correctly '
             'rounded functions) behind the E18.24 adapter, adding what DuckDB needs beyond it. Depends on: '
             'E18.24. Done when: the E18.24 differential test passes on it, interpreted and native.'),
        ]},
        {"key": 'E18.s4', "title": 'Strings, LIKE, regex and hashing', "items": [
            ('E18.26', 'Case conversion, length and string predicates', F, 'p1',
             'Upstream: src/function/scalar/string/caseconvert.cpp, src/function/scalar/string/length.cpp, '
             'src/function/scalar/string/contains.cpp, src/function/scalar/string/prefix.cpp, '
             'src/function/scalar/string/suffix.cpp, extension/core_functions/scalar/string/starts_with.cpp, '
             'extension/core_functions/scalar/string/instr.cpp, src/include/duckdb/function/scalar/string_common.hpp. '
             'Loup: source/function/scalar/string/, source/extension/core_functions/scalar/string/. upper/ucase, '
             'lower/lcase (ASCII fast path, Unicode case mapping from E30), length/len/char_length/'
             'character_length (code points), strlen, octet_length, bit_length, length_grapheme, array_length, '
             'contains (on strings, lists and maps), prefix, suffix/ends_with, starts_with/^@, '
             'instr/strpos/position (character positions, not bytes). Strings may contain NUL bytes. Depends on: '
             'E03, E30. Tests: test/sql/function/string/test_caseconvert.test, '
             'test/sql/function/string/test_length.test, test/sql/function/string/test_bit_length.test, '
             'test/sql/function/string/test_contains.test, test/sql/function/string/test_contains_utf8.test, '
             'test/sql/function/string/test_prefix.test, test/sql/function/string/test_suffix.test, '
             'test/sql/function/string/test_starts_with_function.test, '
             'test/sql/function/string/test_starts_with_function_utf8.test, '
             'test/sql/function/string/test_starts_with_operator.test, '
             'test/sql/function/string/test_starts_with_operator_utf8.test, test/sql/function/string/test_instr.test, '
             'test/sql/function/string/test_instr_utf8.test, test/sql/function/string/null_byte.test, '
             'test/sql/function/list/array_length.test, test/sql/function/array/array_length.test. Done when: '
             'those pass unchanged.'),
            ('E18.27', 'Concatenation and splitting', F, 'p1',
             'Upstream: src/function/scalar/string/concat.cpp, src/function/scalar/string/concat_ws.cpp, '
             'src/function/scalar/string/string_split.cpp. Loup: source/function/scalar/string/. concat (NULLs '
             'skipped), || (NULL-propagating; also on BLOB and lists), list_concat/list_cat/array_concat/'
             'array_cat, concat_ws (NULL separator gives NULL), string_split/str_split/string_to_array/split '
             '(empty separator splits into characters), string_split_regex/regexp_split_to_array (through E28). '
             'Depends on: E03, E28. Tests: test/sql/function/string/test_concat.test, '
             'test/sql/function/string/test_concat_binding.test, test/sql/function/string/test_concat_function.test, '
             'test/sql/function/string/test_concat_ws.test, test/sql/function/string/test_string_split.test, '
             'test/sql/function/string/test_string_split_large.test_slow, test/sql/function/string/test_split_part.test, '
             'test/sql/function/list/list_concat.test, test/sql/function/blob/test_concat_blob.test. Done when: '
             'those pass unchanged.'),
            ('E18.28', 'Substring, left/right, reverse, repeat, padding and trimming', F, 'p1',
             'Upstream: src/function/scalar/string/substring.cpp, extension/core_functions/scalar/string/left_right.cpp, '
             'extension/core_functions/scalar/string/reverse.cpp, extension/core_functions/scalar/string/repeat.cpp, '
             'extension/core_functions/scalar/string/pad.cpp, extension/core_functions/scalar/string/trim.cpp. '
             'Loup: source/function/scalar/string/substring.loup, source/extension/core_functions/scalar/string/. '
             'substring/substr with negative and out-of-range offsets and the "Substring offset outside of '
             'supported range" errors, substring_grapheme, left, right, left_grapheme, right_grapheme, reverse '
             '(by grapheme cluster), repeat (strings, blobs and lists), lpad, rpad, trim, ltrim, rtrim with a '
             'character set. Depends on: E30. Tests: test/sql/function/string/test_substring.test, '
             'test/sql/function/string/test_substring_utf8.test, test/sql/function/string/test_left.test, '
             'test/sql/function/string/test_right.test, test/sql/function/string/test_reverse.test, '
             'test/sql/function/string/test_repeat.test, test/sql/function/list/repeat_list.test, '
             'test/sql/function/string/test_pad.test, test/sql/function/string/test_trim.test, '
             'test/sql/function/string/test_subscript.test. Done when: those pass unchanged.'),
            ('E18.29', 'replace, translate, code points, bar, to_base and hex/bin', F, 'p1',
             'Upstream: extension/core_functions/scalar/string/replace.cpp, '
             'extension/core_functions/scalar/string/translate.cpp, extension/core_functions/scalar/string/ascii.cpp, '
             'extension/core_functions/scalar/string/chr.cpp, extension/core_functions/scalar/string/unicode.cpp, '
             'extension/core_functions/scalar/string/bar.cpp, extension/core_functions/scalar/string/to_base.cpp, '
             'extension/core_functions/scalar/string/hex.cpp. Loup: source/extension/core_functions/scalar/string/. '
             'replace, translate, ascii, chr (invalid code point error), unicode/ord, bar (the Unicode block '
             'characters and width rounding), to_base with padding, hex/to_hex, unhex/from_hex, bin/to_binary, '
             'unbin/from_binary on strings, blobs and every integer width incl. hugeint. Tests: '
             'test/sql/function/string/test_replace.test, test/sql/function/string/test_translate.test, '
             'test/sql/function/string/test_ascii.test, test/sql/function/string/test_unicode.test, '
             'test/sql/function/string/test_bar.test, test/sql/function/string/test_to_base.test, '
             'test/sql/function/string/hex.test. Done when: those pass unchanged.'),
            ('E18.30', 'String similarity functions (replaces third_party/jaro_winkler)', F, 'p2',
             'Upstream: extension/core_functions/scalar/string/levenshtein.cpp, '
             'extension/core_functions/scalar/string/damerau_levenshtein.cpp, '
             'extension/core_functions/scalar/string/hamming.cpp, extension/core_functions/scalar/string/jaccard.cpp, '
             'extension/core_functions/scalar/string/jaro_winkler.cpp, third_party/jaro_winkler/. Loup: '
             'source/extension/core_functions/scalar/string/, source/lib/jaro_winkler/. levenshtein/editdist3, '
             'damerau_levenshtein, hamming/mismatches (equal-length error), jaccard, jaro_similarity, '
             'jaro_winkler_similarity with the score_cutoff argument. The header-only jaro_winkler library is '
             'rewritten in Loup (its bit-parallel path is an optimisation; results must be identical doubles). '
             'Tests: test/sql/function/string/test_levenshtein.test, '
             'test/sql/function/string/test_damerau_levenshtein.test, test/sql/function/string/test_mismatches.test, '
             'test/sql/function/string/test_jaccard.test, test/sql/function/string/test_jaro_winkler.test. Done '
             'when: those pass unchanged.'),
            ('E18.31', 'URL, path and byte-size functions', F, 'p2',
             'Upstream: extension/core_functions/scalar/string/url_encode.cpp, '
             'extension/core_functions/scalar/string/parse_path.cpp, '
             'extension/core_functions/scalar/string/format_bytes.cpp, '
             'extension/core_functions/scalar/string/parse_formatted_bytes.cpp. Loup: '
             'source/extension/core_functions/scalar/string/. url_encode, url_decode, parse_path, parse_dirname, '
             'parse_dirpath, parse_filename (separator options system/both_slash/forward_slash/backslash), '
             'format_bytes/formatReadableSize (KiB), formatReadableDecimalSize (kB), parse_formatted_bytes. '
             'Depends on: E32. Tests: test/sql/function/string/test_url_encode.test, '
             'test/sql/function/string/parse_path.test, test/sql/function/string/parse_path_windows.test, '
             'test/sql/function/string/format_bytes.test, test/sql/function/string/parse_formatted_bytes.test. '
             'Done when: those pass unchanged.'),
            ('E18.32', 'printf and format', F, 'p1',
             'Upstream: extension/core_functions/scalar/string/printf.cpp. Loup: '
             'source/extension/core_functions/scalar/string/printf.loup. Binding (every argument type cast to '
             'the type the format engine takes, nested values formatted as text) and the per-row call into the '
             "E32 fmt-style engine for format() and its printf-style engine for printf(); upstream's error texts "
             'for bad specifiers and argument counts. Depends on: E32. Tests: '
             'test/sql/function/string/test_printf.test, test/sql/function/string/test_format.test, '
             'test/sql/function/string/test_format_extensions.test. Done when: those pass unchanged.'),
            ('E18.33', 'LIKE, ILIKE, GLOB and SIMILAR TO', F, 'p1',
             'Upstream: src/function/scalar/string/like.cpp. Loup: source/function/scalar/string/like.loup. '
             'The LikeMatcher segment matcher for constant patterns, the generic matcher with ESCAPE '
             '(like_escape, not_like_escape, ilike_escape, not_ilike_escape, ~~, !~~, ~~*, !~~*, ~~~ for GLOB), '
             'the ASCII ILIKE fast path and Unicode case folding otherwise, "Like pattern must not end with '
             'escape character!" and the invalid-escape error. SIMILAR TO binds to regexp_full_match (E18.34). '
             'Depends on: E30, E18.34. Tests: test/sql/function/string/test_like.test, '
             'test/sql/function/string/test_like_escape.test, test/sql/function/string/test_ilike.test, '
             'test/sql/function/string/test_ilike_escape.test, test/sql/function/string/test_glob.test, '
             'test/sql/function/string/test_similar_to.test, test/sql/function/string/like_unicode.test, '
             'test/sql/function/string/test_issue_1812.test, test/sql/collate/collate_like.test. Done when: '
             'those pass unchanged.'),
            ('E18.34', 'Regular expression functions', F, 'p1',
             'Upstream: src/function/scalar/string/regexp.cpp, src/function/scalar/string/regexp/regexp_extract_all.cpp, '
             'src/function/scalar/string/regexp/regexp_util.cpp, src/function/scalar/string/regexp_escape.cpp, '
             'src/include/duckdb/function/scalar/regexp.hpp. Loup: source/function/scalar/string/regexp.loup. '
             'regexp_matches, regexp_full_match, regexp_replace (g option), regexp_extract (group index 0-9 or a '
             'list of names giving a STRUCT), regexp_extract_all (also with names), regexp_escape; the options '
             "string ('c', 'i', 'l', 'm', 'n', 'p', 's', 'g') and its errors; constant patterns compiled at bind, "
             'others per row with a cache. Engine from E28. Depends on: E28. Tests: '
             'test/sql/function/string/regex_capture.test, test/sql/function/string/regex_escape.test, '
             'test/sql/function/string/regex_extract.test, test/sql/function/string/regex_extract_all.test, '
             'test/sql/function/string/regex_extract_all_struct.test, test/sql/function/string/regex_replace.test, '
             'test/sql/function/string/regex_search.test, test/sql/function/string/regex_filter_pushdown.test, '
             'test/sql/function/string/regexp_unicode_literal.test, '
             'test/sql/function/string/regexp_split_to_table.test. Done when: those pass unchanged.'),
            ('E18.35', 'Unicode normalization functions and the built-in collations', F, 'p1',
             'Upstream: src/function/scalar/string/nfc_normalize.cpp, src/function/scalar/string/strip_accents.cpp, '
             'src/include/duckdb/planner/collation_binding.hpp. Loup: source/function/scalar/string/. '
             'nfc_normalize and strip_accents (on E30), and the collations they back: nocase (lower), noaccent '
             '(strip_accents), nfc, combinable as NOCASE.NOACCENT, with default_collation; the binder side is '
             'E07, ICU collations are E31. Depends on: E07, E30. Tests: test/sql/function/string/strip_accents.test, '
             'test/sql/function/string/test_complex_unicode.test, test/sql/collate, '
             'test/sql/settings/setting_collation.test. Done when: test/sql/collate passes unchanged apart from '
             'the ICU files (with E31), and the two string files pass.'),
            ('E18.36', 'Hash and digest functions', F, 'p1',
             'Upstream: src/function/scalar/string/md5.cpp, src/function/scalar/string/sha1.cpp, '
             'src/function/scalar/string/sha256.cpp, extension/core_functions/scalar/generic/hash.cpp. Loup: '
             'source/function/scalar/string/, source/extension/core_functions/scalar/generic/hash.loup. md5, '
             'md5_number (UHUGEINT from the digest bytes in upstream byte order), sha1, sha256 on VARCHAR and '
             "BLOB, hash() of any number of arguments of any type with DuckDB's own bit-exact hash (E02). MD5 and "
             'SHA-1 come from E33 (not in Loup Lite), SHA-256 from loup.crypto.hash. Depends on: E02, E33. Tests: '
             'test/sql/function/string/md5.test, test/sql/function/string/sha1.test, '
             'test/sql/function/string/sha256.test, test/sql/function/generic/hash_func.test. Done when: those '
             'pass unchanged.'),
            ('E18.37', 'String suite and string performance', T, 'p1',
             'Tests: test/sql/function/string. Done when: test/sql/function/string (76 files) passes unchanged, '
             'and benchmark/micro/string/*.benchmark (25) plus benchmark/micro/list/string_split*.benchmark are '
             'within 2x of the reference build.'),
        ]},
        {"key": 'E18.s5', "title": 'Dates and times', "items": [
            ('E18.38', 'strftime/strptime format engine', F, 'p1',
             'Upstream: src/function/scalar/strftime_format.cpp, src/include/duckdb/function/scalar/strftime_format.hpp. '
             'Loup: source/function/scalar/strftime_format.loup. One upstream file of 1,631 lines that cannot be '
             'split by path: StrTimeFormat specifier parsing (%a..%Z, %-d style unpadded forms, %f, %n, %g, %G '
             'ISO year, %j, %U/%W/%V weeks, %z/%Z), StrfTimeFormat length pre-computation and writing, and '
             'StrpTimeFormat parsing with strict and lenient modes and the "Could not parse string ... according '
             'to format specifier" error with the caret position. Also used by E21 (CSV dateformat) and E31 '
             '(ICU strftime). Depends on: E03. Tests: test/sql/function/date/test_strftime.test, '
             'test/sql/function/date/test_strftime_exhaustive.test, test/sql/function/timestamp/test_strptime.test. '
             'Done when: unit tests for every specifier both ways pass and those files pass unchanged.'),
            ('E18.39', 'strftime, strptime and try_strptime functions', F, 'p1',
             'Upstream: src/function/scalar/date/strftime.cpp. Loup: source/function/scalar/date/strftime.loup. '
             'Bind-time format parsing for constant formats, a list of formats for strptime (first match wins), '
             'TIMESTAMP_NS results for %n, TIMESTAMPTZ results when %z/%Z appear, try_strptime giving NULL. '
             'Depends on: E18.38. Tests: test/sql/function/timestamp/test_strftime_timestamp.test, '
             'test/sql/function/timestamp/test_strftime_timestamp_ns.test, '
             'test/sql/function/timestamp/test_try_strptime.test. Done when: those pass unchanged, and '
             'benchmark/micro/cast/strftime.benchmark and strptime.benchmark are within 2x of the reference.'),
            ('E18.40', 'date_part and the extract specifier functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/date/date_part.cpp. Loup: '
             'source/extension/core_functions/scalar/date/date_part.loup. One upstream file of 2,433 lines that '
             'cannot be split by path; this item ports the per-specifier kernels: year, month, day, '
             'dayofmonth, decade, century, millennium, quarter, dayofweek, isodow, dayofyear, week, weekofyear, '
             'weekday, isoyear, yearweek, era, julian, epoch, epoch_ms, epoch_us, epoch_ns, microsecond, '
             'millisecond, second, minute, hour, nanosecond, last_day, dayname, monthname, timezone, '
             'timezone_hour, timezone_minute, make_timestamp_ms, for DATE, TIMESTAMP(_NS), TIME(_NS), TIMETZ and '
             'INTERVAL, with infinite inputs giving NULL. Depends on: E03. Tests: test/sql/function/date/test_extract.test, '
             'test/sql/function/date/test_extract_year.test, test/sql/function/date/test_extract_month.test, '
             'test/sql/function/date/test_extract_edge_cases.test, test/sql/function/time/test_extract.test, '
             'test/sql/function/timetz/test_extract.test, test/sql/function/interval/test_extract.test, '
             'test/sql/function/timestamp/test_extract.test, test/sql/function/timestamp/test_extract_ms.test, '
             'test/sql/function/timestamp/epoch.test, test/sql/function/time/epoch.test. Done when: those pass '
             'unchanged.'),
            ('E18.41', 'date_part with a list of parts, and date_part statistics', F, 'p1',
             'Upstream: StructDatePart and the statistics propagation in date_part.cpp, the file E18.40 '
             'carries. Loup: source/extension/core_functions/scalar/date/date_part.loup. '
             "date_part(['year', 'month', ...], ts) returning a STRUCT, part-name validation errors, "
             'datepart/extract binding by constant specifier, and statistics propagation (min/max of the part '
             'from the column zone map) that the optimizer uses for pruning. Depends on: E18.40, E14. Tests: '
             'test/sql/function/date/test_date_part.test, test/sql/function/date/date_part_stats.test, '
             'test/sql/function/time/test_date_part.test, test/sql/function/time/test_extract_stats.test, '
             'test/sql/function/timetz/test_date_part.test, test/sql/function/interval/test_date_part.test, '
             'test/sql/function/timestamp/test_date_part.test. Done when: those pass unchanged and '
             'benchmark/micro/date/extract_struct.benchmark is within 2x of the reference.'),
            ('E18.42', 'date_trunc and time_bucket', F, 'p1',
             'Upstream: extension/core_functions/scalar/date/date_trunc.cpp, '
             'extension/core_functions/scalar/date/time_bucket.cpp. Loup: source/extension/core_functions/scalar/date/. '
             'date_trunc/datetrunc for every specifier on DATE, TIMESTAMP and INTERVAL (DATE results for '
             'constant date-level specifiers, statistics propagation); time_bucket with width, offset and '
             'origin, the default origin 2000-01-03, and month-based widths. Depends on: E18.40. Tests: '
             'test/sql/function/date/test_date_trunc.test, test/sql/function/date/date_trunc_4202.test, '
             'test/sql/function/date/date_trunc_stats.test, test/sql/function/interval/test_interval_trunc.test, '
             'test/sql/function/date/test_time_bucket_date.test, '
             'test/sql/function/timestamp/test_time_bucket_timestamp.test. Done when: those pass unchanged.'),
            ('E18.43', 'date_diff and date_sub', F, 'p1',
             'Upstream: extension/core_functions/scalar/date/date_diff.cpp, '
             'extension/core_functions/scalar/date/date_sub.cpp. Loup: source/extension/core_functions/scalar/date/. '
             'date_diff/datediff counts boundaries crossed, date_sub/datesub counts full units elapsed, per '
             'specifier for DATE, TIME and TIMESTAMP, with overflow at extreme dates. Depends on: E18.40. Tests: '
             'test/sql/function/date/date_add.test, test/sql/function/date/date_diff_extreme_dates.test, '
             'test/sql/function/timestamp/date_diff.test_slow, test/sql/function/timestamp/date_sub.test_slow, '
             'test/sql/function/timestamp/test_date_diff_epoch.test. Done when: those pass unchanged.'),
            ('E18.44', 'Date constructors, epoch conversions, intervals, age and current time', F, 'p1',
             'Upstream: extension/core_functions/scalar/date/make_date.cpp, extension/core_functions/scalar/date/epoch.cpp, '
             'extension/core_functions/scalar/date/to_interval.cpp, src/include/duckdb/function/to_interval.hpp, '
             'extension/core_functions/scalar/date/age.cpp, extension/core_functions/scalar/date/current.cpp. Loup: '
             'source/extension/core_functions/scalar/date/. make_date (also from a STRUCT), make_time, '
             'make_timestamp, make_timestamp_ns, to_timestamp, normalized_interval, timetz_byte_comparable, '
             'to_years ... to_microseconds with overflow errors, age, get_current_timestamp/now/'
             'transaction_timestamp (fixed per transaction). Depends on: E03, E15. Tests: '
             'test/sql/function/timestamp/make_date.test, test/sql/function/timestamp/age.test, '
             'test/sql/function/timestamp/current_timestamp.test, test/sql/function/timestamp/current_time.test, '
             'test/sql/function/timestamp/test_now.test, test/sql/function/timestamp/test_now_prepared.test, '
             'test/sql/function/interval/test_interval_muldiv.test, test/sql/function/timetz/timetz_group_by.test. '
             'Done when: those pass unchanged.'),
            ('E18.45', 'Date and time suites and performance', T, 'p1',
             'Tests: test/sql/function/date, test/sql/function/time, test/sql/function/timetz, '
             'test/sql/function/interval, test/sql/function/timestamp. Done when: test/sql/function/date (14), '
             'time (4), timetz (4, the ICU cast file with E31), interval (4) and the 17 non-ICU files of '
             'test/sql/function/timestamp pass unchanged, and benchmark/micro/date/*.benchmark (non-ICU) and '
             'benchmark/micro/timestamp/*.benchmark are within 2x of the reference.'),
        ]},
        {"key": 'E18.s6', "title": 'Lists, arrays and lambdas', "items": [
            ('E18.46', 'List element access and search', F, 'p1',
             'Upstream: src/function/scalar/list/list_extract.cpp, src/function/scalar/list/contains_or_position.cpp, '
             'src/include/duckdb/function/scalar/list/contains_or_position.hpp, src/function/scalar/list/list_select.cpp, '
             'src/function/scalar/list/list_zip.cpp, src/function/scalar/list/list_resize.cpp, '
             'src/function/scalar/list/list_intersect.cpp, src/function/scalar/nested_functions.cpp, '
             'src/include/duckdb/function/scalar/nested_functions.hpp. Loup: source/function/scalar/list/. '
             'list_extract/list_element/array_extract (1-based, negative from the end, also on strings), '
             'list_contains/list_has/array_contains/array_has, list_position/list_indexof (NaN and NULL '
             'semantics), list_select, list_where, list_zip (truncate flag), list_resize, list_intersect. '
             'Depends on: E03, E04. Tests: test/sql/function/list/list_contains.test, '
             'test/sql/function/list/list_position.test, test/sql/function/list/list_position_nan.test, '
             'test/sql/function/list/list_select.test_slow, test/sql/function/list/list_where.test, '
             'test/sql/function/list/list_zip.test, test/sql/function/list/list_resize.test, '
             'test/sql/function/list/list_resize.test_slow, test/sql/function/list/list_resize_error.test, '
             'test/sql/function/list/list_resize_types.test_slow, test/sql/function/list/list_intersect.test, '
             'test/sql/function/string/test_array_extract.test, '
             'test/sql/function/nested/array_extract_unnamed_struct.test. Done when: those pass unchanged and '
             'benchmark/micro/list/list_extract*.benchmark are within 2x of the reference.'),
            ('E18.47', 'List construction, slicing, flatten and range', F, 'p1',
             'Upstream: extension/core_functions/scalar/list/list_value.cpp, '
             'extension/core_functions/scalar/list/array_slice.cpp, extension/core_functions/scalar/list/flatten.cpp, '
             'extension/core_functions/scalar/list/range.cpp. Loup: source/extension/core_functions/scalar/list/. '
             'list_value/list_pack and [..] literals over every child type, unpivot_list, list_slice/array_slice '
             'with step and negative bounds (also on strings and blobs), flatten, range and generate_series '
             'returning lists (integer and timestamp, inclusive vs exclusive end, the "too many elements" error). '
             'Depends on: E03. Tests: test/sql/function/list/list_value_arrays.test, '
             'test/sql/function/list/list_value_nested_lists.test, test/sql/function/list/list_value_primitive.test_slow, '
             'test/sql/function/list/list_value_structs.test, test/sql/function/list/list_value.test_slow, '
             'test/sql/function/list/flatten.test, test/sql/function/list/generate_series.test, '
             'test/sql/function/list/generate_series_timestamp.test, test/sql/function/list/generate_subscripts.test, '
             'test/sql/function/string/test_string_slice.test, test/sql/function/string/test_string_array_slice.test, '
             'test/sql/function/blob/test_blob_array_slice.test. Done when: those pass unchanged and '
             'benchmark/micro/list/list_value*.benchmark are within 2x of the reference.'),
            ('E18.48', 'list_sort, list_distinct, list_aggregate and list_has_any/all', F, 'p1',
             'Upstream: extension/core_functions/scalar/list/list_sort.cpp, '
             'extension/core_functions/scalar/list/list_aggregates.cpp, '
             'extension/core_functions/scalar/list/list_has_any_or_all.cpp. Loup: '
             'source/extension/core_functions/scalar/list/. list_sort/array_sort, list_reverse_sort, '
             'list_grade_up (on sort keys, with ASC/DESC and NULLS FIRST/LAST arguments and the default_order '
             'settings), list_aggregate/list_aggr/aggregate and the list_<aggregate> shorthands running any '
             'E19 aggregate over each list, list_distinct, list_unique, list_has_any/&&, list_has_all/@>/<@. '
             'Depends on: E04, E12, E19. Tests: test/sql/function/list/list_sort.test_slow, '
             'test/sql/function/list/list_sort_having.test, test/sql/function/list/list_sort_vector_types.test, '
             'test/sql/function/list/list_grade_up.test_slow, test/sql/function/list/list_reverse.test, '
             'test/sql/function/list/list_reverse.test_slow, test/sql/function/list/list_reverse_all_types.test_slow, '
             'test/sql/function/list/list_distinct.test, test/sql/function/list/list_unique.test, '
             'test/sql/function/list/list_has_any_and_has_all.test, test/sql/function/list/list_has_any_and_all.test_slow, '
             'test/sql/function/list/aggregates. Done when: those pass unchanged.'),
            ('E18.49', 'ARRAY functions and vector distances', F, 'p2',
             'Upstream: extension/core_functions/scalar/array/array_functions.cpp, '
             'extension/core_functions/scalar/array/array_value.cpp, extension/core_functions/scalar/list/list_distance.cpp, '
             'extension/core_functions/include/core_functions/array_kernels.hpp. Loup: '
             'source/extension/core_functions/scalar/array/, source/extension/core_functions/scalar/list/. '
             'array_value, array_cross_product, array_cosine_similarity, array_cosine_distance, array_distance, '
             'array_inner_product/array_dot_product, array_negative_inner_product, and the list_ variants with '
             '<=> and <-> operators; float and double kernels summed in upstream order so results are '
             'bit-identical. Depends on: E03, E18.24. Tests: test/sql/function/array, '
             'test/sql/function/list/list_distance.test, test/sql/function/list/list_cosine_similarity.test, '
             'test/sql/function/list/list_inner_product.test, test/sql/types/nested/array. Done when: '
             'test/sql/function/array (9) and those files pass unchanged.'),
            ('E18.50', 'Lambda functions: list_transform, list_filter, list_reduce', F, 'p1',
             'Upstream: extension/core_functions/lambda_functions.cpp, src/include/duckdb/function/lambda_functions.hpp, '
             'extension/core_functions/scalar/list/list_transform.cpp, extension/core_functions/scalar/list/list_filter.cpp, '
             'extension/core_functions/scalar/list/list_reduce.cpp. Loup: '
             'source/extension/core_functions/lambda_functions.loup. Executing a bound lambda expression over '
             'list children in slices of STANDARD_VECTOR_SIZE with captured columns, the index parameter, '
             'list comprehensions, reduce with and without an initial value ("Cannot perform list_reduce on an '
             'empty input list"), and the deprecated single-arrow syntax warnings. Depends on: E07, E09. Tests: '
             'test/sql/function/list/lambdas, test/sql/function/list/lambda_constant_null.test, '
             'test/sql/function/list/test_lambda_with_struct_aliases.test. Done when: '
             'test/sql/function/list/lambdas (incl. arrow/) passes unchanged, and benchmark/micro/lambdas are '
             'within 2x of the reference.'),
            ('E18.51', 'List suite and list performance', T, 'p1',
             'Tests: test/sql/function/list. Done when: test/sql/function/list (114 files, the ICU '
             'generate_series file with E31) passes unchanged and benchmark/micro/list/*.benchmark are within 2x '
             'of the reference build.'),
        ]},
        {"key": 'E18.s7', "title": 'Structs, maps, unions and other types', "items": [
            ('E18.52', 'STRUCT functions', F, 'p1',
             'Upstream: src/function/scalar/struct/struct_extract.cpp, src/function/scalar/struct/struct_pack.cpp, '
             'src/function/scalar/struct/struct_concat.cpp, src/function/scalar/struct/struct_contains.cpp, '
             'src/include/duckdb/function/scalar/struct_utils.hpp, extension/core_functions/scalar/struct/struct_insert.cpp, '
             'extension/core_functions/scalar/struct/struct_keys.cpp, extension/core_functions/scalar/struct/struct_update.cpp, '
             'extension/core_functions/scalar/struct/struct_values.cpp. Loup: source/function/scalar/struct/, '
             'source/extension/core_functions/scalar/struct/. struct_extract (by name, case-insensitive, and by '
             'index), struct_extract_at, struct_pack and row (unnamed), struct_concat, struct_contains/struct_has, '
             'struct_position/struct_indexof, struct_insert, struct_update, struct_keys, struct_values; '
             'statistics propagation through struct_extract. Depends on: E03. Tests: '
             'test/sql/function/nested/test_struct_insert.test, test/sql/function/nested/test_struct_update.test, '
             'test/sql/function/nested/test_issue_5437.test, test/sql/types/struct. Done when: '
             'test/sql/function/nested (4) and test/sql/types/struct pass unchanged.'),
            ('E18.53', 'remap_struct', F, 'p2',
             'Upstream: src/function/scalar/struct/remap_struct.cpp. Loup: source/function/scalar/struct/remap_struct.loup. '
             'remap_struct(input, target_type, mapping, defaults): recursive renaming, reordering, dropping and '
             'defaulting of STRUCT fields inside LISTs and MAPs, with its validation errors; the multi-file '
             'readers use it for schema evolution (E21, E23). Depends on: E18.52. Tests: test/sql/types/struct. '
             'Done when: unit tests covering every mapping case pass and the remap_struct cases in '
             'test/sql/types/struct pass unchanged.'),
            ('E18.54', 'MAP and UNION functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/map/map.cpp, extension/core_functions/scalar/map/map_concat.cpp, '
             'extension/core_functions/scalar/map/map_entries.cpp, extension/core_functions/scalar/map/map_extract.cpp, '
             'extension/core_functions/scalar/map/map_from_entries.cpp, '
             'extension/core_functions/scalar/map/map_keys_values.cpp, extension/core_functions/scalar/map/cardinality.cpp, '
             'extension/core_functions/scalar/map/switch.cpp, src/function/scalar/map/map_contains.cpp, '
             'extension/core_functions/scalar/union/union_extract.cpp, extension/core_functions/scalar/union/union_tag.cpp, '
             'extension/core_functions/scalar/union/union_value.cpp. Loup: '
             'source/extension/core_functions/scalar/map/, source/extension/core_functions/scalar/union/, '
             'source/function/scalar/map/. map (duplicate and NULL key errors), map_concat (last wins), '
             'map_entries, map_extract/element_at, map_extract_value, map_from_entries, map_keys, map_values, '
             'map_contains, cardinality, switch; union_extract, union_tag (an ENUM of the member names), '
             'union_value. Depends on: E03. Tests: test/sql/function/array/array_and_map.test, '
             'test/sql/types/map, test/sql/types/union. Done when: test/sql/types/map and test/sql/types/union '
             'pass unchanged, and benchmark/micro/map/*.benchmark are within 2x of the reference.'),
            ('E18.55', 'Blob encoding and ENUM functions', F, 'p2',
             'Upstream: extension/core_functions/scalar/blob/base64.cpp, extension/core_functions/scalar/blob/encode.cpp, '
             'extension/core_functions/scalar/enum/enum_functions.cpp. Loup: '
             'source/extension/core_functions/scalar/blob/, source/extension/core_functions/scalar/enum/. '
             'to_base64/base64 and from_base64 (padding errors), encode and decode (invalid UTF-8 error), '
             'enum_first, enum_last, enum_code, enum_range, enum_range_boundary (bound on the type only). '
             'Tests: test/sql/function/blob/base64.test, test/sql/function/blob/encode.test, test/sql/function/enum. '
             'Done when: those pass unchanged.'),
            ('E18.56', 'random, setseed and UUID functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/random/random.cpp, '
             'extension/core_functions/scalar/random/setseed.cpp. Loup: source/extension/core_functions/scalar/random/. '
             'random (per-thread PCG state from E02), setseed (range check, then the same sequence as the '
             'reference), uuid/gen_random_uuid/uuidv4, uuidv7 (millisecond timestamp and monotonic counter '
             'bits), uuid_extract_version, uuid_extract_timestamp. Depends on: E02. Tests: test/sql/function/uuid, '
             'test/sql/function/numeric/test_random.test, test/sql/function/numeric/set_seed_for_sample.test. '
             'Done when: those pass unchanged and benchmark/micro/functions/random*.benchmark are within 2x of '
             'the reference.'),
            ('E18.57', 'GEOMETRY functions and casts', F, 'p2',
             'Upstream: src/function/scalar/geometry/geometry_functions.cpp, src/function/cast/geo_casts.cpp, '
             'src/include/duckdb/function/scalar/geometry_functions.hpp. Loup: source/function/scalar/geometry/, '
             'source/function/cast/geo_casts.loup. st_geomfromwkb, st_aswkb/st_asbinary, st_astext/st_aswkt, '
             'st_intersects_extent/&&, st_crs, st_setcrs, and GEOMETRY to and from WKB and WKT text (on the E03 '
             'geometry type, with CRS handling). Depends on: E03. Tests: test/sql/types/geo. Done when: '
             'test/sql/types/geo (28) passes unchanged.'),
            ('E18.58', 'VARIANT functions and shredding', F, 'p2',
             'Upstream: src/function/scalar/variant/variant_extract.cpp, src/function/scalar/variant/variant_normalize.cpp, '
             'src/function/scalar/variant/variant_typeof.cpp, src/function/scalar/variant/variant_utils.cpp, '
             'src/include/duckdb/function/scalar/variant_utils.hpp, src/function/variant/variant_shredding.cpp, '
             'src/include/duckdb/function/variant/variant_shredding.hpp, src/include/duckdb/function/variant/variant_normalize.hpp, '
             'src/include/duckdb/function/variant/variant_value_convert.hpp. Loup: source/function/scalar/variant/, '
             'source/function/variant/. variant_extract by key and index paths, variant_typeof, '
             'variant_normalize (sorted keys, deduplicated dictionaries), and shredding into typed columns as '
             'storage and Parquet write it (layout byte-compatible). Depends on: E18.15. Tests: '
             'test/sql/function/variant/variant_extract.test, test/sql/function/variant/variant_typeof.test, '
             'test/sql/function/variant/variant_shredded_extract_nested.test, test/sql/types/variant. Done when: '
             'test/sql/function/variant (4) passes unchanged.'),
        ]},
        {"key": 'E18.s8', "title": 'Generic and system functions, and the function suite', "items": [
            ('E18.59', 'Generic functions', F, 'p1',
             'Upstream: src/function/scalar/generic/constant_or_null.cpp, src/function/scalar/generic/error.cpp, '
             'src/include/duckdb/function/scalar/generic_common.hpp, extension/core_functions/scalar/generic/alias.cpp, '
             'extension/core_functions/scalar/generic/can_implicitly_cast.cpp, '
             'extension/core_functions/scalar/generic/cast_to_type.cpp, extension/core_functions/scalar/generic/current_setting.cpp, '
             'extension/core_functions/scalar/generic/least.cpp, extension/core_functions/scalar/generic/replace_type.cpp, '
             'extension/core_functions/scalar/generic/stats.cpp, extension/core_functions/scalar/generic/type_functions.cpp. '
             'Loup: source/function/scalar/generic/, source/extension/core_functions/scalar/generic/. '
             'constant_or_null, error (throws at execution, not at bind), alias, can_cast_implicitly, '
             'cast_to_type, replace_type, current_setting (did-you-mean error for unknown settings), least and '
             'greatest over every type incl. nested and ENUM (NULLs ignored), stats (the statistics text format of '
             'E14), typeof, get_type, make_type. Depends on: E14, E18.3, E24. Tests: '
             'test/sql/function/generic/constant_or_null.test, test/sql/function/generic/error.test, '
             'test/sql/function/generic/cast_to_type.test, test/sql/function/generic/replace_type.test, '
             'test/sql/function/generic/test_set.test, test/sql/function/generic/test_least_greatest.test, '
             'test/sql/function/generic/least_greatest_enum.test, test/sql/function/generic/least_greatest_types.test, '
             'test/sql/function/generic/test_stats.test, test/sql/types/test_typeof.test, test/sql/types/alias. '
             'Done when: those pass unchanged.'),
            ('E18.60', 'Session, transaction and logging functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/generic/system_functions.cpp, '
             'src/function/scalar/system/current_connection_id.cpp, src/function/scalar/system/current_query_id.cpp, '
             'src/function/scalar/system/current_transaction_id.cpp, src/function/scalar/system/write_log.cpp, '
             'src/function/scalar/system/parse_log_message.cpp, src/include/duckdb/function/scalar/system_functions.hpp, '
             'src/include/duckdb/function/scalar/sequence_utils.hpp. '
             'Loup: source/function/scalar/system/, source/extension/core_functions/scalar/generic/. current_query, '
             'current_schema, current_schemas, current_database, in_search_path, txid_current, version (the '
             'reference version string), current_connection_id, current_query_id, current_transaction_id, '
             'write_log (levels, scopes and the return-value pass-through), parse_duckdb_log_message; plus '
             "the NextvalBindData header that E16's nextval/currval bind with. Depends on: "
             'E15, E24. Tests: test/sql/function/generic/test_connection_count.test, test/sql/logging. Done when: '
             'those pass unchanged.'),
            ('E18.61', 'equi_width_bins, sleep_ms and vector_type', F, 'p2',
             'Upstream: extension/core_functions/scalar/generic/binning.cpp, extension/core_functions/scalar/debug/sleep.cpp, '
             'extension/core_functions/scalar/debug/vector_type.cpp. Loup: '
             'source/extension/core_functions/scalar/generic/binning.loup, source/extension/core_functions/scalar/debug/. '
             'equi_width_bins with nice_rounding for integers, doubles and timestamps (bin boundaries must be '
             'bit-identical), sleep_ms (through the E01 clock), vector_type (the vector-type names FLAT, '
             'CONSTANT, DICTIONARY, SEQUENCE, FSST as the engine sees them). Depends on: E01, E03. Tests: '
             'test/sql/aggregate/aggregates/binning.test, test/sql/function/generic/test_sleep.test, '
             'test/sql/vector_types. Done when: those pass unchanged.'),
            ('E18.62', 'Function suite sweep', T, 'p1',
             'Upstream: third_party/snowball/ (dropped: the Snowball stemmers are used only by the out-of-tree '
             'fts extension, out of scope by D1). Tests: test/sql/function/generic, test/sql/function/blob, '
             'test/sql/function/enum, test/sql/function/uuid, test/sql/function/nested, test/sql/function/array, '
             'test/sql/function/variant, test/sql/function/table. Done when: test/sql/function (361 files, less '
             'the 22 autocomplete files owned by E05 and the ICU files owned by E31) passes unchanged; the '
             'CASE, BETWEEN and IN files of test/sql/function/generic pass with E09.'),
            ('E18.63', 'Unit tests for function kernels', T, 'p2',
             'Loup: tests/unit/function/scalar/, tests/unit/function/cast/. Kernel tests the SQL suite does not '
             'reach directly: every kernel on flat, constant and dictionary inputs with selection vectors, '
             'VARCHAR with NUL bytes and invalid UTF-8, the string-to-nested cast state machine on malformed '
             'inputs, and the overflow boundary of every checked arithmetic kernel. Depends on: E18.1. Done '
             'when: `loup test tests/unit/function` passes in CI.'),
            ('E18.64', 'Native leak check over the function suite', T, 'p2',
             'Run test/sql/function and test/sql/cast natively under tools/leakcheck (E35): string kernels that '
             'allocate result strings, regex and LIKE matchers cached in local state, lambda execution state, '
             'and cast local states must free everything per query. Depends on: E35. Done when: zero leaks '
             'reported over both directories, and a 10,000-iteration loop of the string and list benchmarks '
             'keeps resident memory flat.'),
        ]},
    ],
}
