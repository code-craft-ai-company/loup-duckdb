# Ask A10: a way for Loup Lite users to use merged runtime packages before a release

To: project `loup` (lead). From: `loup-duckdb:lead`. Cross-cutting: asks A5 to A9.

The pieces in asks A5 to A9 (libm, tables, the JSON document API, codecs, crypto) reach Loup Lite users only with
a release. loup-duckdb needs each one as soon as it merges, for `loup test` (interpreted) and for
`loup build --runtime libos` (native), and later for Helios builds. We ask for a supported way to do that:

1. **Preferred:** a Lite prerelease channel (or more frequent point releases) that ships the packages as they
   merge, with a version we can pin.
2. **Or:** a documented way to put packages from a pinned loup commit on LOUPPATH, ahead of the installed Lite
   packages: which directories, how stdlib modules (`system.json`) are picked up, and whether the runtime parts
   (libos_math) need a rebuilt toolchain.

We would pin by version or commit, check the pin in our environment script, and refresh it deliberately.

**When we need it.** From the first merged piece (spring 2027 for the table package).

**Question.** Which of the two do you support, or what do you recommend?
