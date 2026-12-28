# Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe

## Architectural Deep Dive

Multiprocessing in Python is great until 'Can't pickle local object' crashes your pipeline in production.

### The Engineering Dilemma
Developers either run slow sequential loops or fight brittle ThreadPool/ProcessPool boilerplate.

### Implementation Blueprint
wpipe's ParallelExecutor achieved a verified 3.9x speedup (2.00s -> 0.51s) on 4x 0.5s I/O tasks and includes automatic Process-to-Thread fallback (v2.1.4).

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

### Trade-offs & Limits
Fallback to threads is subject to the Python GIL for pure CPU-bound unpickleable workloads.

### Key Takeaways
1. Reproducible benchmark in examples/20_benchmarks/phase2_benchmarks.py.
2. Explicit ExecutionMode: SEQUENTIAL, IO_BOUND, CPU_BOUND.
3. Automatic fallback avoids Can't pickle crashes on locks or generators.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
