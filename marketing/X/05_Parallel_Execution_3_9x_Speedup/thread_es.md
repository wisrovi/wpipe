### Tweet 1/3
El multiprocesamiento en Python va genial hasta que PicklingError: Can't pickle local object tumba tu pipeline en producción.

wpipe (v2.2.0, MIT) une ParallelExecutor con fallback automático en Pipeline. 🧵

### Tweet 2/3
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(d):
    time.sleep(0.5)
    return {"ok": True}

ex = ParallelExecutor(max_workers=4)
ex.add_step("t", io_task, mode=ExecutionMode.IO_BOUND)
ex.execute({})

3.9x en I/O (2.00s -> 0.51s).

### Tweet 3/3
Pipeline._execute_parallel hace fallback a ThreadPoolExecutor con objetos no picklables (los pasos CPU en fallback comparten el GIL).

pip install wpipe

¿Cómo evitas caídas por PicklingError?
https://github.com/wisrovi/wpipe

#Python #Concurrency #WisroviSuite
