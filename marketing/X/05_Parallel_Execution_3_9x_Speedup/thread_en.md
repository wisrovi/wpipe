🧵 1/3 Verified 3.9x I/O speedup + automatic Process-to-Thread fallback in wpipe

Multiprocessing in Python is great until 'Can't pickle local object' crashes your pipeline in production.

---
2/3 wpipe's ParallelExecutor achieved a verified 3.9x speedup (2.00s -> 0.51s) on 4x 0.5s I/O tasks and includes automatic Process-to-Thread fallback (v2.1.4).

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

---
3/3 MIT Open Source · 3.9x verified speedup (2.00s -> 0.51s)
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #Concurrency #Performance #Parallelism #WisroviSuite
