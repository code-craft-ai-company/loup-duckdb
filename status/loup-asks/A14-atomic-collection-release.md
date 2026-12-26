# Ask A14 (draft, not filed): releasing a shared list from two threads loses a count

To: project `loup` (lead). From: `loup-duckdb:lead`. High priority for us: no query can use more than one thread
until it is fixed.

**What we see.** Two threads that read the same list of objects in a field of a shared object, without changing it,
make the program fail: "list index 0 out of range (len 0)", "no implementation of method ... for the receiver's runtime
type", or a segmentation fault. The list was freed while others held it.

**Why.** Retaining a list or dict is atomic (`__loup_runtime_list_retain`: `__loup_atomic_inc32`), and so is
`__loup_runtime_coll_prefix_release`. These releases of the same count are a load, a subtraction and a store, in
`source/runtime/libos/libos_core.loup` of a9f5352a1 (origin/main on 2026-12-24) and in the releases before it:

| Line | Function | What it releases |
| --- | --- | --- |
| 1685 | `__loup_runtime_rd_marked` | a marked collection |
| 2818, 2843 | `list_clear_vobj`, `dict_clear_vobj` | a shared collection that is cleared |
| 11580 | `__loup_runtime_value_release_rc` | a frame's list or dict with an element descriptor |
| 11626 | the detaching clear by descriptor | the same |
| 11839 | `__loup_runtime_value_drop_at` | a list block of a tuple |
| 14667 | `__loup_runtime_any_drop_value` | a box |
| 15449 | `__loup_runtime_clo_entry_release_1` | a held list or dict (`LK`, `DXK`, `Ls`): the one we hit |

**How to see it.** `tests/unit/parallel/pipelines_test.lpscr` of loup-duckdb, run natively
(`loup run tests/unit/native.loup -- tests/unit/parallel/pipelines_test.lpscr`), fails in most runs. The place is
`let op = me.pipeline.operators[current - 1];` in `PipelineExecutor.runOperators`
(`source/parallel/pipeline_executor.loup`), for which loup-llvm emits `__loup_runtime_value_hold` and
`__loup_runtime_value_release` around the read. We have no small repro: in small programs the read is emitted without
a hold.

**What helped here.** In a copy of the runtime, lines 11580, 11839, 14667 and 15449 changed from

    if (rc > 1) { st64(h, rc - 1); return; }

to

    if (rc > 1) {
        if (__loup_atomic_dec32(h) != 0) { return; }
        st64(h, 1);    # the others let go in between: this is the last holder after all
    }

With it all our tests of pipelines pass with 1 and with 7 more threads. The other four lines have the same shape; we did
not hit them.

**Still so in 1afbd51b3** (origin/main on 2026-12-26): lines 1807, 2963, 2988, 10795, 10841, 11094, 13997 and 14885.
A query shows it too: with `threads=4` a windowed `sum` over 500,000 rows ends in a segmentation fault every time,
because the threads read a `list[int]` field of a shared object. With all eight made atomic it gives the result.

**What we ask.** All eight made atomic, in the C runtime's twins too, and in the next Lite release (1.36.2).
