### Tweet 1/3
Python multiprocessing feels clean until PicklingError: Can't pickle local object crashes your pipeline in production.

wpipe (v2.2.0, MIT) pairs ParallelExecutor with automatic Pipeline pickle-fallback. 🧵

### Tweet 2/3
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(d):
    time.sleep(0.5)
    return {"ok": True}

ex = ParallelExecutor(max_workers=4)
ex.add_step("t", io_task, mode=ExecutionMode.IO_BOUND)
ex.execute({})

3.9x I/O speedup (2.00s -> 0.51s).

### Tweet 3/3
Pipeline._execute_parallel falls back to ThreadPoolExecutor on unpicklable objects (CPU fallback steps still share the Python GIL).

pip install wpipe

How do you avoid PicklingError crashes?
https://github.com/wisrovi/wpipe

#Python #Concurrency #WisroviSuite
