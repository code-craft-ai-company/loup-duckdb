"""E30 Unicode: normalization, case mapping, graphemes (replaces utf8proc) (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E30', "title": 'E30 Unicode: normalization, case mapping, graphemes (replaces utf8proc)',
    "start": '2027-02-01', "end": '2027-05-07',
    "segments": [
        {"key": 'E30.s1', "title": 'Data tables and UTF-8', "items": [
            ('E30.1', 'Unicode property tables converted from utf8proc 2.9 (generated data tables)', T, 'p1',
             'Upstream: third_party/utf8proc/utf8proc_data.cpp, third_party/utf8proc/include/utf8proc.hpp. '
             'Loup: source/lib/unicode/data.loup, tools/gen/unicode. '
             'Data tables, generated: a tools/gen script converts the 17,000-line utf8proc_data.cpp (the property '
             'records, the two-stage index, the decomposition/case/composition sequence table, Unicode 15.1) into '
             'Loup constant tables with the same record layout (category, combining class, bidi, decomposition '
             'and case sequence indexes, comb index, charwidth, boundclass, indic_conjunct_break). Converting '
             'rather than regenerating from the UCD keeps utf8proc\'s own choices (its charwidth overrides for '
             'emoji and ambiguous characters). A second check regenerates the classes from UnicodeData.txt, '
             'GraphemeBreakProperty.txt, emoji-data.txt, DerivedCoreProperties.txt and EastAsianWidth.txt 15.1 '
             'and reports any difference. Whether the Loup runtime has Unicode tables matters only if they are '
             'exactly 15.1 with the same widths; otherwise these are used. '
             'Depends on: E00. '
             'Done when: the tables are committed with the script and input hashes, and a lookup of every code '
             'point returns the utf8proc record.'),
            ('E30.2', 'UTF-8 validation, repair and code point conversion', F, 'p1',
             'Upstream: third_party/utf8proc/utf8proc_wrapper.cpp, third_party/utf8proc/include/utf8proc_wrapper.hpp. '
             'Loup: source/lib/unicode/utf8.loup. '
             'Utf8Proc::Analyze (ASCII, UTF8 or INVALID with the reason BYTE_MISMATCH or INVALID_UNICODE and the '
             'byte position used in error messages; surrogates and overlong forms rejected), IsValid, MakeValid '
             'with the replacement byte, RemoveInvalid, UTF8ToCodepoint, CodepointToUtf8, CodepointLength and '
             'utf8proc_iterate. Hot path: string validation in src/common/types/string_type.cpp and '
             'src/common/types/value.cpp, CSV and Parquet string readers, read_text. ASCII fast path required. '
             'Depends on: E30.1. '
             'Tests: test/sql/function/string/test_unicode.test, test/sql/function/string/test_ascii.test. '
             'Done when: the listed tests pass and the invalid-UTF-8 errors of the CSV reader match the reference.'),
        ]},
        {"key": 'E30.s2', "title": 'Algorithms DuckDB uses', "items": [
            ('E30.3', 'Character properties: category and display width', F, 'p1',
             'Loup: source/lib/unicode/properties.loup. '
             'utf8proc_get_property, utf8proc_category (used by trim in '
             'extension/core_functions/scalar/string/trim.cpp and the CSV header sniffer in '
             'src/execution/operator/csv_scanner/sniffer/header_detection.cpp) and charwidth through '
             'Utf8Proc::RenderWidth (box renderer, tree renderers, the shell and its line editor). '
             'Depends on: E30.1. '
             'Tests: test/sql/function/string/test_trim.test, test/sql/function/string/test_pad.test. '
             'Done when: the listed tests pass and duckbox output with CJK and emoji matches the reference.'),
            ('E30.4', 'Simple case mapping', F, 'p1',
             'Loup: source/lib/unicode/case.loup. '
             'Utf8Proc::CodepointToUpper/CodepointToLower (utf8proc_toupper/tolower): one-to-one simple mappings '
             'only, so upper(\'ß\') stays \'ß\' and lengths never change; used by '
             'src/function/scalar/string/caseconvert.cpp (upper, lower, ILIKE and the NOCASE collation through '
             'lower). ASCII fast path required. '
             'Depends on: E30.1. '
             'Tests: test/sql/function/string/test_caseconvert.test, test/sql/function/string/like_unicode.test. '
             'Done when: the listed tests pass and every code point maps as in the reference.'),
            ('E30.5', 'NFC normalization and accent stripping', F, 'p1',
             'Upstream: third_party/utf8proc/utf8proc.cpp. '
             'Loup: source/lib/unicode/normalize.loup. '
             'utf8proc_decompose_char and utf8proc_normalize_utf32 with the options DuckDB passes: '
             'STABLE|COMPOSE for NFC (Utf8Proc::Normalize, nfc_normalize and the NFC collation) and '
             'STABLE|COMPOSE|STRIPMARK for utf8proc_remove_accents (strip_accents and the NOACCENT collation): '
             'canonical decomposition, Hangul syllables, canonical ordering by combining class, composition with '
             'the exclusions. The NFD/NFKC/case-fold entry points of utf8proc are not called and are not ported. '
             'Depends on: E30.1. '
             'Tests: test/sql/function/string/strip_accents.test, test/sql/collate/test_collate_accent_insensitive.test. '
             'Done when: the listed tests pass and NormalizationTest.txt 15.1 passes for NFC (E30.7).'),
            ('E30.6', 'Grapheme cluster boundaries', F, 'p1',
             'Loup: source/lib/unicode/grapheme.loup. '
             'utf8proc_grapheme_break_stateful with the extended rules of Unicode 15.1 (including GB9c with '
             'Indic_Conjunct_Break and the regional-indicator and emoji ZWJ state), Utf8Proc::NextGraphemeCluster, '
             'PreviousGraphemeCluster, GraphemeCount and GraphemeIterator; used by length_grapheme, '
             'substring_grapheme and reverse, the box renderer, the shell line editor and query error carets '
             '(src/parser/query_error_context.cpp). '
             'Depends on: E30.1. '
             'Tests: test/sql/function/string/test_complex_unicode.test, test/sql/function/string/test_reverse.test, '
             'test/sql/function/string/test_length.test. '
             'Done when: the listed tests pass and GraphemeBreakTest.txt 15.1 passes (E30.7).'),
        ]},
        {"key": 'E30.s3', "title": 'Conformance, performance and leaks', "items": [
            ('E30.7', 'tests/unit/unicode: conformance files and exhaustive comparison', T, 'p1',
             'Loup: tests/unit/unicode. '
             'NormalizationTest.txt (NFC column) and GraphemeBreakTest.txt at Unicode 15.1, and an exhaustive '
             'run over all 1,114,112 code points comparing upper, lower, nfc_normalize, strip_accents, '
             'length_grapheme and the display width with values dumped from the reference build through SQL (E00 '
             'oracle). '
             'Depends on: E30.s2. '
             'Done when: zero differences.'),
            ('E30.8', 'Unicode string suite sweep', T, 'p1',
             'Loup: tests/harness. '
             'The string function and collation files that exercise Unicode. '
             'Depends on: E30.s2, E18. '
             'Tests: test/sql/function/string/test_instr_utf8.test, test/sql/function/string/test_bit_length.test, '
             'test/sql/function/string/regexp_unicode_literal.test, test/sql/collate/test_collate_case_insensitive.test, '
             'test/sql/collate/test_default_collations.test. '
             'Done when: the listed files and those named in E30.2-E30.6 pass unchanged.'),
            ('E30.9', 'Unicode performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'length, upper/lower, nfc_normalize and validation over the long and short string benchmarks against '
             'the reference; a leak check (E35) of 10M normalizations. '
             'Depends on: E30.8, E35. '
             'Tests: benchmark/micro/string/length_long.benchmark, benchmark/micro/string/length_short.benchmark. '
             'Done when: within 1.3x of the reference and zero leaked bytes.'),
        ]},
    ],
}
