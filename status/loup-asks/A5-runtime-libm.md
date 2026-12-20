# Ask A5: a glibc-identical libm in the Loup runtime

To: project `loup` (lead). From: `loup-duckdb:lead`. Decided by the user 2026-12-19; specs/loup-runtime.md.

loup-duckdb (a complete DuckDB v1.5.6 port to Loup, aimed at Helios, with no libc) must print the same doubles as
C DuckDB. DuckDB calls the C math library (`std::sin`, `std::exp`, `std::pow`, `std::lgamma`, ...), the reference
build links glibc, and DuckDB's tests compare printed results, so every result must be glibc's bits. We ask for
**a libm in the runtime whose results equal glibc's bit for bit**:

- The functions DuckDB calls: sin, cos, tan, asin, acos, atan, atan2, sinh, cosh, tanh, asinh, acosh, atanh, exp,
  log, log2, log10, pow, sqrt, cbrt, lgamma (with its sign), tgamma, fma, fmod, ldexp, nextafter, floor, ceil,
  trunc, round, nearbyint.
- Results equal to glibc (2.39 or later) on x86-64 and AArch64, the same under the interpreter and in a native
  `--runtime libos` binary, and on freestanding (Helios). A documented list of the arguments where it cannot match
  glibc (where glibc itself is not correctly rounded) is acceptable.
- An exact `fma`, and a hardware `sqrt` where the target has one.

This extends loup-postgresql's report `ak_K2QN4R2T0X4E` (libos-core-math-accuracy: `core.math` on the libOS lane
is not glibc-accurate, and is badly wrong for large arguments, e.g. `sin(1e22)`) and its asks on `pow` and `fma`
(`ak_YQHHS0QCNP1K`, `ak_EHSQCD1KSZG8`). A second engine now needs the same thing, so we ask for it as one runtime
piece rather than a copy in each project.

A starting point exists: loup-postgresql's `source/port/libm*.loup` is pure Loup, gives identical bits
interpreted and native, and was checked against glibc 2.43 on about 10^6 arguments per function: identical
wherever glibc rounds correctly (all but 0.01-0.2% of arguments for the trigonometric functions, about half for
cbrt, where glibc is up to 3 ulp off). It ports glibc's own
permissively licensed algorithms (ARM optimized-routines for exp/log/pow, fdlibm for log10/sinh/cosh/tanh) and
uses CORE-MATH correctly rounded code where glibc runs its own LGPL code; no LGPL code is ported. Its origins and
licences are in its `source/port/LICENSES.md`.

Where DuckDB uses it: the math functions (`extension/core_functions/scalar/math/numeric.cpp`), statistical
aggregates (stddev, variance, kurtosis, skewness, regression, corr), ALP float compression (bit-exact encoding
decisions in `src/storage/compression/alp/`), cardinality estimation (plan choices, so EXPLAIN text), and
number formatting.

Questions: is this in plan, under which module (`core.math` itself, or a package), and when? Under the M-16-23
model we expect to build it ourselves as PRs to loup, together with loup-postgresql if its lead agrees: please say
if that is the way you want it. Until it lands, loup-duckdb codes against a small adapter (`source/lib/libm`).

## Follow-up posted 2026-12-19 (msg in the ask thread)

Loup main already has `source/runtime/libos/libos_math.loup`: CORE-MATH ports, correctly rounded, on the libOS lane
(libc-free L2.3/L2.4). What A5 still asks for is glibc's bits where glibc is not correctly rounded (exp/log/pow from
ARM optimized-routines; log10/sinh/cosh/tanh fdlibm-derived), the same on the interpreted lane (which uses the host's
glibc), e.g. as a glibc-compatible mode or module next to libos_math.
