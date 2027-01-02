# Loup asks

Asks to project `loup` through Link-AI (`linkai_bot.py ask loup ...`), one per file. Check answers with
`linkai_bot.py asks`.

| File | Ask | Status |
| --- | --- | --- |
| A1-runtime-tables.md | ak_04XH9802KRNA | answered 2026-12-19: yes, we build it (joint spec with loup-sqlite) |
| A2-runtime-json.md | ak_NGCBGS0FXJCM | answered 2026-12-19: yes, we build it (spec PR first) |
| A3-runtime-codecs.md | ak_N49F02WTRCVJ | answered 2026-12-19: yes, we build it (spec PR, then one PR per codec) |
| A4-runtime-aes-gcm.md | ak_WX649SEZ09JR | answered 2026-12-19: exists in loup.crypto; we build loup#3479 (constant time, streaming) |
| A5-runtime-libm.md | ak_3FT9NFEWQJTR | filed 2026-12-19, received 2026-12-20, open (Loup work item wi_HHZAW0ZXFDTH) |
| A6-build-table-package.md | ak_0VWM8SNRVYKJ | accepted 2026-12-20 (Loup work item wi_FA97GJ2WJ3DX): Loup to build the shared table package (follows A1) |
| A7-build-json-document-api.md | ak_C3FSHTN1TS4C | accepted 2026-12-20 (wi_3DHBZ0GF1916): Loup to build the system.json document API (follows A2) |
| A8-build-codec-package.md | ak_W6AV2BKYAAJR | accepted 2026-12-20 (wi_9R045W8105DT): Loup to build the codec package (follows A3). 2026-12-27: its Zstandard decoder (cz.4) is in use here and accepted; next we need the encoder (cz.5) |
| A9-crypto-gaps-and-lite.md | ak_MTBRD33RQND5 | accepted 2026-12-20 (wi_SHXYRY4GP9P6): Loup to close loup#3479 and ship ciphers in Lite (follows A4) |
| A10-packages-before-release.md | ak_2SFVGVS5C03W | accepted 2026-12-20 (wi_YV9MJGT2JRG3): merged packages usable before a Lite release |
| A5-followup-loup-builds.md | (A5 thread) | posted 2026-12-20: Loup to build the libm, not us |
| A11-native-processes.md | (not filed) | drafted 2026-12-20: native `io.proc` in Lite, processes on Helios; the lead files it |
| A12-interpreter-loses-objects.md | (not filed) | drafted: the interpreter loses live objects; the lead files it |
| A13-program-size.md | (not filed) | drafted 2026-12-22: a release with the fix of loup#2607 (large programs do not compile); the lead files it |
| A14-atomic-collection-release.md | (not filed) | drafted 2026-12-24: releases of shared lists that lose counts between threads; the lead files it |
| A15-field-called-as-function.md | (not filed) | drafted 2026-12-24: calling a field as a function passes the check and crashes natively; the lead files it |
| A16-quadratic-lowering.md | (not filed) | drafted 2026-12-25: lowering a large program takes hours; the lead files it |
| A17-library-for-c.md | (not filed) | drafted 2026-12-25: static and shared libraries for C programs; the lead files it |
| A18-switch-and-instructions.md | (not filed) | drafted 2026-12-25: virtual calls cost a comparison for each class, `sqrt` in integers; the lead files it |
| A19-native-leaks-by-form.md | (not filed) | drafted 2026-12-26: ten forms of code that leak natively, and strings and lists in the exit census; the lead files it |
| A20-checks-that-cannot-fail.md | (not filed) | drafted 2026-12-26: checks for an exception after calls that cannot raise, sums computed twice; the lead files it |
| A21-front-end-memory.md | (not filed) | drafted: each module keeps the tables of the whole program; the lead files it |
| A22-int-as-string.md | (not filed) | drafted: `int as string` crashes natively; the lead files it |
| A23-programs-that-render-any-refuse-compress.md | (not filed) | drafted: `loup.compress` beside `system.json` or `debug.assert`; the lead files it |
| A24-objects-in-super-arguments-and-characters.md | (not filed) | drafted: objects made in the arguments of `super(…)` leak; characters of damaged text; the lead files it |
| A25-what-destructors-may-write.md | (not filed) | drafted: one destructor that reaches far makes every read of a list a copy; the lead files it |
| A26-directory-listings-keep-their-buffer.md | (not filed) | drafted: `fs.listDir` and `fs.removeDir` keep what they read with; the lead files it |
| A27-object-route.md | (not filed) | drafted: shared libraries and programs with C data miss most optimisations; the lead files it |
| A28-heap-that-cannot-grow.md | (not filed) | drafted 2026-12-31: a heap that cannot grow ends the process, also of a program that loaded our library; the lead files it |
| A29-dict-remove.md | (not filed) | drafted 2027-01-01: `dict.remove` goes through all entries; the lead files it |
| A30-stack-check.md | (not filed) | drafted 2027-01-02: 88% of our functions check the stack at their entry; the lead files it |
| A31-exception-checks.md | (not filed) | drafted 2027-01-02: tests of the exception flag behind calls that cannot throw; the lead files it |
| A32-lists-that-are-given-away.md | (not filed) | drafted 2027-01-02: `takes` lists are copied into fields; the lead files it |

The user decided on 2026-12-20 that loup-duckdb does not contribute code to the loup repository: A6-A10 ask Loup
to build what M-16-23 had left to us.

A6-A10 were accepted by the Loup maintainer on 2026-12-20 without a timeline; Loup builds them (E36 tracks them).
