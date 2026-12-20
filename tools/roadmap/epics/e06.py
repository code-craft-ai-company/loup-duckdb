"""E06 Catalog: schemas, entries, dependencies, default views (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E06', "title": 'E06 Catalog: schemas, entries, dependencies, default views',
    "start": '2027-03-01', "end": '2027-06-25',
    "segments": [
        {"key": 'E06.s1', "title": 'Design and catalog core', "items": [
            ('E06.1', 'Design: catalog object model, version chains and locking in Loup', T, 'p1',
             'Upstream: src/include/duckdb/catalog/. '
             'Loup: source/catalog/. '
             'Entries form a class hierarchy with virtual dispatch (CatalogEntry, InCatalogEntry, StandardEntry, '
             'SchemaCatalogEntry/DuckSchemaEntry, TableCatalogEntry/DuckTableEntry, ...). Each name holds a version '
             'chain: the newest entry owns its predecessor (child) and points back to its parent, a cycle under Loup '
             'reference counting; dropped and altered versions must stay alive until no transaction can see them, and '
             'the binder and plans hold references across that time. Fix: who owns versions, how back-links are kept '
             'without cycles (index or weak reference), how entries are referenced from plans, and the catalog_lock / '
             'CatalogSet mutexes on the E01 platform primitives. '
             'Depends on: E01, E15. '
             'Tests: test/sql/catalog/drop_create_rollback.test. '
             'Done when: the decisions are in the module header of source/catalog/catalog_set.loup and a prototype '
             'create/alter/drop/rollback cycle frees every version natively.'),
            ('E06.2', 'CatalogEntry base and lookup structures', F, 'p1',
             'Upstream: src/catalog/catalog_entry.cpp, src/include/duckdb/catalog/standard_entry.hpp, '
             'src/include/duckdb/catalog/catalog_entry_map.hpp, src/catalog/entry_lookup_info.cpp, '
             'src/catalog/catalog_transaction.cpp, src/catalog/similar_catalog_entry.cpp, '
             'src/include/duckdb/catalog/catalog_entry/list.hpp, src/include/duckdb/catalog/catalog_entry/table_column_type.hpp. '
             'Loup: source/catalog/catalog_entry.loup (and siblings). '
             'Entry fields (oid, timestamp, deleted, temporary, internal, comment, tags, dependencies), GetInfo/'
             'ToSQL/Copy/AlterEntry defaults and their "not supported" errors, the case-insensitive entry map, '
             'EntryLookupInfo, CatalogTransaction, and the similarity score behind "Did you mean". '
             'Depends on: E06.1, E05. '
             'Tests: test/sql/catalog/did_you_mean.test, test/sql/catalog/case_insensitive_operations.test. '
             'Done when: those tests pass.'),
            ('E06.3', 'CatalogSet: MVCC versioned entries', F, 'p1',
             'Upstream: src/catalog/catalog_set.cpp. '
             'Loup: source/catalog/catalog_set.loup. '
             'CreateEntry/AlterEntry/RenameEntry/DropEntry as new versions, visibility by transaction id and start '
             'time, write-write conflicts with the reference message ("Catalog write-write conflict on create with '
             '\\"x\\""), commit and undo hooks called by the undo buffer (E15), CommitDrop, cleanup, default-entry '
             'generation on first lookup, Scan variants and ownership changes. '
             'Depends on: E06.2, E15. '
             'Tests: test/sql/catalog/drop_create_rollback.test, test/sql/catalog/test_if_not_exists.test, '
             'test/sql/catalog/dependencies/test_concurrent_drop.test, test/sql/catalog/dependencies/test_concurrent_alter.test, '
             'test/sql/catalog/dependencies/test_concurrent_rename.test_slow, '
             'test/sql/catalog/dependencies/test_concurrent_schema_creation.test. '
             'Done when: those tests pass and unit tests interleave transactions over one name.'),
            ('E06.4', 'Catalog: lookup over the search path, errors and extension hints', F, 'p1',
             'Upstream: src/catalog/catalog.cpp. '
             'Loup: source/catalog/catalog.loup. '
             'GetEntry/TryLookupEntry across catalogs and schemas of the search path, the Create* forwarding '
             'functions, DropEntry and Alter, ambiguity and default-table checks, and the error texts: "Table with name '
             'x does not exist!" plus "Did you mean" candidates from every schema, and CreateMissingEntryException with '
             'extension hints ("... but it exists in the json extension"). With static extensions (D7) the hint text '
             'still matches the reference for out-of-tree names, and in-tree names never need autoloading. '
             'Depends on: E06.3, E06.6. '
             'Tests: test/sql/catalog/test_catalog_errors.test, test/sql/catalog/test_extension_suggestion.test, '
             'test/sql/catalog/test_querying_from_detached_catalog.test, test/sql/catalog/issue_9459.test. '
             'Done when: those tests pass.'),
            ('E06.5', 'DuckCatalog and the entry retriever', F, 'p1',
             'Upstream: src/catalog/duck_catalog.cpp, src/catalog/catalog_entry_retriever.cpp. '
             'Loup: source/catalog/duck_catalog.loup, source/catalog/catalog_entry_retriever.loup. '
             'DuckCatalog::Initialize (main schema, the default schemas, system and temp catalogs), CreateSchema and '
             'DropSchema, scans, size and storage hand-off to E13; CatalogEntryRetriever with its callback that records '
             'dependencies while binding. '
             'Depends on: E06.4, E13. '
             'Tests: test/sql/catalog/test_schema.test, test/sql/catalog/test_standard_schema.test, '
             'test/sql/catalog/test_unicode_schema.test. '
             'Done when: those tests pass.'),
            ('E06.6', 'Search path, USE and schema settings', F, 'p1',
             'Upstream: src/catalog/catalog_search_path.cpp. '
             'Loup: source/catalog/catalog_search_path.loup. '
             'Parsing of search_path values with quoting and catalog.schema entries, implicit temp/system/main '
             'entries, USE, SET schema/search_path validation errors, GetCatalogsForSchema, preserve_identifier_case. '
             'Depends on: E06.2. '
             'Tests: test/sql/catalog/test_set_search_path.test, test/sql/catalog/test_set_schema.test, '
             'test/sql/settings/set_schema_temp_main.test, test/sql/settings/drop_set_schema.test, '
             'test/sql/settings/setting_preserve_identifier_case.test, test/sql/catalog/case_insensitive_using.test. '
             'Done when: those tests pass.'),
        ]},
        {"key": 'E06.s2', "title": 'Catalog entries', "items": [
            ('E06.7', 'Schema entries', F, 'p1',
             'Upstream: src/catalog/catalog_entry/schema_catalog_entry.cpp, src/catalog/catalog_entry/duck_schema_entry.cpp. '
             'Loup: source/catalog/catalog_entry/duck_schema_entry.loup. '
             'One CatalogSet per entry kind, create with ON CONFLICT (error, ignore, replace) and the "already exists" '
             'texts, foreign-key bookkeeping on the referenced table when a table with FKs is created or dropped, '
             'lookup with similar-entry search, drop with type check ("Existing object x is of type Table, trying to '
             'drop type View"). '
             'Depends on: E06.3. '
             'Tests: test/sql/catalog/test_schema_conflict.test, test/sql/create/create_or_replace.test, '
             'test/sql/alter/rename_schema. '
             'Done when: those tests pass.'),
            ('E06.8', 'Table entries and generated-column dependencies', F, 'p1',
             'Upstream: src/catalog/catalog_entry/table_catalog_entry.cpp, '
             'src/catalog/catalog_entry/column_dependency_manager.cpp. '
             'Loup: source/catalog/catalog_entry/table_catalog_entry.loup, '
             'source/catalog/catalog_entry/column_dependency_manager.loup. '
             'Columns and constraints, ToSQL/ColumnsToSQL (what duckdb_tables().sql and EXPORT DATABASE print, with '
             'quoting and constraint order), primary key lookup, virtual and rowid columns, update-constraint binding '
             'hooks; dependencies between generated columns and the errors when dropping or renaming a referenced '
             'column. '
             'Depends on: E06.2, E05. '
             'Tests: test/sql/catalog/table, test/sql/catalog/test_quoted_column_name.test, '
             'test/sql/catalog/test_incorrect_table_creation.test, test/sql/generated_columns. '
             'Done when: those tests pass.'),
            ('E06.9', 'DuckTableEntry: ALTER TABLE on the catalog side', F, 'p1',
             'Upstream: src/catalog/catalog_entry/duck_table_entry.cpp. '
             'Loup: source/catalog/catalog_entry/duck_table_entry.loup. '
             'Each alter produces a new table entry over new or shared storage: rename table/column, add/drop column '
             'and struct field, set/drop default, set/drop NOT NULL, change type with USING, add primary key, add/drop '
             'foreign key, set comment, partitioned/sorted-by options; constraint index remapping after a dropped '
             'column, dependency checks, rollback and commit hooks. Storage changes are E13/E16. '
             'Depends on: E06.8, E13, E16. '
             'Tests: test/sql/alter/add_col, test/sql/alter/drop_col, test/sql/alter/rename_col, test/sql/alter/alter_type, '
             'test/sql/alter/alter_col, test/sql/alter/default, test/sql/alter/struct, test/sql/alter/list, '
             'test/sql/alter/map, test/sql/alter/add_pk, test/sql/alter/rename_table. '
             'Done when: those directories pass.'),
            ('E06.10', 'View, sequence and type entries', F, 'p1',
             'Upstream: src/catalog/catalog_entry/view_catalog_entry.cpp, src/catalog/catalog_entry/sequence_catalog_entry.cpp, '
             'src/catalog/catalog_entry/type_catalog_entry.cpp. '
             'Loup: source/catalog/catalog_entry/view_catalog_entry.loup (and siblings). '
             'Views: stored query, aliases, names and types bound at creation and refreshed for dependent views, ToSQL. '
             'Sequences: nextval/currval state under transactions (usage recorded for the WAL), INCREMENT/MIN/MAX/'
             'START/CYCLE and the overflow errors ("nextval: reached maximum value of sequence"). Types: user types and '
             'enums with ToSQL. '
             'Depends on: E06.2, E15. '
             'Tests: test/sql/catalog/view, test/sql/catalog/sequence, test/sql/alter/rename_view, '
             'test/sql/types/test_user_type_errors_18452.test, test/sql/types/type. '
             'Done when: those tests pass.'),
            ('E06.11', 'Macro and function entries', F, 'p1',
             'Upstream: src/catalog/catalog_entry/macro_catalog_entry.cpp, '
             'src/include/duckdb/catalog/catalog_entry/scalar_macro_catalog_entry.hpp, '
             'src/include/duckdb/catalog/catalog_entry/table_macro_catalog_entry.hpp, '
             'src/catalog/catalog_entry/scalar_function_catalog_entry.cpp, '
             'src/catalog/catalog_entry/aggregate_function_catalog_entry.cpp, '
             'src/catalog/catalog_entry/table_function_catalog_entry.cpp, '
             'src/catalog/catalog_entry/pragma_function_catalog_entry.cpp, '
             'src/catalog/catalog_entry/copy_function_catalog_entry.cpp, '
             'src/include/duckdb/catalog/catalog_entry/function_entry.hpp, '
             'src/include/duckdb/catalog/catalog_entry/collate_catalog_entry.hpp. '
             'Loup: source/catalog/catalog_entry/macro_catalog_entry.loup (and siblings). '
             'Scalar and table macros with overloads and ToSQL, function entries holding function sets (with the '
             'AlterInfo that adds overloads), descriptions/examples metadata for duckdb_functions(), collations. '
             'Depends on: E06.2, E18. '
             'Tests: test/sql/catalog/function. '
             'Done when: test/sql/catalog/function (32 files) passes.'),
            ('E06.12', 'Index entries', F, 'p1',
             'Upstream: src/catalog/catalog_entry/index_catalog_entry.cpp, src/catalog/catalog_entry/duck_index_entry.cpp. '
             'Loup: source/catalog/catalog_entry/duck_index_entry.loup. '
             'Index info (type, constraint type, expressions, column ids, options), ToSQL, the link to the storage '
             'index (E17) and its cleanup on drop and rollback. '
             'Depends on: E06.2, E17. '
             'Tests: test/sql/create/create_index_on_issue_13643.test, test/sql/create/create_using_index.test, '
             'test/sql/index/create_index_options.test. '
             'Done when: those tests pass.'),
            ('E06.13', 'Coordinate system entries', F, 'p3',
             'Upstream: src/include/duckdb/catalog/catalog_entry/coordinate_system_catalog_entry.hpp, '
             'src/catalog/default/default_coordinate_systems.cpp. Loup: '
             'source/catalog/catalog_entry/coordinate_system_catalog_entry.loup. Built-in coordinate reference '
             'systems used by GEOMETRY CRS (E03) and the duckdb_coordinate_systems() table function. Depends '
             'on: E03, E20, E05. Tests: test/sql/types/geo. Done when: duckdb_coordinate_systems() equals the '
             'reference row for row.'),
        ]},
        {"key": 'E06.s3', "title": 'Dependencies', "items": [
            ('E06.14', 'Dependency model and dependency entries', F, 'p1',
             'Upstream: src/include/duckdb/catalog/dependency.hpp, src/catalog/dependency_list.cpp, '
             'src/catalog/dependency_catalog_set.cpp, src/catalog/catalog_entry/dependency/dependency_entry.cpp, '
             'src/catalog/catalog_entry/dependency/dependency_subject_entry.cpp, '
             'src/catalog/catalog_entry/dependency/dependency_dependent_entry.cpp. '
             'Loup: source/catalog/dependency_list.loup, source/catalog/catalog_entry/dependency/. '
             'Dependencies stored as catalog entries under mangled names (type, schema, name), subject and dependent '
             'sides with flags (blocking, automatic, ownership), the logical dependency list collected while binding. '
             'Depends on: E06.3. '
             'Tests: test/sql/catalog/dependencies/test_schema_dependency.test. '
             'Done when: unit tests create, scan and remove both sides of a dependency.'),
            ('E06.15', 'DependencyManager', F, 'p1',
             'Upstream: src/catalog/dependency_manager.cpp. '
             'Loup: source/catalog/dependency_manager.loup. '
             'AddObject, DropObject with CASCADE (and RESTRICT errors whose text lists the dependents exactly as '
             'upstream: "Cannot drop entry x because there are entries that depend on it"), AlterObject (rename and '
             're-point), ownership (ALTER SEQUENCE OWNED BY), reordering for checkpoints, scan for duckdb_dependencies(). '
             'Depends on: E06.14. '
             'Tests: test/sql/catalog/dependencies, test/sql/catalog/comment_on_dependencies.test. '
             'Done when: test/sql/catalog/dependencies (25 files) passes.'),
        ]},
        {"key": 'E06.s4', "title": 'Default objects', "items": [
            ('E06.16', 'Default generator, schemas and system views', F, 'p1',
             'Upstream: src/catalog/default/default_generator.cpp, src/catalog/default/default_schemas.cpp, '
             'src/catalog/default/default_views.cpp. '
             'Loup: source/catalog/default/default_views.loup (and siblings). '
             'Lazily created pg_catalog and information_schema schemas and the views in them, kept as the upstream SQL '
             'text verbatim (sqlite_master, duckdb_* views, pg_class, pg_attribute, ... information_schema.columns); '
             'they bind through E07 when first looked up. '
             'Depends on: E06.5, E05. '
             'Tests: test/sql/pg_catalog, test/sql/catalog/information_schema_read_only.test. '
             'Done when: test/sql/pg_catalog passes.'),
            ('E06.17', 'Default types and type-modifier binding', F, 'p1',
             'Upstream: src/catalog/default/default_types.cpp. '
             'Loup: source/catalog/default/default_types.loup. '
             'Built-in type names and aliases (INT4, BPCHAR, STRING, ...) resolved through the catalog, with the bind '
             'functions for modifiers: DECIMAL width/scale defaults and errors, VARCHAR(n) ignored length, '
             'TIMESTAMP precision variants, GEOMETRY CRS, ENUM/STRUCT/MAP/UNION constructors. '
             'Depends on: E03, E06.5. '
             'Tests: test/sql/types/decimal, test/sql/types/test_typeof.test, test/sql/types/alias. '
             'Done when: those tests pass.'),
            ('E06.18', 'Default macros and table macros', F, 'p1',
             'Upstream: src/catalog/default/default_functions.cpp, src/catalog/default/default_table_functions.cpp. '
             'Loup: source/catalog/default/default_functions.loup, source/catalog/default/default_table_functions.loup. '
             'The built-in SQL macros (pg_catalog compatibility functions, list helpers, ...) and table macros kept as '
             'upstream SQL text, parsed with Parser::ParseExpressionList (E05) on first use, with their named-parameter '
             'defaults. '
             'Depends on: E06.5, E05. '
             'Tests: test/sql/pg_catalog/system_functions.test, test/sql/catalog/function/information_schema_macro.test. '
             'Done when: duckdb_functions() lists the same macros with the same definitions as the reference.'),
        ]},
        {"key": 'E06.s5', "title": 'Persistence, catalog features and measures', "items": [
            ('E06.19', 'COMMENT ON, temporary objects and OID stability', F, 'p2',
             'Upstream: src/include/duckdb/catalog/catalog_entry.hpp, src/include/duckdb/catalog/catalog_set.hpp. '
             'Loup: source/catalog/catalog_entry.loup. '
             'Comments on every entry kind and on columns through SetCommentInfo/SetColumnCommentInfo, the temp catalog '
             'and its visibility, OIDs that stay the same across ALTER and checkpoints as upstream assigns them. '
             'Depends on: E06.9, E06.10. '
             'Tests: test/sql/catalog/comment_on.test, test/sql/catalog/comment_on_column.test, '
             'test/sql/catalog/comment_on_extended.test, test/sql/catalog/comment_on_pg_description.test, '
             'test/sql/catalog/test_alter_oid_stability.test, test/sql/catalog/test_temporary.test, '
             'test/sql/pragma/test_show_tables_temp_views.test. '
             'Done when: those tests pass.'),
            ('E06.20', 'Catalog serialization for checkpoints and the WAL', F, 'p1',
             'Upstream: src/storage/serialization/serialize_create_info.cpp, src/storage/serialization/serialize_constraint.cpp, '
             'src/storage/serialization/serialize_dependency.cpp, src/include/duckdb/storage/serialization/create_info.json, '
             'src/include/duckdb/storage/serialization/constraint.json, src/include/duckdb/storage/serialization/dependency.json. '
             'Loup: source/catalog/. '
             'Every entry kind turns into the CreateInfo the checkpoint and WAL write (GetInfo) and back, in the field '
             'order of the generated serializers (E02), for each serialization version the storage versions 64 to 68 '
             'use; catalog bytes in a checkpoint equal the reference\'s. '
             'Depends on: E02, E13. '
             'Tests: test/sql/storage/catalog, test/sql/catalog/comment_on_wal.test. '
             'Done when: those tests pass and a checkpointed catalog with one entry of each kind is byte-identical to '
             'the reference file (E13 checker).'),
            ('E06.21', 'Unit tests: catalog sets, dependencies and search path', T, 'p1',
             'Upstream: src/catalog/. '
             'Loup: tests/unit/catalog/. '
             'Visibility and conflicts of CatalogSet across interleaved transactions (create/alter/drop/rollback), '
             'dependency graph cascades and blocked drops, search-path parsing round trips, entry version cleanup. '
             'Depends on: E00, E15. '
             'Tests: test/sql/catalog/dependencies. '
             'Done when: tests/unit/catalog passes on both lanes.'),
            ('E06.22', 'Sweep: test/sql/catalog passes unchanged', T, 'p1',
             'Upstream: src/catalog/. '
             'Loup: source/catalog/. '
             'All 119 files of test/sql/catalog, including dependencies (25), function (32), sequence (7), table (10) '
             'and view (14). '
             'Depends on: E07, E09, E16. '
             'Tests: test/sql/catalog. '
             'Done when: every file the reference passes, passes.'),
            ('E06.23', 'Sweep: test/sql/pg_catalog passes unchanged', T, 'p1',
             'Upstream: src/catalog/default/. '
             'Loup: source/catalog/default/. '
             'All 18 files, including sqlalchemy.test and the slow pg_proc test. '
             'Depends on: E20. '
             'Tests: test/sql/pg_catalog. '
             'Done when: every file the reference passes, passes.'),
            ('E06.24', 'Sweep: test/sql/alter and test/sql/create, catalog side', T, 'p2',
             'Upstream: src/catalog/catalog_entry/. '
             'Loup: source/catalog/catalog_entry/. '
             'test/sql/alter (107 files) and test/sql/create (16) together with E16, which owns the execution side. '
             'Depends on: E16. '
             'Tests: test/sql/alter, test/sql/create. '
             'Done when: every file the reference passes, passes.'),
            ('E06.25', 'Performance: catalog-heavy workloads', T, 'p2',
             'Upstream: src/catalog/. '
             'Loup: source/catalog/. '
             'ALTER TABLE ADD COLUMN in a loop, creating and looking up 10,000 tables and views, and binder lookups of '
             'wide schemas, against the reference. '
             'Depends on: E35. '
             'Tests: benchmark/micro/catalog/add_column_empty.benchmark, test/sql/catalog/table/test_many_columns.test. '
             'Done when: within 2x of the reference (proposed factor).'),
            ('E06.26', 'Leak check: DDL in long-running sessions', T, 'p2',
             'Upstream: src/catalog/. '
             'Loup: source/catalog/. '
             'Native leak check (tools/leakcheck, E35) of 10,000 create/alter/drop cycles with rollbacks and '
             'concurrent readers: old versions, dependency entries and default entries are freed once no transaction '
             'can see them. '
             'Depends on: E35. '
             'Tests: test/sql/catalog/dependencies/test_concurrent_alter.test. '
             'Done when: no memory growth between cycle 1,000 and cycle 10,000.'),
        ]},
    ],
}
