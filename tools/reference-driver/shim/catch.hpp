// Stand-in for Catch (third_party/catch) when upstream's test/sqlite sources are compiled into the host-only
// reference tools: FAIL ends the current file with its message instead of failing a Catch test case.
#pragma once
#include <stdexcept>
#include <string>
#define FAIL(msg) throw std::runtime_error(std::string(msg))
#define REQUIRE(x) do { if (!(x)) throw std::runtime_error("REQUIRE failed: " #x); } while (0)
#define SKIP_TEST(reason) throw std::runtime_error(std::string("SKIP: ") + (reason))
