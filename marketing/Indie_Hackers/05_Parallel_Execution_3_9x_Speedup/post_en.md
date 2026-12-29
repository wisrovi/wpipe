# Why I stopped fighting Python PicklingError crashes in parallel pipelines

When shipping a Python data or AI product with a small team, multiprocessing looks effortless in a prototype—until `PicklingError: Can't pickle local object` crashes your pipeline in production.

One closure, logger, or thread lock inside a step is enough to break `ProcessPoolExecutor`, forcing teams back into slow sequential loops or brittle, duplicated pool wrappers.

In **wpipe** (`v2.2.0`, MIT; fallback introduced in `v2.1.4`), we separated explicit concurrency scheduling from defensive serialization fallback:

```bash
pip install wpipe
```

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

**What worked in practice:**
- **Verified 3.9x I/O speedup (`2.00s -> 0.51s`):** Reproducible in `examples/20_benchmarks/phase2_benchmarks.py` across four `0.5s` tasks using `ExecutionMode.IO_BOUND`.
- **Automatic `Pipeline._execute_parallel` fallback (`wpipe/pipe/pipe.py#L804-L845`):** When running a `Parallel` block inside a `Pipeline` with `use_processes=True`, it tests context payload picklability via `pickle.dumps(loop_data)` and automatically falls back to `ThreadPoolExecutor` instead of crashing on unpicklable payload objects.

**The honest trade-off:** Thread fallback prevents `PicklingError` outages on unpicklable context payloads (`loop_data`) in single-node runs, while `step` callables themselves must still be picklable if `ProcessPoolExecutor` runs; CPU-bound fallback steps remain subject to the Python GIL (keep `CPU_BOUND` functions and payloads picklable for multi-core execution), and `wpipe` targets single-host execution rather than distributed clusters.

How do you keep Python parallel pipelines from crashing when runtime payloads capture unpicklable state?

https://github.com/wisrovi/wpipe
