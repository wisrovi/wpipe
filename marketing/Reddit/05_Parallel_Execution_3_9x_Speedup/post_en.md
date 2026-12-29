**Title:** [P] 3.9x I/O speedup with ParallelExecutor and automatic pickle-fallback in Python pipelines (wpipe v2.2.0, MIT)

Multiprocessing in Python feels clean until `PicklingError: Can't pickle local object` crashes your pipeline in production.

Developers either drop back to slow sequential loops or maintain brittle `ThreadPoolExecutor` / `ProcessPoolExecutor` wrappers across services.

In `wpipe` (`v2.2.0`, MIT; fallback introduced in `v2.1.4`), we split explicit concurrency scheduling from defensive pickling fallback:

**Three architectural details:**
1. **`ParallelExecutor` (`wpipe.parallel`):** Provides explicit `ExecutionMode` strategies (`SEQUENTIAL`, `IO_BOUND`, `CPU_BOUND`), achieving a verified **3.9x I/O speedup (`2.00s -> 0.51s`)** on four `0.5s` tasks in `examples/20_benchmarks/phase2_benchmarks.py`.
2. **`Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** When orchestrating a `Parallel` block inside a `Pipeline`, it tests step picklability via `pickle.dumps` and automatically falls back to `ThreadPoolExecutor` so closures, locks, or generators don't crash the run.
3. **Self-contained setup (`pip install wpipe`):**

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
```

**Honest limitations:**
- Thread fallback prevents `PicklingError` crashes on single-node runs, but CPU-bound fallback steps remain subject to the Python GIL (keep `CPU_BOUND` functions picklable at module level for multi-core execution).
- Single-host concurrency only; not a distributed cluster scheduler like Celery or Ray.

How are you guarding against unpicklable closures or locks in Python parallel pipelines?

Repo (MIT): https://github.com/wisrovi/wpipe
