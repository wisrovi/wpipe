# Condition, For, Parallel & Background: 4 Composable Control-Flow Blocks Inside WPipe

## Architectural Deep Dive: Separating Workflow Topology from Business Logic

Real-world Python workflows are never just `A -> B -> C`. They branch on runtime scores, loop over batches, fan out I/O calls concurrently, and trigger fire-and-forget background notifications. When developers hardcode nested `if/else` trees, `while` loops, and ad-hoc `threading.Thread` calls inside business functions, pipelines quickly become impossible to test, trace, or reuse.

---

### 1. The Engineering Dilemma: Spaghetti Logic vs. Heavy DAG YAML
Mixing control flow inside business steps couples *what* a step computes with *when* it should run. On the other hand, migrating to external YAML/DSL orchestrators or Airflow/Celery clusters introduces deployment overhead when your workflow lives inside a single microservice or edge worker.

```text
[Ad-hoc if/else + threads] -> Untestable business steps, hidden concurrency
[External DAG / Cluster]   -> Clean topology, but requires Redis/Postgres/UI
[WPipe v2.2.0 Blocks]      -> Pure Python Condition/For/Parallel/Background
```

---

### 2. The 4 Composable Control-Flow Primitives
In `wpipe v2.2.0` (`Python >=3.9`, MIT license), four declarative control-flow blocks are exported directly from the top-level package (`wpipe/__init__.py`) and implemented in `wpipe/pipe/components/logic_blocks.py`:

1. **`Condition(expression, branch_true, branch_false)`:** Evaluates a Python expression string against the pipeline context dictionary and routes execution to `branch_true` or `branch_false` steps.
2. **`For`:** Executes bounded loop iterations with explicit stop validation, keeping iteration logic separate from step implementations.
3. **`Parallel` & `ParallelExecutor`:** Runs steps concurrently (`ExecutionMode.IO_BOUND` or `CPU_BOUND`), with an automatic Process-to-Thread fallback in `v2.1.4` when context objects (such as locks or generators) are not pickleable.
4. **`Background`:** Launches fire-and-forget tasks without blocking the main pipeline execution path.

All four blocks integrate with WPipe's `RLock` SQLite WAL connection pool (`~300ms` down to `<15ms` overhead in `v2.1.2`) and `30` lazy-loaded symbols (`_LAZY_MAP`).

---

### 3. Implementation Blueprint: Branching & Verified `3.9x` Parallelism
Here is a verified runnable pipeline using `Condition` with `branch_true` and `branch_false`:

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"decision": "approved"}

@step(name="reject")
def reject(ctx):
    return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
print(res)
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}
```

For concurrent I/O fan-out, `ParallelExecutor` (`examples/20_benchmarks/phase2_benchmarks.py`) achieved a verified **3.9x speedup** (`2.00s` sequential vs. `0.51s` parallel across four `0.5s` tasks):

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(ctx):
    time.sleep(0.5)
    return {}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

---

### 4. Trade-Offs & Operational Guardrails
- **Bounded `For` Loops:** Always pair `For` blocks with explicit stop conditions to prevent runaway iterations in production.
- **Process-to-Thread Fallback & the GIL:** While `v2.1.4` prevents `Can't pickle` crashes by falling back to threads, unpickleable CPU-bound workloads remain subject to the Python GIL.
- **Single-Node / Embedded Scope:** WPipe is designed for single-node, microservice, and edge orchestration—not multi-cluster Kubernetes scheduling—and `PRAGMA synchronous=OFF` trades power-loss disk sync for `<15ms` tracking speed.

---

### 5. Key Takeaways
1. **Testable Steps:** Keep `@step` functions pure and side-effect focused while `Condition`, `For`, `Parallel`, and `Background` own the flow topology.
2. **Zero External Broker:** Install in one command (`pip install wpipe`) with local SQLite WAL persistence.
3. **30 Example Suites Included:** Explore `examples/05_conditions`, `examples/17_parallel`, and `examples/21_for` directly in the repository.

---

**How do you keep branching logic and background tasks testable in your Python pipelines?** Share your approach in the responses below.

**Try WPipe in 10 seconds (`pip install wpipe`) and explore the source code:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) *(Author: [wisrovi.dev](https://wisrovi.dev))*
