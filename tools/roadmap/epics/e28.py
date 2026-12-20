"""E28 Regex: system.regex adapter or a Loup RE2 (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E28', "title": 'E28 Regex: system.regex adapter or a Loup RE2',
    "start": '2027-04-05', "end": '2027-07-16',
    "segments": [
        {"key": 'E28.s1', "title": 'Evaluate and adapt the runtime regex', "items": [
            ('E28.1', 'Evaluate system.regex against the RE2 features DuckDB uses', T, 'p1',
             'Upstream: third_party/re2/. '
             'Loup: docs/regex-verdict.md. '
             'With the answer to the E00 regex ask, check system.regex against what DuckDB actually calls (call '
             'sites: src/function/scalar/string/regexp.cpp, src/function/scalar/string/regexp/regexp_util.cpp, '
             'src/function/scalar/string/regexp/regexp_extract_all.cpp, src/function/scalar/string/regexp_escape.cpp, '
             'src/function/scalar/string/string_split.cpp, src/planner/binder/expression/bind_star_expression.cpp, '
             'src/optimizer/rule/regex_optimizations.cpp, test/sqlite/result_helper.cpp): RE2 syntax including '
             'Perl classes, \\p{..} Unicode classes and scripts at the Unicode version of third_party/re2, named '
             'groups (?P<name>..), the options case_sensitive, literal and dot_nl (regexp option letters c i l m '
             'n p s g), UTF-8 input, leftmost-first submatch semantics, unanchored/anchored matching from a start '
             'offset, error text for invalid patterns, linear time, native lowering on libOS and freestanding, '
             'and whether its parse tree is reachable (E28.4). '
             'Depends on: E00. '
             'Done when: a written verdict (adapter over system.regex, or the source/lib/re2 port of E28.s2) is '
             'accepted by the lead, with a list of every gap found.'),
            ('E28.2', 'RE2-shaped regex interface and the duckdb_re2 compatibility wrapper', F, 'p1',
             'Upstream: src/common/re2_regex.cpp, src/include/duckdb/common/re2_regex.hpp. '
             'Loup: source/lib/re2/re2.loup, source/common/re2_regex.loup. '
             'One Loup interface with what the call sites use: compile with Options (case_sensitive, literal, '
             'dot_nl), ok()/error(), NumberOfCapturingGroups and NamedCapturingGroups, Match with anchor and '
             'start/end positions returning submatch spans, PartialMatch, FullMatch, PartialMatchN, Replace and '
             'GlobalReplace with \\0-\\9 rewrites, Extract, QuoteMeta; and the Regex/RegexMatch/RegexSearch/'
             'RegexFindAll wrapper of src/common/re2_regex.cpp. Implemented over system.regex or over E28.s2, '
             'chosen by E28.1, so callers never change. The sqllogictest runner (E00.14) starts on system.regex '
             'directly and moves onto it, for <REGEX>: results with dot_nl. '
             'Depends on: E28.1. '
             'Tests: test/sql/function/string/regex_search.test, test/sql/function/string/regex_capture.test, '
             'test/sql/function/string/regex_escape.test. '
             'Done when: the listed tests pass unchanged and E18 regexp functions run on it.'),
            ('E28.3', 'Replacement and extraction semantics', F, 'p1',
             'Loup: source/lib/re2/rewrite.loup. '
             'The parts of RE2 behaviour regexp_replace, regexp_extract and regexp_extract_all rely on: global '
             'replace advancing past empty matches by one UTF-8 character (AdvanceOneUTF8Basic in '
             'src/function/scalar/string/regexp/regexp_util.cpp), rewrite string validation (MaxSubmatch and the '
             'error for a group index above the group count), unmatched optional groups as empty strings, '
             'extract_all over overlapping empty matches, and the struct variant keyed by named groups. '
             'Depends on: E28.2. '
             'Tests: test/sql/function/string/regex_replace.test, test/sql/function/string/regex_extract.test, '
             'test/sql/function/string/regex_extract_all.test, test/sql/function/string/regex_extract_all_struct.test, '
             'test/sql/function/string/regexp_split_to_table.test, test/sql/function/string/test_string_split.test. '
             'Done when: the listed tests pass unchanged.'),
            ('E28.4', 'Regex parse tree for the optimizer', F, 'p2',
             'Loup: source/lib/re2/regexp_tree.loup. '
             'src/optimizer/rule/regex_optimizations.cpp (E08) walks the RE2 parse tree to turn regexp_matches '
             'into LIKE, prefix or contains: it reads Regexp ops (Literal, LiteralString, Concat, Star of AnyChar, '
             'BeginText, EndText, EmptyMatch), parse_flags FoldCase and OneLine, and the sub-expressions. If '
             'system.regex does not expose such a tree, write the RE2 parser subset that produces it (from '
             'third_party/re2/re2/parse.cc and simplify.cc, accepting exactly what RE2 accepts) and fall back to '
             'no rewrite for anything else, so results never change. '
             'Depends on: E28.2. '
             'Tests: test/sql/function/string/regex_filter_pushdown.test. '
             'Done when: the rewrite fires on the same patterns as the reference (EXPLAIN equal) and the test '
             'passes unchanged.'),
        ]},
        {"key": 'E28.s2', "title": 'If system.regex cannot serve: RE2 in source/lib/re2', "items": [
            ('E28.5', 'If system.regex cannot serve: RE2 parser, simplifier and Unicode tables', F, 'p3',
             'Upstream: third_party/re2/re2/parse.cc, third_party/re2/re2/regexp.cc, third_party/re2/re2/regexp.h, '
             'third_party/re2/re2/simplify.cc, third_party/re2/re2/tostring.cc, third_party/re2/re2/walker-inl.h, '
             'third_party/re2/re2/perl_groups.cc, third_party/re2/re2/unicode_groups.cc, '
             'third_party/re2/re2/unicode_casefold.cc. '
             'Loup: source/lib/re2/parse.loup, source/lib/re2/regexp.loup, source/lib/re2/unicode_tables.loup. '
             'Used only if E28.1 finds system.regex unusable (the E00 regex ask declined or not native). The '
             'parser with RE2 error codes and messages, simplification of repeats, and the Unicode group and '
             'case-folding tables, generated (data tables) from the Unicode data at the version '
             'unicode_groups.cc was built from, so \\p{..} membership matches exactly. '
             'Depends on: E28.1, E30. '
             'Done when: parse and ToString of a pattern corpus equal the C++ RE2 output.'),
            ('E28.6', 'If system.regex cannot serve: RE2 compiler and program', F, 'p3',
             'Upstream: third_party/re2/re2/compile.cc, third_party/re2/re2/prog.cc, third_party/re2/re2/prog.h, '
             'third_party/re2/re2/sparse_array.h, third_party/re2/re2/sparse_set.h, third_party/re2/re2/pod_array.h, '
             'third_party/re2/re2/bitmap256.cc, third_party/re2/re2/bitmap256.h. '
             'Loup: source/lib/re2/compile.loup, source/lib/re2/prog.loup. '
             'Compilation to the instruction program (UTF-8 byte ranges, the reversed program for DFA end '
             'search, memory budget and the "pattern too large" error), program flattening and byte classes. '
             'Depends on: E28.5. '
             'Done when: program dumps equal the C++ RE2 dumps on the corpus.'),
            ('E28.7', 'If system.regex cannot serve: NFA, one-pass and bit-state matchers', F, 'p3',
             'Upstream: third_party/re2/re2/nfa.cc, third_party/re2/re2/onepass.cc, third_party/re2/re2/bitstate.cc. '
             'Loup: source/lib/re2/nfa.loup, source/lib/re2/onepass.loup, source/lib/re2/bitstate.loup. '
             'The submatch engines, with the same engine choice as RE2::Match so leftmost-first captures are '
             'identical. '
             'Depends on: E28.6. '
             'Done when: submatch spans equal C++ RE2 on the corpus.'),
            ('E28.8', 'If system.regex cannot serve: DFA', F, 'p3',
             'Upstream: third_party/re2/re2/dfa.cc. '
             'Loup: source/lib/re2/dfa.loup. '
             'The lazily built DFA with its state cache and memory budget, falling back to the NFA when the '
             'budget is exhausted; shared across threads the way RE2 shares it (E09 threads). '
             'Depends on: E28.7. '
             'Done when: match/no-match equals C++ RE2 on the corpus and E28.11 performance holds.'),
            ('E28.9', 'If system.regex cannot serve: RE2 front end and utilities', F, 'p3',
             'Upstream: third_party/re2/re2/re2.cc, third_party/re2/re2/re2.h, third_party/re2/re2/stringpiece.cc, '
             'third_party/re2/re2/stringpiece.h, third_party/re2/util/. '
             'Loup: source/lib/re2/re2.loup. '
             'RE2 object, options, Match dispatch, Replace/GlobalReplace/Extract/QuoteMeta, named groups, '
             'rune and string utilities; behind the E28.2 interface. Not ported because DuckDB never calls them: '
             'third_party/re2/re2/set.cc, third_party/re2/re2/filtered_re2.cc, third_party/re2/re2/prefilter.cc, '
             'third_party/re2/re2/prefilter_tree.cc, third_party/re2/re2/mimics_pcre.cc (dropped). '
             'Depends on: E28.8. '
             'Done when: E28.2-E28.4 pass on this implementation.'),
        ]},
        {"key": 'E28.s3', "title": 'Conformance, performance and leaks', "items": [
            ('E28.10', 'tests/unit/regex and differential pattern corpus', T, 'p1',
             'Loup: tests/unit/regex. '
             'A corpus of patterns and inputs (RE2 syntax corner cases, Unicode classes, case folding, empty '
             'matches, invalid patterns) run through regexp_extract_all and regexp_replace on loup-duckdb and on '
             'the reference build (E00 oracle), comparing results and error messages. '
             'Depends on: E28.2. '
             'Done when: no difference on the corpus.'),
            ('E28.11', 'Regex sweep of the SQL suite', T, 'p1',
             'Loup: tests/harness. '
             'Every file that uses regexp functions, SIMILAR TO, ~ and COLUMNS(regex) (42 files across '
             'test/sql/function/string, test/sql/parser, test/sql/pivot, test/sql/projection and others). '
             'Depends on: E28.3, E28.4, E18. '
             'Tests: test/sql/function/string/regexp_unicode_literal.test, test/sql/function/string/test_similar_to.test, '
             'test/sql/function/string/test_string_split_large.test_slow. '
             'Done when: all 42 files pass unchanged.'),
            ('E28.12', 'Regex performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'Benchmarks against the reference; and a leak check (E35) of per-row pattern compilation (non-constant '
             'patterns) over 10M rows. '
             'Depends on: E28.11, E35. '
             'Tests: benchmark/micro/string/regexp_matches.benchmark, benchmark/micro/string/contains_reg.benchmark. '
             'Done when: within 1.5x of the reference and zero leaked bytes.'),
        ]},
    ],
}
