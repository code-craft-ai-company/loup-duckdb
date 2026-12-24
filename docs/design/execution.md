# Running a query (E09.1, E09.12)

From a statement to its rows: `Planner` → `Optimizer` → `PhysicalPlanGenerator.plan` → a result collector above the
plan (`resultCollectorOf`) → `Executor` → `collector.result(context)`. The parts keep upstream's names and work; this
note says where they had to differ.

## Modules

| Upstream | Here |
|---|---|
| `PhysicalOperator`, `CachingPhysicalOperator`, `Pipeline`, `PipelineBuildState`, `MetaPipeline` | `source/execution/physical_operator.loup`: they know each other, and an import cycle is an error in Loup |
| the states of operators | `source/execution/physical_operator_states.loup` |
| `Executor`, as events and tasks see it | `ExecutorBase` in `source/parallel/event.loup` |
| `PhysicalPlanGenerator`, as the functions that plan one operator see it | `PlanGeneratorBase` in `physical_plan/plan_base.loup` |
| `PhysicalPlan`, the arena that owns the operators | none: an operator owns its children |
| `vector<const_reference<PhysicalOperator>>` | lists of operators |

An operator has states of four kinds, which it makes itself: a global and a local one as a source, the same as a sink,
one per thread as an operator between, and a global one of those. The global states are kept by the operator
(`setSinkState`, `setOperatorState`) and by the pipeline (the source), as upstream; local ones by the
`PipelineExecutor`, which is one per task. An operator casts the state it gets to its own class.

Results are the numbers of upstream's enums (`SINK_RESULT_TYPE_...`), never booleans.

## Who holds what

Objects are counted, there is no collector for circles, and there are no weak pointers (`docs/design/ownership.md`).
A running query is full of circles: a pipeline knows its executor, which knows its pipelines; an event knows those that
wait for it; a blocked sink knows the task that it will wake, which knows the sink. So:

- **`Executor.release()` ends every query**, however it went. It interrupts what still runs, destroys the tasks that
  wait to be woken, works on those in the queue until the count of tasks is 0, and lets go of events, pipelines, the
  build state and its queue. Whoever makes an `Executor` calls it in a `finally`.
- **`Task.destroy()` is upstream's `~Task`.** Who drops a task for good calls it: the scheduler after the task ended,
  the executor when it cancels. The second call does nothing. It takes the task off the count of its executor and lets
  go of its `PipelineExecutor`.
- **`InterruptState` holds its task**, where upstream has a `weak_ptr`. A callback for a destroyed task does nothing.
- The states of operators live as long as the plan: the collector's result is read after `release()`.

A new operator that keeps something which points back to a task or a pipeline has to give it up in `finalizeSink`, or
the leak check of its test will show it.

## Threads

`TaskScheduler` keeps one list of tasks per query (`ProducerToken`) under one lock, as upstream's build without
threads does, and one semaphore. Threads serve the queries in turn. The thread that asks for the result works on the
tasks of its own query meanwhile.

- What several threads change is under the lock of the global state, or an `AtomicWord`.
- A source or sink that has to wait returns BLOCKED after it has seen to it that its `InterruptState` will be called:
  `StateWithBlockableTasks.blockTask` under its lock, or an `AsyncResult` whose tasks call it when the last is done. The
  call may come before the thread has put the task aside; `Executor.rescheduleTask` waits for that.
- The interpreter has one thread. The scheduler then starts none, and everything runs in the thread that asks. Tests
  run a small part that way and all of it natively, with 1, 2 and 8 threads.

## Order

`source/execution/order_preservation.loup` decides which collector a plan gets: any order, one thread, or batches. In a
plan with batches the source numbers its chunks (`partitionData`), and the sinks put them in order.

Pipelines that wait for the same one (two readers of a CTE below a `UNION ALL` into another CTE) start in the order in
which their events were tied to it. Upstream takes that from a hash table of addresses, so even its rows come in
another order from run to run there; ours start with the first one.

## Not here

- `VerifyPipelines`, `VerifyScheduledEvents` and the random blocking of `DUCKDB_DEBUG_ASYNC_SINK_SOURCE` are for debug
  builds. `tests/harness/test_operators.loup` has operators that block, repeat, fail and keep rows back instead.
- The pipeline executor that upstream makes for the root pipeline and does not use.
- `ParallelDestroyTask`: what holds many objects lets go of them itself.
