# Extensions

An extension adds functions, types, casts, settings, parsers and more to a database. Upstream's extensions are native
libraries that `LOAD` opens. A Loup program links its extensions instead: they are classes, and the program tells the
database about them. `LOAD name` and `LOAD '/path/name.duckdb_extension'` then load the linked one with that name.

## Writing one

```
from main.extension.extension_loader import (Extension, ExtensionLoader);

pub class MyExtension : Extension {
    pub func constructor() { super("my_extension", "1.0"); }

    pub override func load(loader: ExtensionLoader): void {
        loader.registerScalar(myFunction());
        loader.addOption("my_setting", "What it changes", LogicalType(LOGICAL_TYPE_ID_BOOLEAN), booleanValue(false));
    }
}
```

A program loads it at once with `loadStaticExtension(database.instance, MyExtension())` of `main.extension_manager`, or
leaves that to `LOAD my_extension` with `database.instance.linkExtension(MyExtension())`. An extension is loaded once
per database; `duckdb_extensions()` shows it with its version and description.

## What it can add

| With | What | Upstream |
|---|---|---|
| `registerScalar(s)`, `registerAggregate(s)`, `registerTable(s)`, `registerPragmas`, `registerCopy`, `registerMacro` | functions; those of a name that is there become overloads | `ExtensionLoader::RegisterFunction` |
| `registerType(name, type, binding)` | a type; a `TypeBinding` takes its parameters, as in `BOUNDED(10)` | `RegisterType` |
| `registerCast(source, target, cast, cost)` | a `RegisteredCast`; implicit if the cost is not negative | `RegisterCastFunction` |
| `registerCollation`, `registerCoordinateSystem` | collations, coordinate systems | the same names |
| `registerSecretType`, `registerSecretFunction` | kinds of secrets | the same names |
| `addOption` | a setting | `DBConfig::AddExtensionOption` |
| `callbacks().registerParser` | a `ParserExtension`: statements that our parser refuses, or a parser that goes first | `ParserExtension` |
| `callbacks().registerPlanner` | a `PlannerExtension`: changes bound statements | `PlannerExtension` |
| `callbacks().registerOptimizer` | an `OptimizerExtension`, before and after our optimizers | `OptimizerExtension` |
| `callbacks().registerOperator` | an `OperatorExtension`: binds statements that the binder refuses | `OperatorExtension` |
| `callbacks().registerStorage` | a `StorageExtension` for `ATTACH … (TYPE name)`; it fills a DuckDB catalog, and `onCheckpointStart`/`onCheckpointEnd` hear of its checkpoints | `StorageExtension` |
| `callbacks().registerCallback` | an `ExtensionCallback`: hears of connections and of extensions that load | `ExtensionCallback` |

`tests/harness/extensions/loadable_extension_demo.loup` uses most of these. It is the port of upstream's
`test/extension/loadable_extension_demo.cpp`, and upstream's tests of it (`test/extension`) run unchanged against it.

## Lifetimes

Objects in Loup are freed when nothing refers to them any more, so what an extension registers must not hold the
database or a connection in a field: they would keep each other. The methods get the connection as an argument.
`DatabaseInstance.close()` lets go of all that extensions have registered.

## Not there

Native libraries cannot be loaded, and there is no repository of extensions for Loup programs: `INSTALL` only copies
files. Extensions cannot bring catalogs or transactions of another kind of database yet.
