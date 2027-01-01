# Ask A29 (draft, not filed): `dict.remove` costs as much as the dictionary is long

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main 329815496, native, `--runtime libos`.

**What happens.** Taking one key out of a `dict[int, int]` and putting it back, 1,000 times, counted with callgrind:

| entries | instructions for each time |
|---|---|
| 1,000 | 89,000 |
| 4,000 | 290,000 |

`__loup_runtime_dict_remove_int` and `__loup_runtime_dict_idx_remove` go through all entries, about 75 instructions each.
A loop that empties a dictionary one key at a time therefore takes time with the square of its length.

**What we do until then.** `source/common/int_places.loup` writes -1 in the place of an entry that goes, and makes the
dictionary anew once most entries are such ones: about 1,300 instructions for the same, whatever the length.

**What we ask.** That `remove` marks the entry as gone, in the index and in the ordered entries, and that the dictionary
packs itself when it grows, or when more than half of its entries are gone. The order of the keys stays what it is.
