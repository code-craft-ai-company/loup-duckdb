# Numbers as text, and text as numbers (E32.1)

Upstream has two vendored libraries for this: fmt 6.1.2, which DuckDB changed (hugeints, thousands separators), and
fast_float, which it also changed (a strict mode, the decimal separator). What they write and accept is visible
everywhere, down to CSV files and error messages, so `source/lib/fmt` and `source/lib/fast_float` are ports of the
algorithms, not other algorithms with the same purpose.

| What | Module | Who uses it |
| --- | --- | --- |
| Shortest digits; a number of digits or decimals up to 17 | `lib/fmt/grisu.loup` | `double_text`, `writer` |
| Exact digits, for all that Grisu gives up on | `lib/fmt/exact_digits.loup` | the same |
| `"{}"` of a DOUBLE or FLOAT, `"%.Nf"` | `common/types/double_text.loup` | casts, WKT |
| One argument with its width, precision, sign, type … | `lib/fmt/writer.loup` | the two engines |
| printf | `lib/fmt/printf.loup` (`sprintf`, `writePrintf`) | messages, `printf()`, the YAML renderer |
| Braces | `lib/fmt/format.loup` (`formatBraces`, `writeBraces`) | `format()` |
| Messages of errors | `common/format.loup` (`formatMessage`) | everything (E02.11) |
| Integers, DECIMALs, dates to text | `common/types/cast_helpers.loup` | casts, `strftime` |
| Text to DOUBLE and FLOAT | `lib/fast_float/from_chars.loup` | casts, CSV, WKT, CRS |

- **Shortest is not always shortest.** For a FLOAT fmt prints 50331648 where 50331650 would do. Loup's own
  `float.to_string()` has the shortest digits, so it is used only where Grisu3 gave up and fmt falls back to an exact
  algorithm that finds the same digits.
- **Up to 17 digits** of precision fmt uses Grisu too, also where the number has more digits before the point: those
  behind the first 17 or so are then not the number's. They are kept, since the reference prints them.
- **snprintf** is what fmt calls for a precision above 17, where Grisu gave up, and for `%a`. `exact_digits` computes
  the number as an integer times a power of ten, without a limit, and rounds a tie to the even digit as glibc does;
  `%a` is made from the bits.
- **Kept oddities:** `%#.0f` has two points when Grisu gave up; for `%.0g` of such a number the precision is forgotten;
  the flags' separators make `%x` decimal; `{:.2}` of an integer is an error while `%.2d` pads with zeros; width and
  precision of texts count code points, not columns.
- **Arguments** are `FormatArg` objects of the types that DuckDB passes: BOOLEAN, 64 and 128 bits with and without a
  sign, DOUBLE and VARCHAR. Pointers and `long double` do not exist.
- **Errors** are InvalidInputException with fmt's texts.

`tests/unit/numfmt/formats.tsv` has random formats with their arguments and what the reference's fmt makes of them, and
`tests/unit/types/real_text.tsv` the texts of doubles and floats. The large runs are repeated by hand when one of these
modules changes: 200,000 formats and 400,000 texts had no differences.
