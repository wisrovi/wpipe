Verified 3.9x I/O speedup in Python without brittle Pool boilerplate

Multiprocessing in Python feels clean until "Can't pickle local object" crashes your pipeline in production.

Teams either fall back to slow sequential loops or maintain fragile ThreadPool and ProcessPool wrappers. In wpipe (v2.1.4, MIT), ParallelExecutor achieved a verified 3.9x I/O speedup (2.00s -> 0.51s) on four 0.5s tasks in examples/20_benchmarks/phase2_benchmarks.py using explicit ExecutionMode strategies (SEQUENTIAL, IO_BOUND, CPU_BOUND).

When orchestrating full pipelines, the Parallel block in Pipeline._execute_parallel adds automatic pickle.dumps -> ThreadPoolExecutor fallback so non-picklable locks or generators keep running instead of crashing.

Install & run:
pip install wpipe

import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(data):
    time.sleep(0.5)
    return {"ok": True}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})

Honest trade-off: ThreadPoolExecutor fallback prevents pickle crashes on single-node pipelines, but CPU-bound fallback steps remain subject to the Python GIL.

How do you handle unpicklable objects in your Python parallel pipelines?

https://github.com/wisrovi/wpipe

#Python #Concurrency #OpenSource #DataEngineering #WisroviSuite
