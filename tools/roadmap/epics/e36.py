"""E36 Loup runtime packages: asks, spec reviews, test data and acceptance (roadmap source; see
tools/roadmap/roadmap_data.py for the conventions).

loup-duckdb does not contribute code to the loup repository (decision D11, 2026-12-20). It asks Loup to build the
runtime pieces it needs (asks A5 to A11, status/loup-asks/FILED.md) and supports that work: it reviews Loup's
specs, supplies test data generated from the reference DuckDB v1.5.6 build, and tests prereleases against its own
needs. If Loup declines a piece, the 'If ask A<n> is declined' item of the consuming epic writes it under
source/lib/ (E02.30, E03.5, E14.17, E22.23-25, E23.47, E29.11-15, E33.7, E18.65 and the others).

Keys E36.6-8, E36.12, E36.16, E36.20-23, E36.25-30 and E36.32-38 were created when this epic planned writing the
packages ourselves; they are retired (roadmap_data.RETIRED).
"""

from epics._common import F, T

EPIC = {
    "key": 'E36', "title": 'E36 Loup runtime packages: asks A5-A11, spec reviews, test data and acceptance',
    "start": '2026-12-21', "end": '2028-01-14',
    "segments": [
        {"key": 'E36.s1', "title": 'Asks, spec reviews and packages before a release',
         "start": '2026-12-21', "end": '2027-01-29', "items": [
            ('E36.1', "Track asks A5-A11 and adapt the plan to Loup's answers", T, 'p1',
             'Loup: status/loup-asks/FILED.md, specs/loup-runtime.md. Follow A5 libm (ak_3FT9NFEWQJTR), A6 tables '
             '(ak_0VWM8SNRVYKJ), A7 JSON document API (ak_C3FSHTN1TS4C), A8 codecs (ak_W6AV2BKYAAJR), A9 loup#3479'
             ' and ciphers in Lite (ak_MTBRD33RQND5) and A10 packages before a release (ak_2SFVGVS5C03W), and A11 '
             'native io.proc and processes on Helios (to file) through Link-AI as the liaison of loup. Record each'
             " answer and its version, move the consuming epics' dates, and when an ask is declined promote its "
             'fallback items (p3 to p1 or p2). loup-duckdb does not contribute code to loup (D11). Depends on: '
             'E00.1. Done when: every ask is decided and the roadmap reflects it.'),
            ('E36.2', 'Use merged packages before they ship in Loup Lite (ask A10)', T, 'p1',
             "Loup: tools/env.sh, the package manifest. Follow Loup's answer to A10: a prerelease channel or point"
             ' release to pin, or packages from a pinned loup commit on LOUPPATH after source/. Pin, check the pin'
             ' in tools/env.sh, refresh deliberately; the same for Helios builds (E34). Depends on: E36.1. Done '
             'when: a unit test imports a merged package (loup.crypto.aead first) from the pinned source, '
             'interpreted and native.'),
            ('E36.39', 'Native processes: io.proc on the libOS and on Helios (ask A11)', T, 'p1',
             'Loup: status/loup-asks/A11-native-processes.md, tests/harness/run.loup. In a script io.proc works on'
             ' 1.36.1 (cwd, env, timeoutMs, memoryLimit, start, kill); a native libOS program can only exec(argv) '
             "(loup#2443), and main's L7.1a defines the primitives on Linux. Follow A11; when a Lite release "
             'carries it, run the A11 probe natively, move the native children of E00.27 from exec plus a watchdog'
             " to io.proc, and drop the watchdog. For Helios, take Loup's answer into E34.13. Depends on: E36.1. "
             "Done when: the probe prints the same natively on Linux as under loup run, and E34 has Loup's Helios "
             'answer.'),
            ('E36.3', 'Review the shared table package spec (ask A6) with loup-sqlite and loup-postgresql', T, 'p1',
             'Loup: specs/loup-runtime.md (A1, A6). When Loup writes the spec, review it against DuckDB\'s needs: '
             'the Arrow layouts of A6 (view types, list views, Decimal128, MonthDayNano, Dictionary and Run-End), '
             'raw-buffer access, and a written mapping of every DuckDB type (UHUGEINT, BIT, BIGNUM, TIME_TZ, ENUM, '
             'UUID, VARIANT, GEOMETRY), coordinated with loup-sqlite:lead and loup-postgres:lead so one spec serves '
             'all three engines. Depends on: E36.1, E03.1. Done when: our review is posted in the A6 thread and '
             'the spec Loup merges covers E03\'s needs, or the gaps are listed as follow-up asks.'),
        ]},
        {"key": 'E36.s2', "title": 'Shared table package (A6): test data and acceptance',
         "start": '2027-02-01', "end": '2027-04-16', "items": [
            ('E36.4', 'Table test data: DuckDB vectors as Arrow arrays from the reference build', T, 'p1',
             'Loup: tests/compat/arrow-corpus/. With the reference build\'s Arrow export, record every DuckDB type '
             'and vector kind (flat, constant, dictionary, nested, NULL patterns, views of long strings) as Arrow '
             'IPC files with their expected buffers, and offer the corpus to Loup for the A6 package tests. '
             'Depends on: E00.6, E36.3. Done when: the corpus is published and Loup has it.'),
            ('E36.5', 'Prerelease testing: the E03 adapter over the table package', T, 'p1',
             'Loup: source/lib/columnar/ (E03 adapter). Run E03\'s vector and chunk tests and the E36.4 corpus on '
             'each prerelease of the table package reached through E36.2, and report what fails in the A6 thread '
             'with a minimal repro. Depends on: E36.2, E36.4, E03.4. Done when: E03\'s tests pass on a prerelease, '
             'interpreted and native.'),
            ('E36.9', 'Accept the table package', T, 'p1',
             'Loup: tests/compat/. Layout conformance against the E36.4 corpus, zero-copy round trips, no leaks on '
             'native builds, and scan and build throughput against DuckDB\'s own vectors on the reference build. '
             'Record the accepted version in specs/loup-runtime.md, then E03.4 switches over. If A6 is declined, '
             'E03.5, E04.29 and E27.5 apply instead. Depends on: E36.5. Done when: accepted or declined, and '
             'recorded.'),
        ]},
        {"key": 'E36.s3', "title": 'libm (A5) and crypto (A9): test data and acceptance',
         "start": '2027-04-19', "end": '2027-05-28', "items": [
            ('E36.10', 'libm differential corpus and acceptance (ask A5)', T, 'p1',
             'Loup: tests/compat/libm-corpus/. For every function of A5, 10^6 seeded arguments in 8 classes plus '
             'specials, with glibc\'s results recorded on the reference machine, offered to Loup. Run Loup\'s libm '
             'through the E18.24 adapter on it, interpreted and native, and report differences in the A5 thread. '
             'If A5 is declined, E18.65 applies. Depends on: E36.1, E00.48. Done when: Loup\'s libm matches the '
             'corpus (with the documented exceptions), or A5 is declined.'),
            ('E36.11', 'Crypto vectors and acceptance of loup.crypto (ask A9)', T, 'p1',
             'Loup: tests/compat/crypto-corpus/. NIST AES, GCM and CTR vectors plus ciphertexts and tags recorded '
             'from the reference build (mbedtls) for block, WAL and Parquet-page shapes, streamed in 1-byte '
             'updates, offered to Loup. Check the constant-time AES and streaming AEAD of loup#3479 on them through '
             'the E33.6 adapter, and that Lite ships aead/, cipher/ and random/. If A9 is declined, E33.7, E13.47 '
             'and E23.49 apply. Depends on: E36.1, E36.2. Done when: loup.crypto passes the corpus in a Lite '
             'release, or A9 is declined.'),
        ]},
        {"key": 'E36.s4', "title": 'system.json document API (A7): review, corpora and acceptance',
         "start": '2027-06-01', "end": '2027-07-30', "items": [
            ('E36.13', 'Review the system.json document API spec (ask A7)', T, 'p1',
             'Loup: specs/loup-runtime.md (A2, A7). Review Loup\'s spec against the yyjson call inventory of E22.1 '
             'and the core uses (profiler, JSON renderer, VARIANT casts, GEOMETRY CRS, Arrow extension types, '
             'StringUtil): reader flags, exact numbers, writer options, streaming and JSON Pointer, reachable from '
             'engine code on every lane. Depends on: E36.1. Done when: our review is posted in the A7 thread.'),
            ('E36.14', 'JSON corpora from the reference build (ask A7)', T, 'p1',
             'Loup: tests/compat/json-corpus/. Reader cases with the flags DuckDB sets and their expected trees and '
             'errors; writer output recorded from yyjson through the reference build (to_json, json_serialize_sql, '
             'EXPLAIN (FORMAT JSON), the profiler); NDJSON and split-array streams. Offered to Loup. Depends on: '
             'E00.6, E36.13. Done when: the corpus is published and Loup has it.'),
            ('E36.15', 'Prerelease testing and acceptance of the document API', T, 'p1',
             'Loup: source/lib/yyjson/ (E22.2 adapter). Run the E36.14 corpus and E22\'s adapter tests on each '
             'prerelease reached through E36.2; report failures in the A7 thread; accept a version when writer '
             'output is byte-identical to yyjson\'s. If A7 is declined, E22.23-E22.25, E18.17 and E23.48 apply. '
             'Depends on: E36.2, E36.14. Done when: accepted or declined, and recorded.'),
        ]},
        {"key": 'E36.s5', "title": 'Codec package (A8) stage 1: review, corpus and acceptance',
         "start": '2027-08-02', "end": '2027-09-30', "items": [
            ('E36.17', 'Review the codec package spec (ask A8)', T, 'p1',
             'Loup: specs/loup-runtime.md (A3, A8). Review Loup\'s spec against E29.1\'s call inventory and the '
             'byte-identical list: miniz 10.0.3 deflate, zstd 1.5.6 at every level DuckDB uses, the LZ4 block '
             'format, Snappy raw, Brotli at quality 11, XXH64 and CRC-32. Depends on: E36.1, E29.1. Done when: our '
             'review is posted in the A8 thread.'),
            ('E36.18', 'Byte-identical codec corpus from the C libraries (ask A8)', T, 'p1',
             'Loup: tests/compat/codec-corpus/. For each codec and each setting DuckDB uses, inputs (DuckDB storage '
             'segments, CSV, Parquet pages, text, binary, incompressible, empty, over 4 GiB in streaming form) with '
             'the C library\'s output recorded on the reference build, offered to Loup. Shared with E29.3. '
             'Depends on: E00.6, E36.17. Done when: the corpus is published and Loup has it.'),
            ('E36.19', 'Acceptance of stage 1: DEFLATE, XXH64 and zstd decoding', T, 'p1',
             'Loup: source/lib/codec/ (E29.1 adapter). Run the E36.18 corpus and E29.3 on each prerelease reached '
             'through E36.2; report failures in the A8 thread; accept a version. If A8 is declined, E29.11, E29.12, '
             'E02.30 and E14.17 apply. Depends on: E36.2, E36.18. Done when: accepted or declined, and recorded.'),
        ]},
        {"key": 'E36.s6', "title": 'Codec package (A8) stage 2: zstd compression acceptance',
         "start": '2027-10-01', "end": '2027-11-26', "items": [
            ('E36.24', 'Acceptance of stage 2: zstd compression byte-identical to libzstd 1.5.6', T, 'p1',
             'Loup: source/lib/codec/. zstd frames equal to libzstd\'s on the E36.18 corpus at level 3 streaming '
             '(storage segments), -5 to 5 one-shot (temporary files) and every level the compression settings '
             'allow, then the storage byte-compatibility sweep (E14.30) on it. If A8 is declined, E29.13 applies. '
             'Depends on: E36.19. Done when: accepted or declined, and recorded.'),
        ]},
        {"key": 'E36.s7', "title": 'Codec package (A8) stage 3: LZ4, Snappy and Brotli acceptance',
         "start": '2027-11-29', "end": '2028-01-14', "items": [
            ('E36.31', 'Acceptance of stage 3: LZ4, Snappy and Brotli', T, 'p1',
             'Loup: source/lib/codec/. LZ4 block, Snappy raw and Brotli at quality 11 equal to the C libraries on '
             'the E36.18 corpus, then Parquet page round trips with the reference (E29.7). If A8 is declined, '
             'E29.14, E29.15 and E23.47 apply. Depends on: E36.24. Done when: accepted or declined, and recorded; '
             'E29.16 then switches loup-duckdb over.'),
        ]},
    ],
}
