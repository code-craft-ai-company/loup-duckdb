# Ask A32 (draft, not filed): a list that is given away is copied

To: project `loup` (lead). From: `loup-duckdb:lead`. Seen with main fba382eee, native, `--runtime libos`.

**What happens.** A list that a caller has built and hands to an object that keeps it is copied, and the caller's one is
freed. `takes` says that the caller is done with it, and the checker refuses a later use, but the code is the same:

    class Copies { pub let items: list[Item]; pub func constructor(items: list[Item]) { this.items = items; } }
    class Moves { pub let items: list[Item]; pub func constructor(takes items: list[Item]) { this.items = items; } }

Instructions for one round that makes a list of four objects and hands it over (x86-64, counted by callgrind):

| Form | Instructions |
| --- | --- |
| only the list: `let l = made(i);` | 1,903 |
| `let l = made(i); Copies(l)` | 3,870 |
| `let l = made(i); Moves(takes: l)` | 3,872 |
| `Moves(takes: made(i))` | 3,883 |
| the same through a base class, `super(takes: items)` | 3,855 |

`this.field = f();` does move, without `takes`. `let x = f(); this.field = x;` copies.

**What it costs.** A small statement of our engine (`select count(*), sum(i) from t where s > '5'`) makes about 3.2 million
instructions. It copies 360 lists, for about 200,000 of them, and frees as many; nearly all are lists of a plan's or a
parsed statement's children that the maker never looks at again. Short lists are the worst: an empty one costs 520
instructions to make and free (an object of two numbers 170, an empty dict 910).

**What we ask.**

1. That storing a `takes` parameter in a field (or in a list, an Option, an enum) moves it, when nothing reads the
   parameter afterwards.
2. That `let x = f(); this.field = x;` moves too, when `x` is not read afterwards.
3. That an empty list needs no memory of its own before something is put in, and that a short one needs one piece of
   memory. `__loup_runtime_list_new` asks for two, a header of 64 bytes and room for four elements, whatever the length:
   268 instructions, and about 290 to give both back. The same statement makes 1,206 lists in all, 840 of them not
   copies, so lists alone are about 670,000 of its 3.0 million instructions, 22%. Only 26 times does one of them grow
   past its first room. With the room for four elements behind the header (one piece of 96 bytes until it grows), or no
   room before the first `push`, half of that would go, for every Loup program.

**What we do until then.** Long lists are kept in objects (`RawNumbers`, or a class with the list as its field), and
objects are shared instead of copied where they never change.
