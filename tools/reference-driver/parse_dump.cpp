// parse_dump: dump the records of sqllogictest files as upstream's own parser reads them (E00.11).
// Host-only reference tool, never shipped (D2). It links test/sqlite/sqllogic_parser.cpp unchanged and walks each
// file the way SQLLogicTestRunner::ExecuteFile (test/sqlite/sqllogic_test_runner.cpp) does, executing nothing:
// every record is tokenized and its statement text and expected lines extracted, including records that skipif,
// onlyif, mode skip or halt would leave unrun, so the dump covers every line of the file.
//
// Usage: parse_dump FILE...   (one dump per file; the Loup parser writes the same format, tests/harness)
// Format, per file:   FILE <path>
//                     <line> <directive> <parameter count> <condition directives> <statement lines> <expected lines>
//                     END <record count>   or   ERROR <file>:<line>: <message>
#include "sqllogic_parser.hpp"

#include <cstdio>
#include <iostream>

using namespace duckdb;

static const char *TokenName(SQLLogicTokenType t) {
	switch (t) {
	case SQLLogicTokenType::SQLLOGIC_INVALID: return "invalid";
	case SQLLogicTokenType::SQLLOGIC_SKIP_IF: return "skipif";
	case SQLLogicTokenType::SQLLOGIC_ONLY_IF: return "onlyif";
	case SQLLogicTokenType::SQLLOGIC_STATEMENT: return "statement";
	case SQLLogicTokenType::SQLLOGIC_QUERY: return "query";
	case SQLLogicTokenType::SQLLOGIC_HASH_THRESHOLD: return "hash-threshold";
	case SQLLogicTokenType::SQLLOGIC_HALT: return "halt";
	case SQLLogicTokenType::SQLLOGIC_MODE: return "mode";
	case SQLLogicTokenType::SQLLOGIC_SET: return "set";
	case SQLLogicTokenType::SQLLOGIC_RESET: return "reset";
	case SQLLogicTokenType::SQLLOGIC_LOOP: return "loop";
	case SQLLogicTokenType::SQLLOGIC_FOREACH: return "foreach";
	case SQLLogicTokenType::SQLLOGIC_CONCURRENT_LOOP: return "concurrentloop";
	case SQLLogicTokenType::SQLLOGIC_CONCURRENT_FOREACH: return "concurrentforeach";
	case SQLLogicTokenType::SQLLOGIC_ENDLOOP: return "endloop";
	case SQLLogicTokenType::SQLLOGIC_REQUIRE: return "require";
	case SQLLogicTokenType::SQLLOGIC_REQUIRE_ENV: return "require-env";
	case SQLLogicTokenType::SQLLOGIC_TEST_ENV: return "test-env";
	case SQLLogicTokenType::SQLLOGIC_LOAD: return "load";
	case SQLLogicTokenType::SQLLOGIC_RESTART: return "restart";
	case SQLLogicTokenType::SQLLOGIC_RECONNECT: return "reconnect";
	case SQLLogicTokenType::SQLLOGIC_SLEEP: return "sleep";
	case SQLLogicTokenType::SQLLOGIC_UNZIP: return "unzip";
	case SQLLogicTokenType::SQLLOGIC_TAGS: return "tags";
	case SQLLogicTokenType::SQLLOGIC_CONTINUE: return "continue";
	}
	return "?";
}

static idx_t LineCount(const string &text) {
	if (text.empty()) {
		return 0;
	}
	idx_t n = 1;
	for (auto c : text) {
		n += c == '\n';
	}
	return n;
}

static void DumpFile(const string &path) {
	std::cout << "FILE " << path << "\n";
	SQLLogicParser parser;
	if (!parser.OpenFile(path)) {
		std::cout << "ERROR " << path << ": could not open\n";
		return;
	}
	// ExecuteFile: the original sqlite tests may omit expected errors
	bool original_sqlite_test = path.find("test/sqlite/select") != string::npos ||
	                            path.find("third_party/sqllogictest") != string::npos;
	idx_t records = 0;
	try {
		while (parser.NextStatement()) {
			records++;
			auto line = parser.current_line + 1;
			auto token = parser.Tokenize();
			if (parser.IsSingleLineStatement(token) && !parser.NextLineEmptyOrComment()) {
				parser.Fail("all test statements need to be separated by an empty line");
			}
			string conditions = "-";
			while (token.type == SQLLogicTokenType::SQLLOGIC_SKIP_IF ||
			       token.type == SQLLogicTokenType::SQLLOGIC_ONLY_IF) {
				if (token.parameters.empty()) {
					parser.Fail("skipif/onlyif requires a single parameter (e.g. skipif duckdb)");
				}
				conditions = (conditions == "-" ? "" : conditions + ",") + TokenName(token.type);
				parser.NextLine();
				token = parser.Tokenize();
			}
			idx_t statement_lines = 0, expected_lines = 0;
			if (token.type == SQLLogicTokenType::SQLLOGIC_STATEMENT) {
				if (token.parameters.empty()) {
					parser.Fail("statement requires at least one parameter (statement ok/error)");
				}
				auto expected = ExpectedResult::RESULT_SUCCESS;
				auto &kind = token.parameters[0];
				if (kind == "error") {
					expected = ExpectedResult::RESULT_ERROR;
				} else if (kind == "maybe") {
					expected = ExpectedResult::RESULT_UNKNOWN;
				} else if (kind == "debug" || kind == "debug_skip") {
					expected = ExpectedResult::RESULT_DONT_CARE;
				} else if (kind != "ok") {
					parser.Fail("statement argument should be 'ok' or 'error");
				}
				parser.NextLine();
				auto text = parser.ExtractStatement();
				if (text.empty()) {
					parser.Fail("Unexpected empty statement text");
				}
				statement_lines = LineCount(text);
				expected_lines = LineCount(parser.ExtractExpectedError(expected, original_sqlite_test));
			} else if (token.type == SQLLogicTokenType::SQLLOGIC_QUERY) {
				if (token.parameters.empty()) {
					parser.Fail("query requires at least one parameter (query III)");
				}
				auto &columns = token.parameters[0];
				for (auto c : columns) {
					if (c != 'T' && c != 'I' && c != 'R') {
						parser.Fail("unknown type character '%s' in string, expected T, I or R only", string(1, c));
					}
				}
				parser.NextLine();
				statement_lines = LineCount(parser.ExtractStatement());
				expected_lines = parser.ExtractExpectedResult().size();
			}
			std::cout << line << " " << TokenName(token.type) << " " << token.parameters.size() << " " << conditions
			          << " " << statement_lines << " " << expected_lines << "\n";
		}
		std::cout << "END " << records << "\n";
	} catch (std::exception &ex) {
		std::cout << "ERROR " << ex.what() << "\n";
	}
}

int main(int argc, char **argv) {
	std::ios::sync_with_stdio(false);
	for (int i = 1; i < argc; i++) {
		DumpFile(argv[i]);
	}
	return 0;
}
