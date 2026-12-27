# Ask A24 (draft, not filed): an object made in the arguments of `super(…)` is never released; characters of damaged text

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main be28d835a, native, `--runtime libos`.

## 1. An object made in the arguments of `super(…)`

```loup
@mode(host.native)
class Part implements Finalizable {
    pub let n: int;
    pub func constructor(n: int) { this.n = n; }
    pub modifier func finalize() { println("gone " + this.n.to_string()); }
}
class Base {
    pub let part: Part;
    pub func constructor(part: Part) { this.part = part; }
}
class Direct : Base { pub func constructor(n: int) { super(Part(n)); } }
class Early : Base { pub func constructor(n: int) { let part = Part(n); super(part); } }
func a() { let x = Direct(1); println(x.part.n.to_string()); }
func b() { let x = Early(2); println(x.part.n.to_string()); }
func main() { a(); b(); }
```

It prints `gone 2` but never `gone 1`, and `LOUP_ARC_LIVE=1` counts one object. We put such objects in a `let` first.

**What we ask.** The arguments of `super(…)` are released as those of any other call are.

## 2. `length()` and `substring` count differently in text that is not UTF-8

For the 14 bytes `61 FF 62 C0 63 E2 82 64 80 80 65 C3 A9 66`, `length()` is 10, but `substring(i, i + 1)` gives eight
pieces and then two empty ones: it takes `FF 62 C0 63` for one character, and `E2 82 64`. A database gets such bytes from
files; we go by bytes there.

**What we ask.** Both follow one rule. The Unicode standard's (each byte that begins no whole character counts as one)
would be best; the bytes of a piece should stay what they were.

## 3. Two costs in loops (wishes)

- `if (c) { 1 } else { 0 }` becomes a jump. As the value of an expression, with branches that are constants or locals, it
  could be a conditional move; we write `bit(c)`.
- After every read or write of a `Volatile` in a loop there is a check whether the program should stop, which costs more
  than the access. One check for each round of the loop would do.
