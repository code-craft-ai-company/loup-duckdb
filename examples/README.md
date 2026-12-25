# Programs with loup-duckdb inside

| Folder | Upstream | What it shows |
|---|---|---|
| `embedded` | `examples/embedded-c`, `examples/embedded-c++` | open, query, go through the rows |
| `standalone-window` | `examples/standalone-window` | a prepared statement with window functions |

Each is a package of its own. To build one, with the modules of loup-duckdb on the path:

```
. tools/env.sh
export LOUPPATH=$PWD/source/platform/host:$PWD/source
cd examples/embedded
loup build --runtime libos -o embedded
```
