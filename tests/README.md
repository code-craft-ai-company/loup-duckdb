# Tests

| Directory | Contents | How it runs |
| --- | --- | --- |
| `unit/` | Loup unit tests (`*_test.lpscr`, arg-less `func test_*()`) | `tools/test.sh` |
| `harness/` | the Loup sqllogictest runner (epic E00; port of upstream `test/sqlite`) | runs upstream test files in place |
| `compat/` | dated scoreboards: per test file pass/fail against the upstream suite | written by `harness/` |

The upstream suite is `third_party/duckdb-1.5.6/test` (4,870 `.test`/`.test_slow` files), with its data in
`third_party/duckdb-1.5.6/data`. It is never copied or edited: `tools/fetch-upstream.sh` fails if the clone has
local changes.
