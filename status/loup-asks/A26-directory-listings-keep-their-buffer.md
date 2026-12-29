# Ask A26 (draft, not filed): `fs.listDir` and `fs.removeDir` never free what they read a directory with

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main 7a73127f8, native, `--runtime libos`.

**What happens.** Each `fs.listDir(path)` keeps 32 KB and each `fs.removeDir(path)` a little more, for as long as the
program runs. A loop that makes a directory with one file and removes it, by `LOUP_HEAP_CENSUS=1`:

| rounds | `held` |
|---|---|
| 1 | 42,072 |
| 5 | 174,328 |
| 25 | 835,608 |

```
import io.fs as fs;
func main() {
    for (i in 0..args()[1].to_int()) {
        fs.createDir("x");
        fs.writeText("x/a", "b");
        fs.removeDir("x");
    }
}
```

**Why** (`source/runtime/libos/linux_common.lphc`). `__loup_system_fs_list_names` allocates `buf` (32,768 bytes, for
getdents64) and `cpath` and frees neither. `__loup_system_rmrf` frees neither the list `kids`, nor the text of each
child's path (two `str_concat` each), nor `sep`.

**What we ask.** Free them. The engine is not hit, as it lists directories through `source/platform`; our test runner
was (100 KB for each test file) and now does the same.
