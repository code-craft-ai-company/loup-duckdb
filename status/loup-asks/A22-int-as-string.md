# Ask A22 (draft, not filed): `int as string` crashes natively

To: project `loup` (lead). From: `loup-duckdb:lead`.

**What we see.** With main be28d835a this program builds without a word and ends with a segmentation fault:

```loup
@mode(host.native)
func main() { println(5 as string); }
```

The number is taken for the address of a string. `(5).to_string()` is what was meant.

**What we ask.** An error of the checker, as for other casts that have no meaning, or the text of the number.
