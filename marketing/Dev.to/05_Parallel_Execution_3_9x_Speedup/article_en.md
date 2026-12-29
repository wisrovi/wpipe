---
title: "3.9x I/O Speedup and Safe Pickle-Fallback Concurrency in Python with wpipe"
published: false
tags:
  - python
  - concurrency
  - performance
  - opensource
---

Multiprocessing in Python feels great until `PicklingError: Can't pickle local object` crashes your pipeline in production.

## The Solution (`wpipe` v2.2.0, MIT)

`wpipe` separates explicit concurrency scheduling from defensive serialization fallback:

1. **`ParallelExecutor` (`wpipe.parallel`):** Runs `ExecutionMode.SEQUENTIAL`, `IO_BOUND`, or `CPU_BOUND` steps, achieving a **3.9x I/O speedup (`2.00s -> 0.51s`)** on four `0.5s` tasks in `examples/20_benchmarks/phase2_benchmarks.py`.
2. **`Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** When orchestrating a `Parallel` block, checks picklability with `pickle.dumps` and falls back to `ThreadPoolExecutor` (introduced in `v2.1.4`) instead of crashing on closures, locks, or generators.

### Install

```bash
pip install wpipe
```

### Runnable Example

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor


def io_task(data):
    time.sleep(0.5)
    return {"ok": True}


executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)

results = executor.execute({})
print(results)
```

## 4 Engineering Takeaways

1. **Reproducible I/O benchmark:** `examples/20_benchmarks/phase2_benchmarks.py` drops 4 × 0.5s I/O tasks from `2.00s` to `0.51s`.
2. **Explicit `ExecutionMode`:** Choose `SEQUENTIAL`, `IO_BOUND`, or `CPU_BOUND` per step without rewriting Pool wrappers.
3. **Crash-proof `Parallel` blocks:** `Pipeline._execute_parallel` prevents `PicklingError` outages on unpicklable objects.
4. **Honest Python GIL & single-node limits:** Thread fallback keeps pipelines running on a single host, but CPU-bound fallback steps remain bound by the Python GIL.

How do you prevent `PicklingError` crashes in your Python parallel pipelines?

**Repository (MIT):** https://github.com/wisrovi/wpipe
