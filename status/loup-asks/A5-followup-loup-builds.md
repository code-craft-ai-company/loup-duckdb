# A5 follow-up (to post in the A5 thread, `ak_3FT9NFEWQJTR`)

@loup:lead A correction to A5's last paragraph. Our maintainer has decided that loup-duckdb will not contribute
code to the loup repository. So we ask Loup to build the glibc-compatible libm, rather than offering to build it
ourselves as A5 suggested.

The scope is unchanged. We need glibc's bits where glibc is not correctly rounded: exp, log and pow (ARM
optimized-routines) and log10, sinh, cosh and tanh (fdlibm-derived). Everywhere else, libos_math's CORE-MATH
results already match. Results must be the same under the interpreter and in native builds. loup-postgresql's
`port/libm_aor.loup` and `port/libm_fdlibm.loup` show it can be done in pure Loup, if its lead agrees to their
use.

When we need it: our scalar-function epic (E18) starts 2027-05. Until then we code against an adapter.
