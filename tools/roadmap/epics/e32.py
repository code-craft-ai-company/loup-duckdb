"""E32 Number formatting and parsing (replaces fmt and fast_float) (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E32', "title": 'E32 Number formatting and parsing (replaces fmt and fast_float)',
    "start": '2027-01-18', "end": '2027-04-30',
    "segments": [
        {"key": 'E32.s1', "title": 'Design and floating point', "items": [
            ('E32.1', 'Design: number text conversion without libc, pinned to fmt 6.1.2 and DuckDB\'s fast_float', T, 'p1',
             'Upstream: third_party/fmt/, third_party/fast_float/. '
             'Loup: source/lib/fmt/, source/lib/fast_float/. '
             'A design note. Call sites of the vendored fmt 6.1.2 (patched by DuckDB for hugeint and thousands '
             'separators): src/common/operator/string_cast.cpp (float and double to VARCHAR with "{}"), '
             'src/common/types/geometry.cpp (WKT output), src/common/operator/cast_operators.cpp (pointer as '
             '"0x{:x}"), src/common/exception_format_value.cpp (StringUtil::Format, every error message), '
             'src/common/tree_renderer/yaml_tree_renderer.cpp ("\\u%04x"), '
             'extension/core_functions/scalar/string/printf.cpp, and the two-digit table used by '
             'src/include/duckdb/common/types/cast_helpers.hpp and src/function/scalar/strftime_format.cpp. Call '
             'sites of the vendored fast_float (modified with strict mode and a decimal separator): '
             'src/include/duckdb/common/operator/double_cast_operator.hpp, src/common/types/geometry.cpp, '
             'src/common/types/geometry_crs.cpp. fmt falls back to the C library snprintf for precisions above 17, '
             'for Grisu failures and for %a; Loup has no libc, so those paths need an exact implementation. '
             'Record whether the Loup runtime already offers shortest round-trip printing and correctly rounded '
             'parsing; it is used only if its output text is identical. '
             'Depends on: E00. '
             'Done when: the note is reviewed and the source/lib/fmt interface is fixed for E02, E04 and E18.'),
            ('E32.2', 'Shortest round-trip float and double to text', F, 'p1',
             'Upstream: third_party/fmt/include/fmt/format-inl.h. '
             'Loup: source/lib/fmt/float_shortest.loup. '
             'fmt "{}" for float and double exactly as 6.1.2 prints it: shortest digits that round-trip (Grisu '
             'with the bigint fallback_format; floats use single-precision boundaries), fixed notation when the '
             'decimal exponent is in [-4, 16) and otherwise exponent form such as 1e+16 or 1.5e-07, "-0", inf and '
             'nan spellings; used by DOUBLE/FLOAT to VARCHAR and WKT output. '
             'Depends on: E32.1. '
             'Tests: test/sql/types/float/ieee_floating_points.test, test/sql/types/float/nan_cast.test, '
             'test/sql/types/float/infinity_test.test. '
             'Done when: the listed tests pass and 10^8 random bit patterns plus the edge-case corpus print '
             'identically to the reference (E32.9).'),
            ('E32.3', 'Correctly rounded fixed and exponent formatting at any precision', F, 'p1',
             'Upstream: third_party/fmt/include/fmt/format.h. '
             'Loup: source/lib/fmt/float_precision.loup. '
             'The precision paths of fmt (%f, %e, %g, %.Nf, {:.Nf}, {:e}): Grisu with a precision and, where fmt '
             'calls snprintf (precision above 17, Grisu failure, %a hexadecimal floats), an exact big-integer '
             'decimal expansion that prints what glibc printf prints, including round-half-even on exact ties '
             'and trailing-zero removal for %g. '
             'Depends on: E32.2. '
             'Done when: a corpus of doubles at precisions 0-40 in every conversion equals the reference.'),
            ('E32.4', 'Correctly rounded float parsing with strict mode and decimal separator', F, 'p1',
             'Upstream: third_party/fast_float/fast_float/fast_float.h. Loup: '
             'source/lib/fast_float/parse.loup. from_chars for float and double: the fast path, Eisel-Lemire, '
             'and the big-decimal fallback for hard cases, so every input rounds to the nearest double; '
             "DuckDB's changes (the decimal_separator argument used by CSV with decimal_separator=',', strict "
             'mode rejecting leading plus, leading zeros and trailing text), inf/infinity/nan spellings, and '
             "TryDoubleCast's whitespace handling. Callers: VARCHAR to DOUBLE casts, the CSV reader, WKT and "
             'CRS parsing. Depends on: E32.1, E04. Tests: test/sql/types/float/nan_test.test. Done when: the '
             'hard-case corpus (E32.9) parses to the same bits as the reference and the test passes.'),
        ]},
        {"key": 'E32.s2', "title": 'Formatting engines and the SQL functions', "items": [
            ('E32.5', 'printf-style formatting engine', F, 'p1',
             'Upstream: third_party/fmt/include/fmt/printf.h. '
             'Loup: source/lib/fmt/printf.loup. '
             'fmt::vsprintf with the printf context as DuckDB uses it: flags (-, +, space, #, 0), width and '
             'precision including *, length modifiers accepted and ignored, %s %d %i %u %x %X %o %c %e %f %g %a %p '
             '%%, hugeint and uhugeint arguments, the DuckDB thousands-separator flags (%,d %.d %_d %\'d), and '
             "fmt's error messages for bad format strings. Used by StringUtil::Format "
             '(src/common/exception_format_value.cpp, E02), so every error message depends on it. '
             'Depends on: E32.3. '
             'Tests: test/sql/function/string/test_printf.test. '
             'Done when: the test passes and a format-string corpus with mixed arguments renders identically to '
             'the reference.'),
            ('E32.6', 'Brace-style formatting engine', F, 'p1',
             'Upstream: third_party/fmt/include/fmt/core.h, third_party/fmt/format.cc, third_party/fmt/include/fmt/ostream.h. '
             'Loup: source/lib/fmt/format.loup. '
             'fmt::vformat: {} and {n} replacement fields, format specs (fill, align, sign, #, 0, width, '
             'precision, type), the DuckDB separators {:,} and {:_}, hugeint arguments, and the error text for '
             'malformed fields; also the "0x{:x}" pointer cast. '
             'Depends on: E32.3. '
             'Tests: test/sql/function/string/test_format.test, test/sql/function/string/test_format_extensions.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E32.7', 'printf() and format() SQL functions', F, 'p1',
             'Upstream: extension/core_functions/scalar/string/printf.cpp. '
             'Loup: source/extension/core_functions/scalar/string/printf.loup. '
             'Binding (integers widened to BIGINT/UBIGINT, hugeints kept, DECIMAL cast to DOUBLE, other types cast '
             'to VARCHAR, parameters rebound), constant-NULL short cut, per-row format strings, and the two '
             'engines of E32.5 and E32.6. '
             'Depends on: E32.5, E32.6, E18. '
             'Tests: test/sql/function/string/test_printf.test, test/sql/function/string/test_format.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E32.8', 'Two-digit table and integer text helpers', F, 'p1',
             'Loup: source/lib/fmt/digits.loup. '
             'The duckdb_fmt::internal::data::digits table and the digit-pair loops that '
             'src/include/duckdb/common/types/cast_helpers.hpp (integer, hugeint and decimal to text) and '
             'src/function/scalar/strftime_format.cpp use, exposed for E03, E04 and E18. '
             'Depends on: E32.1. '
             'Done when: integer and decimal casts to VARCHAR use it with unit tests.'),
        ]},
        {"key": 'E32.s3', "title": 'Conformance, performance and leaks', "items": [
            ('E32.9', 'tests/unit/numfmt: corpora against the reference', T, 'p1',
             'Loup: tests/unit/numfmt. '
             'Through SQL on both builds (E00 oracle): 10^8 random double and float bit patterns cast to VARCHAR '
             'and back, a hard-case parsing corpus (halfway cases, long mantissas, subnormals, exponents at the '
             'limits), printf and format corpora across every conversion and flag. '
             'Depends on: E32.s1, E32.s2. '
             'Done when: zero differences.'),
            ('E32.10', 'Float and formatting suite sweep', T, 'p1',
             'Loup: tests/harness. '
             'Depends on: E32.9, E18. '
             'Tests: test/sql/types/float, test/sql/function/string/format_bytes.test. '
             'Done when: test/sql/types/float (12 files) and the printf and format files pass unchanged.'),
            ('E32.11', 'Number conversion performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'Cast benchmarks against the reference, plus reading a CSV of 100M doubles; a leak check (E35) of '
             '10M printf calls with varied formats. '
             'Depends on: E32.10, E35. '
             'Tests: benchmark/micro/cast/cast_double_string.benchmark, benchmark/micro/cast/cast_decimal_double_1.benchmark. '
             'Done when: within 1.2x of the reference and zero leaked bytes.'),
        ]},
    ],
}
