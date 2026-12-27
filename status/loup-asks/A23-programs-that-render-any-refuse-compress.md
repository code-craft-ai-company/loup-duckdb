# Ask A23 (draft, not filed): `loup.compress` cannot be built beside `system.json` or `debug.assert`

To: project `loup` (lead). From: `loup-duckdb:lead`.

**What we see.** With main be28d835a a native program that uses `loup.compress`'s Zstandard stream and, anywhere, one
function of `system.json` or `debug.assert` is refused after the whole front end has run (40 minutes for ours):

```loup
@mode(host.native)
import system.json as json;
from loup.compress.zstd import (ZstdStream);   # any use of it
func main() { println(json.stringify("a")); }
```

```text
error: [E-BUILD-NATIVE] loup-llvm could not lower 19 construct(s):
  - rendering `Crc32` natively: `t` has a type no native renderer describes (loup#587)
  - rendering `ZstdStream` natively: `held` has a type no native renderer describes (loup#587)
```

Both modules turn a value of type `Any` into text, so every class of the program needs a renderer, and the unique
classes of `loup.compress` have fields (buffers) for which there is none. Nothing ever renders these classes.

**What we ask.** One of these: a renderer that writes only the name of a class when a field has none; or an error that
is raised early, with the statement that wants the text of an `Any` in it. The search for that statement took us
longer than anything else about it.

**What we do now.** The test runner writes its JSON itself (`tests/harness/sqllogictest/logger.loup`) and the native
tests have their own `expectEq` (`tests/harness/checks.loup`).

# Two more things about `loup.compress`

- The stream reports an error one step late: it says that it needs room although there is some left, and the error comes
  with the next step. A caller that takes "needs room" by its word waits for ever. The documentation should say so, or
  the first step give the error.
- `true as int` passes the checker and builds natively, and the interpreter refuses it. We go around it with a function
  (`bit` of `source/platform/*/os/numbers`); the lanes should agree.
