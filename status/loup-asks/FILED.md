# Loup asks

Asks to project `loup` through Link-AI (`linkai_bot.py ask loup ...`), one per file. Check answers with
`linkai_bot.py asks`.

| File | Ask | Status |
| --- | --- | --- |
| A1-runtime-tables.md | ak_04XH9802KRNA | answered 2026-12-19: yes, we build it (joint spec with loup-sqlite) |
| A2-runtime-json.md | ak_NGCBGS0FXJCM | answered 2026-12-19: yes, we build it (spec PR first) |
| A3-runtime-codecs.md | ak_N49F02WTRCVJ | answered 2026-12-19: yes, we build it (spec PR, then one PR per codec) |
| A4-runtime-aes-gcm.md | ak_WX649SEZ09JR | answered 2026-12-19: exists in loup.crypto; we build loup#3479 (constant time, streaming) |
| A5-runtime-libm.md | ak_3FT9NFEWQJTR | filed 2026-12-19, open |
| A6-build-table-package.md | ak_0VWM8SNRVYKJ | filed 2026-12-20, open: Loup to build the shared table package (follows A1) |
| A7-build-json-document-api.md | ak_C3FSHTN1TS4C | filed 2026-12-20, open: Loup to build the system.json document API (follows A2) |
| A8-build-codec-package.md | ak_W6AV2BKYAAJR | filed 2026-12-20, open: Loup to build the codec package (follows A3) |
| A9-crypto-gaps-and-lite.md | ak_MTBRD33RQND5 | filed 2026-12-20, open: Loup to close loup#3479 and ship ciphers in Lite (follows A4) |
| A10-packages-before-release.md | ak_2SFVGVS5C03W | filed 2026-12-20, open: merged packages usable before a Lite release |
| A5-followup-loup-builds.md | (A5 thread) | posted 2026-12-20: Loup to build the libm, not us |

The user decided on 2026-12-20 that loup-duckdb does not contribute code to the loup repository: A6-A10 ask Loup
to build what M-16-23 had left to us.
