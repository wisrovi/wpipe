---
title: "Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe"
published: false
tags:
  - python
  - concurrency
  - benchmark
  - performance
---

# Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe

Multiprocessing in Python is great until 'Can't pickle local object' crashes your pipeline in production.

```bash
pip install wpipe
```

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

### Why this matters
- Reproducible benchmark in examples/20_benchmarks/phase2_benchmarks.py.
- Explicit ExecutionMode: SEQUENTIAL, IO_BOUND, CPU_BOUND.
- Automatic fallback avoids Can't pickle crashes on locks or generators.
- Verified metric: `3.9x verified speedup (2.00s -> 0.51s)`

Repository: https://github.com/wisrovi/wpipe
