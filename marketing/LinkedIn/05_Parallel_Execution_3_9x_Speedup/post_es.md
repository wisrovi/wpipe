Aceleración verificada de 3.9x en I/O en Python sin boilerplate frágil de Pools

El multiprocesamiento en Python funciona bien hasta que "Can't pickle local object" tumba tu pipeline en producción.

Muchos equipos terminan en bucles secuenciales lentos o manteniendo wrappers frágiles de ThreadPool y ProcessPool. En wpipe (v2.1.4 / v2.2.0, MIT), ParallelExecutor logró una aceleración verificada de 3.9x en I/O (2.00s -> 0.51s) sobre cuatro tareas de 0.5s en examples/20_benchmarks/phase2_benchmarks.py mediante estrategias explícitas ExecutionMode (SEQUENTIAL, IO_BOUND, CPU_BOUND).

Al orquestar pipelines completos, el bloque Parallel en Pipeline._execute_parallel añade un fallback automático pickle.dumps -> ThreadPoolExecutor para que los locks o generadores no picklables sigan ejecutándose sin romper el flujo.

Instala y prueba:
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

Trade-off honesto: el fallback a ThreadPoolExecutor evita caídas por pickle en un solo nodo, pero los pasos CPU-bound en fallback siguen sujetos al GIL de Python.

¿Cómo manejas objetos no picklables en tus pipelines paralelos en Python?

https://github.com/wisrovi/wpipe

#Python #Concurrency #OpenSource #DataEngineering #WisroviSuite
