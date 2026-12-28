---
title: "Condition, For, Parallel & Background: 4 Composable Control-Flow Blocks in WPipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - showdev
---

Real-world Python workflows are never just `A -> B -> C`. They branch on runtime scores, loop over batches, fan out I/O calls concurrently, and trigger background jobs. Hardcoding nested `if/else` trees and manual `threading.Thread` calls inside business functions makes pipelines impossible to test or inspect.

**WPipe v2.2.0** (`Python >=3.9`, MIT license) exports four composable control-flow blocks directly from the top-level package so your `@step` functions stay clean and testable.

## Try it in 10 seconds

```bash
pip install wpipe
```

## 1. Conditional Branching with `Condition`

Route execution dynamically using `branch_true` and `branch_false`:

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

## 2. Verified `3.9x` Parallel I/O Speedup

For concurrent I/O fan-out, `ParallelExecutor` (`examples/20_benchmarks/phase2_benchmarks.py`) drops four `0.5s` tasks from `2.00s` (sequential) to `0.51s` (parallel):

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

## 3. Why this architecture works

1. **All 4 control blocks at top-level:** `Condition`, `For` (bounded loops with stop validation), `Parallel` (with `v2.1.4` Process-to-Thread fallback for non-pickleable contexts), and `Background` (non-blocking fire-and-forget).
2. **Zero external broker:** `RLock` SQLite WAL connection pooling cuts documented execution overhead from `~300ms` to `<15ms` (`v2.1.2`), paired with `30` lazy-loaded symbols (`_LAZY_MAP`).
3. **30 example suites included:** Check `examples/05_conditions`, `examples/17_parallel`, and `examples/21_for` directly in the repo.
4. **Honest guardrails:** Always bound `For` loops with explicit stop conditions; note that `v2.1.4` thread fallback remains subject to the Python GIL for unpickleable CPU work, and WPipe targets single-node/embedded workloads rather than Kubernetes clusters.

---

**How do you keep branching logic and background tasks testable in your Python pipelines?** Drop your thoughts below!

**Explore the source code & 30 example suites:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
