# Aceleración verificada de 3.9x en I/O + fallback automático Proceso a Hilo en wpipe

El multiprocesamiento en Python es genial hasta que 'Can't pickle local object' tumba tu pipeline en producción.

Los desarrolladores o ejecutan bucles secuenciales lentos o pelean con código frágil de ThreadPool/ProcessPool. ParallelExecutor de wpipe logró 3.9x de aceleración verificada (2.00s -> 0.51s) en 4 tareas I/O de 0.5s e incluye fallback automático Proceso->Hilo (v2.1.4).

Capacidades verificadas (Día 05):
- Benchmark reproducible en examples/20_benchmarks/phase2_benchmarks.py.
- ExecutionMode explícito: SEQUENTIAL, IO_BOUND, CPU_BOUND.
- El fallback automático evita errores Can't pickle con locks o generadores.

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Concurrency #Performance #Parallelism #WisroviSuite
