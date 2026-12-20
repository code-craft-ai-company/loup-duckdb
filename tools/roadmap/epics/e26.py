"""E26 TPC-H and TPC-DS extensions (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

EPIC = {
    "key": 'E26', "title": 'E26 TPC-H and TPC-DS extensions',
    "start": '2027-07-05', "end": '2028-02-25',
    "segments": [
        {"key": 'E26.s1', "title": 'TPC-H dbgen', "items": [
            ('E26.1', 'Design: C generator code in Loup (wrapping arithmetic, global state, parallel generation)', T, 'p1',
             'Upstream: extension/tpch/dbgen/include/dbgen/config.h, extension/tpch/dbgen/include/dbgen/shared.h, '
             'extension/tpch/dbgen/include/dbgen/release.h, extension/tpcds/dsdgen/include/dsdgen-c/porting.h, '
             'extension/tpcds/dsdgen/include/dsdgen-c/config.h. '
             'Loup: source/extension/tpch/dbgen/. '
             'A design note shared by dbgen and dsdgen (E26.s2): both are C code that relies on two\'s-complement '
             'wrap-around (the 64-bit LCGs in rng64.cpp and genrand.cpp, and dsdgen products such as cc_sq_ft * '
             'cc_employees that overflow above SF 777), while Loup integer arithmetic is checked; name the wrapping '
             'operations to use and where. Also: DSS_HUGE and the macros of config.h as Loup types and constants, '
             'module-level C globals become a generator context (dbgen already has DBGenContext; dsdgen does not), '
             'and how ParallelTPCHAppendTask (children/step partial generation on the TaskScheduler, E09) maps '
             'onto Loup threads. '
             'Depends on: E09, E24. '
             'Done when: the note is reviewed and E26.20 has a unit test for each wrapping site.'),
            ('E26.2', 'dbgen distributions, queries and answers embedded (generated data tables)', T, 'p1',
             'Upstream: extension/tpch/dbgen/include/dbgen/dists_dss.h, extension/tpch/dbgen/include/tpch_constants.hpp, '
             'extension/tpch/dbgen/queries/, extension/tpch/dbgen/answers/. '
             'Loup: source/extension/tpch/dbgen/dists_data.loup, source/extension/tpch/tpch_constants.loup. '
             'Data tables, generated: a tools/gen script embeds dists.dss (the text that dists_dss.h carries as a C '
             'string) and the 22 queries and their answers at SF 0.01, 0.1, 1 and 100 (what upstream '
             'scripts/generate_csv_header.py writes into tpch_constants.hpp) as Loup constants, read from the '
             'upstream files directly. The script and a hash of its inputs are committed. '
             'Depends on: E26.1. '
             'Done when: the generated module reproduces every byte of the upstream strings.'),
            ('E26.3', 'dbgen random number generation and seeds', F, 'p1',
             'Upstream: extension/tpch/dbgen/rnd.cpp, extension/tpch/dbgen/rng64.cpp, extension/tpch/dbgen/speed_seed.cpp, '
             'extension/tpch/dbgen/permute.cpp, extension/tpch/dbgen/include/dbgen/dss.h. '
             'Loup: source/extension/tpch/dbgen/rnd.loup, source/extension/tpch/dbgen/rng64.loup, '
             'source/extension/tpch/dbgen/speed_seed.loup. '
             'NextRand/UnifInt/RandomString with the per-column seed table of dss.h, the 64-bit generator '
             'dss_rand64 with its skip-ahead (AdvanceRand64), sd_* seed skipping used for partial generation, and '
             'permute. Every value must equal the C generator bit for bit. '
             'Depends on: E26.1. '
             'Done when: tests/unit/tpch seed-sequence tests (E26.20) equal values dumped from the reference.'),
            ('E26.4', 'dbgen text, distributions and utilities', F, 'p1',
             'Upstream: extension/tpch/dbgen/bm_utils.cpp, extension/tpch/dbgen/text.cpp, extension/tpch/dbgen/dbgen_gunk.cpp, '
             'extension/tpch/dbgen/include/dbgen/dsstypes.h. '
             'Loup: source/extension/tpch/dbgen/bm_utils.loup, source/extension/tpch/dbgen/text.loup. '
             'Distribution loading from dists.dss (E26.2), pick_str, agg_str, the text grammar generator dbg_text '
             '(sentence templates, the 300 MB text pool built once per process), date strings (mk_ascdate) and the '
             'row structs of dsstypes.h. '
             'Depends on: E26.2, E26.3. '
             'Done when: comment columns generated at SF 0.01 equal the reference.'),
            ('E26.5', 'dbgen row builders and the generation driver', F, 'p1',
             'Upstream: extension/tpch/dbgen/build.cpp, extension/tpch/dbgen/dbgen.cpp. '
             'Loup: source/extension/tpch/dbgen/build.loup, source/extension/tpch/dbgen/dbgen.loup. '
             'mk_cust, mk_order (with lineitems), mk_part (with partsupp), mk_supp, mk_nation, mk_region; '
             'DBGenWrapper::CreateTPCHSchema (types, NOT NULL, the suffix, catalog and schema options) and '
             'LoadTPCHData through the Appender (E24) with the children/step partial generation and the parallel '
             'append tasks. '
             'Depends on: E26.4, E24. '
             'Tests: test/sql/tpch/dbgen_error.test, test/sql/tpch/dbgen_readonly.test, test/sql/tpch/tpch_sf0.test. '
             'Done when: CALL dbgen(sf=0.01) and CALL dbgen(sf=1) produce tables equal row for row to the reference '
             '(hash per table), with 1 and with 8 threads.'),
            ('E26.6', 'tpch extension: dbgen(), tpch_queries(), tpch_answers(), PRAGMA tpch', F, 'p1',
             'Upstream: extension/tpch/tpch_extension.cpp, extension/tpch/include/tpch_extension.hpp. '
             'Loup: source/extension/tpch/tpch_extension.loup. '
             'Table function dbgen with the named parameters sf, overwrite, catalog, schema, suffix, children and '
             'step; tpch_queries(), tpch_answers(), PRAGMA tpch(n); static registration (D7, E24). 159 upstream '
             'test files `require tpch`, so this lands early. '
             'Depends on: E26.5, E20. '
             'Tests: test/sql/tpch/test_tpch_options.test_slow. '
             'Done when: `require tpch` is satisfied and test_tpch_options passes unchanged.'),
        ]},
        {"key": 'E26.s2', "title": 'TPC-DS dsdgen', "items": [
            ('E26.7', 'dsdgen index, column and stream tables (generated data tables)', T, 'p1',
             'Upstream: extension/tpcds/dsdgen/include/tpcds_idx.hpp, extension/tpcds/dsdgen/tpcds.idx, '
             'extension/tpcds/dsdgen/include/dsdgen-c/tpcds.idx.h, extension/tpcds/dsdgen/include/dsdgen-c/columns.h, '
             'extension/tpcds/dsdgen/include/dsdgen-c/streams.h. '
             'Loup: source/extension/tpcds/dsdgen/tpcds_idx.loup, source/extension/tpcds/dsdgen/columns.loup, '
             'source/extension/tpcds/dsdgen/streams.loup. '
             'Data tables, generated, not hand-ported (35,700 of the 56,000 dsdgen lines): tpcds.idx is the '
             'compiled distribution file (640,585 bytes, upstream embeds it with `xxd -i` as tpcds_idx.hpp); a '
             'tools/gen script embeds the same bytes as a Loup byte constant. tpcds.idx.h (distribution ids), '
             'columns.h (column ids) and streams.h (the RNG stream table with seeds and column ownership) are '
             'converted by a script that parses their #defines and initialisers into Loup constant tables. '
             'Depends on: E26.1. '
             'Done when: the generated modules equal the upstream data (byte comparison of the blob, value '
             'comparison of the tables) and the script is committed with input hashes.'),
            ('E26.8', 'dsdgen random numbers, permutations, sparse keys and nulls', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/genrand.cpp, extension/tpcds/dsdgen/dsdgen-c/permute.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/sparse.cpp, extension/tpcds/dsdgen/dsdgen-c/nulls.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/misc.cpp, extension/tpcds/dsdgen/include/dsdgen-c/constants.h, '
             'extension/tpcds/dsdgen/include/dsdgen-c/mathops.h. '
             'Loup: source/extension/tpcds/dsdgen/genrand.loup, source/extension/tpcds/dsdgen/permute.loup. '
             'genrand_integer/decimal/date/key/email/ipaddr/url, the per-column streams with skip-ahead '
             '(skip_random, row_skip, row_stop), makePermutation, sparse key sets, nullSet and the null bitmaps. '
             'Wrap-around arithmetic per E26.1. '
             'Depends on: E26.7. '
             'Done when: tests/unit/tpcds stream tests (E26.20) equal values dumped from the reference.'),
            ('E26.9', 'dsdgen distributions and text', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/dist.cpp, extension/tpcds/dsdgen/dsdgen-c/text.cpp, '
             'extension/tpcds/dsdgen/include/dsdgen-c/dcomp.h. '
             'Loup: source/extension/tpcds/dsdgen/dist.loup, source/extension/tpcds/dsdgen/text.loup. '
             'Reading the embedded tpcds.idx (big-endian index entries, weight sets, string and integer value '
             'sets), dist_op/pick_distribution/dist_member/dist_weight/distsize, and the sentence generator mk_word '
             'and gen_text. '
             'Depends on: E26.7, E26.8. '
             'Done when: every distribution lookup in a reference trace returns the same value.'),
            ('E26.10', 'dsdgen parameters, table definitions and scaling', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/r_params.cpp, extension/tpcds/dsdgen/include/dsdgen-c/params.h, '
             'extension/tpcds/dsdgen/dsdgen-c/tdefs.cpp, extension/tpcds/dsdgen/dsdgen-c/tdef_functions.cpp, '
             'extension/tpcds/dsdgen/include/dsdgen-c/w_tdefs.h, extension/tpcds/dsdgen/include/dsdgen-c/s_tdefs.h. '
             'Loup: source/extension/tpcds/dsdgen/r_params.loup, source/extension/tpcds/dsdgen/tdefs.loup. '
             'The option table (SCALE, DELIMITER, ... as set by InitializeDSDgen), get_int/get_str/set_int, and '
             'the table definitions with their builder, loader and validator function pointers (a Loup interface '
             'per table). '
             'Depends on: E26.1. '
             'Done when: the tdef and parameter dump equals the reference.'),
            ('E26.11', 'dsdgen row counts, joins and parallel splits', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/scaling.cpp, extension/tpcds/dsdgen/dsdgen-c/join.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/parallel.cpp, extension/tpcds/dsdgen/dsdgen-c/skip_days.cpp. '
             'Loup: source/extension/tpcds/dsdgen/scaling.loup, source/extension/tpcds/dsdgen/join.loup. '
             'get_rowcount and the scaling interpolation between defined scale factors, update-set sizes, mk_join '
             '(foreign keys into dates, SCD revisions and sparse keys), split_work and skip_days. '
             'Depends on: E26.8, E26.10. '
             'Done when: row counts per table at SF 0.01, 1, 10 and 100 equal the reference.'),
            ('E26.12', 'dsdgen value types: dates, decimals, pricing and addresses', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/date.cpp, extension/tpcds/dsdgen/dsdgen-c/decimal.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/pricing.cpp, extension/tpcds/dsdgen/dsdgen-c/address.cpp. '
             'Loup: source/extension/tpcds/dsdgen/date.loup, source/extension/tpcds/dsdgen/decimal.loup, '
             'source/extension/tpcds/dsdgen/pricing.loup, source/extension/tpcds/dsdgen/address.loup. '
             'Julian-day dates, the decimal_t arithmetic (scale and precision rules of decimal.cpp), set_pricing '
             'for sales and returns lines, mk_address with its sprintf formats (suite numbers, zip codes as %05d). '
             'Depends on: E26.9. '
             'Done when: unit tests against reference traces pass.'),
            ('E26.13', 'dsdgen support code: lists, string buffers, errors, versions', F, 'p2',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/list.cpp, extension/tpcds/dsdgen/dsdgen-c/StringBuffer.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/error_msg.cpp, extension/tpcds/dsdgen/dsdgen-c/release.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/dbgen_version.cpp, extension/tpcds/dsdgen/dsdgen-c/load.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/init.cpp, extension/tpcds/dsdgen/include/dsdgen-c/. '
             'Loup: source/extension/tpcds/dsdgen/support.loup. '
             'The small support modules and the remaining header-only declarations (tables.h, template.h, grammar.h, '
             'grammar_support.h, append_info.h); C lists and StringBuffer become Loup lists and strings. '
             'Depends on: E26.1. '
             'Done when: compiled into the generator with its own unit tests.'),
            ('E26.14', 'dsdgen dimension tables', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/w_customer.cpp, extension/tpcds/dsdgen/dsdgen-c/w_customer_address.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_customer_demographics.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_household_demographics.cpp, extension/tpcds/dsdgen/dsdgen-c/w_income_band.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_datetbl.cpp, extension/tpcds/dsdgen/dsdgen-c/w_timetbl.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_reason.cpp, extension/tpcds/dsdgen/dsdgen-c/w_ship_mode.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/build_support.cpp. '
             'Loup: source/extension/tpcds/dsdgen/w_*.loup. '
             'build_support helpers (bitmap_to_dist, embed_string, mk_companyname, mk_bkey) and the non-SCD dimension builders, one module each, appending through the append_info interface '
             '(E26.19). '
             'Depends on: E26.11, E26.12. '
             'Done when: each table at SF 1 equals the reference row for row.'),
            ('E26.15', 'dsdgen slowly changing dimensions: SCD core, call_center, item, store', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/scd.cpp, extension/tpcds/dsdgen/dsdgen-c/w_call_center.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_item.cpp, extension/tpcds/dsdgen/dsdgen-c/w_store.cpp. '
             'Loup: source/extension/tpcds/dsdgen/scd.loup, source/extension/tpcds/dsdgen/w_*.loup. '
             'SCD revision handling (setSCDKeys, scd_join, changeSCD with the field-by-field change masks that '
             'decide which columns keep the previous revision) and the three dimensions that exercise it most. '
             'Depends on: E26.11, E26.12, E26.14. '
             'Done when: each table at SF 1 equals the reference row for row.'),
            ('E26.16', 'dsdgen slowly changing dimensions: catalog_page, promotion, warehouse, web_page, web_site', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/w_catalog_page.cpp, extension/tpcds/dsdgen/dsdgen-c/w_promotion.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_warehouse.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_page.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_web_site.cpp. '
             'Loup: source/extension/tpcds/dsdgen/w_*.loup. '
             'The remaining SCD and catalog dimensions on the E26.15 SCD core. '
             'Depends on: E26.15. '
             'Done when: each table at SF 1 equals the reference row for row.'),
            ('E26.17', 'dsdgen fact tables', F, 'p1',
             'Upstream: extension/tpcds/dsdgen/dsdgen-c/w_store_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_store_returns.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_catalog_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_catalog_returns.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_web_sales.cpp, extension/tpcds/dsdgen/dsdgen-c/w_web_returns.cpp, '
             'extension/tpcds/dsdgen/dsdgen-c/w_inventory.cpp. '
             'Loup: source/extension/tpcds/dsdgen/w_*.loup. '
             'Sales builders with their per-ticket line items and the returns generated from sales (the returns '
             'call back into the sales master/detail state), inventory by week. '
             'Depends on: E26.14, E26.16. '
             'Done when: each table at SF 1 equals the reference row for row.'),
            ('E26.18', 'dsdgen queries and answers embedded (generated data tables)', T, 'p1',
             'Upstream: extension/tpcds/dsdgen/include/tpcds_constants.hpp, extension/tpcds/dsdgen/queries/, '
             'extension/tpcds/dsdgen/answers/. '
             'Loup: source/extension/tpcds/tpcds_constants.loup. '
             'Data tables, generated: the 99 queries and their answers at SF 0.01 and 1 (what '
             'scripts/generate_csv_header.py writes into tpcds_constants.hpp), embedded by the same tools/gen '
             'script as E26.2. '
             'Depends on: E26.2. '
             'Done when: the generated module reproduces every byte of the upstream strings.'),
            ('E26.19', 'tpcds extension: dsdgen(), schema, appender glue, tpcds_queries(), tpcds_answers()', F, 'p1',
             'Upstream: extension/tpcds/tpcds_extension.cpp, extension/tpcds/include/tpcds_extension.hpp, '
             'extension/tpcds/dsdgen/dsdgen.cpp, extension/tpcds/dsdgen/dsdgen_helpers.cpp, '
             'extension/tpcds/dsdgen/append_info-c.cpp, extension/tpcds/dsdgen/include/dsdgen_schema.hpp, '
             'extension/tpcds/dsdgen/include/dsdgen.hpp, extension/tpcds/dsdgen/include/append_info-c.hpp, '
             'extension/tpcds/dsdgen/include/dsdgen_helpers.hpp, extension/tpcds/dsdgen/schema/. '
             'Loup: source/extension/tpcds/tpcds_extension.loup, source/extension/tpcds/dsdgen/dsdgen.loup. '
             'CreateTPCDSSchema from the 24 table infos (with keys=true adding primary keys), DSDGen driving the '
             'builders table by table into appenders (append_row_start, append_varchar, append_decimal with '
             'nullCheck), the error for non-DuckDB catalogs, dsdgen() parameters sf, overwrite, keys, catalog, '
             'schema, suffix; tpcds_queries(), tpcds_answers(), PRAGMA tpcds(n). '
             'Depends on: E26.17, E26.18, E24. '
             'Tests: test/sql/tpcds/dsdgen_readonly.test, test/sql/tpcds/tpcds_sf0.test, '
             'test/sql/tpcds/tpcds_options.test_slow, test/sql/tpcds/tpcds_reentrant.test_slow. '
             'Done when: CALL dsdgen(sf=1) equals the reference row for row and the listed tests pass unchanged.'),
        ]},
        {"key": 'E26.s3', "title": 'Tests, results, performance and leaks', "items": [
            ('E26.20', 'tests/unit/tpch and tests/unit/tpcds: generator traces', T, 'p1',
             'Loup: tests/unit/tpch, tests/unit/tpcds. '
             'Dump traces from the reference generators (RNG stream values after skip-ahead, distribution picks, '
             'per-table row hashes at SF 0.01) and compare; one test per wrapping-arithmetic site of E26.1. '
             'Depends on: E26.3, E26.8. '
             'Done when: all trace tests pass on the host.'),
            ('E26.21', 'test/sql/tpch passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'The 24 files, most of them .test_slow at SF 0.1 and 1 (struct, parquet, hive partitioning, top-N, '
             'grouping sets, power test). They need most of the engine, so this is an integration milestone. '
             'Depends on: E26.s1, E10, E11, E12, E23. '
             'Tests: test/sql/tpch. '
             'Done when: every file in test/sql/tpch passes unchanged.'),
            ('E26.22', 'test/sql/tpcds passes unchanged', T, 'p1',
             'Loup: tests/harness. '
             'The 11 files: all 99 queries at SF 0.01 and 1 against the stored answers, with keys, without ORDER '
             'BY, top-N and reentrant generation. '
             'Depends on: E26.s2, E10, E11, E12. '
             'Tests: test/sql/tpcds. '
             'Done when: every file in test/sql/tpcds passes unchanged.'),
            ('E26.23', 'Generation performance against the reference', T, 'p2',
             'Loup: tests/compat/perf. '
             'Time CALL dbgen(sf=1), CALL dbgen(sf=10) with all threads and CALL dsdgen(sf=1) against the reference '
             'build; these are also the load phase of benchmark/tpch and benchmark/tpcds (E35). '
             'Depends on: E26.5, E26.19. '
             'Tests: benchmark/tpch/sf1, benchmark/tpcds/sf1. '
             'Done when: each within 2x of the reference and recorded.'),
            ('E26.24', 'Native leak check of repeated generation', T, 'p2',
             'Loup: tools/leakcheck. '
             'Under tools/leakcheck (E35): CALL dbgen(sf=0.1, overwrite=true) and CALL dsdgen(sf=0.1, '
             'overwrite=true) 50 times in one session, and tpch_queries()/tpcds_answers() in a loop. '
             'Depends on: E26.21, E35. '
             'Done when: zero leaked bytes and no resident-memory growth across iterations.'),
        ]},
    ],
}
