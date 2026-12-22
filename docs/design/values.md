# Values in memory (E03.2)

A value in a vector, a row, a hash table or a block has upstream's bytes: little-endian, in raw memory named by an
address (memory.md). Blocks and WAL need these bytes anyway (D4), and nothing is converted between a vector and a file.

| Physical type | Bytes | Read, write | In Loup |
| --- | --- | --- | --- |
| BOOL, UINT8 | 1 | `load8`, `store8` | `int` |
| INT8, INT16, INT32 | 1, 2, 4 | `loadSigned8/16/32`, `store8/16/32` | `int`, with its sign |
| UINT16, UINT32 | 2, 4 | `load16/32`, `store16/32` | `int` |
| INT64, UINT64 | 8 | `load64`, `store64` | `int`; a UINT64 from 2^63 on is negative |
| INT128, UINT128 | 16 | lower half, then upper half | two `int`; `Hugeint` outside loops |
| FLOAT | 4 | `floatOfBits(load32(a))`, `store32(a, floatBits(v))` | `float` |
| DOUBLE | 8 | `loadDouble`, `storeDouble` | `float` |
| INTERVAL | 16 | months (32), days (32), microseconds (64) | three `int`; `Interval` outside loops |
| VARCHAR (also BLOB, BIT, BIGNUM, GEOMETRY) | 16 | `common.types.string_type` | the address of the 16 bytes |
| LIST | 16 | offset (64), length (64) | two `int` |
| STRUCT, ARRAY | 0 | their children | |

DATE is an INT32, TIME, TIME WITH TIME ZONE and all timestamps are an INT64, UUID is an INT128 with its top bit turned
around, DECIMAL is an INT16, INT32, INT64 or INT128 by its width, ENUM a UINT8, UINT16 or UINT32.

- **Unaligned** addresses are allowed: rows (E04) and compressed segments (E14) have them, and x86-64 and ARM64 take
  them. The interpreter's emulated memory does too.
- **Unsigned 64 bits.** Order comes from `unsignedLess`, quotients from `unsignedDivide`, text from `uint64ToString`
  (`common.numeric`). Sums, differences and products have the same bits as signed ones.
- **Overflow.** Loup's `+ - *` on `int` throw when 64 bits do not hold the result. That is not upstream's error, so a
  kernel never relies on it: arithmetic of narrower types is done in 64 bits and compared with the type's range; that of
  64 bits tests first; hashes and the like use `addWrap`, `subWrap`, `mulWrap`.
- **FLOAT** is computed as a DOUBLE and rounded by `floatBits` when it is stored. For one `+ - * /` or a square root
  that gives what 32-bit arithmetic gives, since 53 bits are more than 2 * 24 + 1. A chain of operations has to be
  rounded after each, where upstream has a `float` variable.
- **Strings.** The 16 bytes of a `string_t` are length, first four bytes and address, or up to 12 bytes of text.
  Comparing two begins with their first eight bytes, which needs neither address. The text belongs to a `StringHeap`,
  a block or a row that outlives them. A Loup `string` is made only for what leaves the engine or goes to a function
  that has nothing else (error messages, catalog names, the bigger string functions).
- **No objects per value.** A struct lives on the heap natively (50 ns to make), so loops keep the halves of a HUGEINT
  and the parts of an INTERVAL in `int` variables. `Hugeint`, `Interval` and `Value` are for constants, statistics and
  everything done once per vector or less.

What a loop costs is in templates.md: 0.5 ns per row for a typed loop over 2,048 numbers with moving addresses, 1.8 ns
through `load64` and `store64`; g++ -O2 takes 0.35 ns for the same.
