# A15: a field called as a function passes the checker

**Project:** loup-duckdb. **Toolchain:** Loup Lite 1.36.1 and the main build of `tools/toolchain-main.txt`.

`loup check` accepts a call of a field that is no function, and the native program then calls address 0 and ends with a
segmentation fault, without a message:

    @mode(host.native)
    class Item {
        pub let kind: int;
        pub func constructor(n: int) { this.kind = n; }
    }
    func main() {
        let a = Item(5);
        print(a.kind().to_string());
    }

Expected: a type error at `a.kind()`, as for a function that is not there.

We hit it in `source/function/window/window_aggregate_function.loup` (`known.kind()` for `known.kind`), which crashed a
query of the native test program; the build takes half an hour, and nothing before it said a word.

**What we ask.** The checker refuses a call of a field whose type is no function type.
