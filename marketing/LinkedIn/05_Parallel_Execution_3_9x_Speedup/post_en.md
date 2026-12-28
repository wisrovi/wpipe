# Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe

Multiprocessing in Python is great until 'Can't pickle local object' crashes your pipeline in production.

Developers either run slow sequential loops or fight brittle ThreadPool/ProcessPool boilerplate. wpipe's ParallelExecutor achieved a verified 3.9x speedup (2.00s -> 0.51s) on 4x 0.5s I/O tasks and includes automatic Process-to-Thread fallback (v2.1.4).

Key verified capabilities (Dia 05):
- Reproducible benchmark in examples/20_benchmarks/phase2_benchmarks.py.
- Explicit ExecutionMode: SEQUENTIAL, IO_BOUND, CPU_BOUND.
- Automatic fallback avoids Can't pickle crashes on locks or generators.

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Concurrency #Performance #Parallelism #WisroviSuite
