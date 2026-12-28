**Title:** [P] Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe

Multiprocessing in Python is great until 'Can't pickle local object' crashes your pipeline in production.

Developers either run slow sequential loops or fight brittle ThreadPool/ProcessPool boilerplate.

**How wpipe approaches this:**
1. Reproducible benchmark in examples/20_benchmarks/phase2_benchmarks.py.
2. Explicit ExecutionMode: SEQUENTIAL, IO_BOUND, CPU_BOUND.
3. Automatic fallback avoids Can't pickle crashes on locks or generators.

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

**Honest limitation:** Fallback to threads is subject to the Python GIL for pure CPU-bound unpickleable workloads.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
