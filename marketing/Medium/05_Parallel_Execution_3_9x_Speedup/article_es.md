# Aceleración verificada de 3.9x en I/O + fallback automático Proceso a Hilo en wpipe

## Inmersión Arquitectónica

El multiprocesamiento en Python es genial hasta que 'Can't pickle local object' tumba tu pipeline en producción.

### El Dilema de Ingeniería
Los desarrolladores o ejecutan bucles secuenciales lentos o pelean con código frágil de ThreadPool/ProcessPool.

### Plano de Implementación
ParallelExecutor de wpipe logró 3.9x de aceleración verificada (2.00s -> 0.51s) en 4 tareas I/O de 0.5s e incluye fallback automático Proceso->Hilo (v2.1.4).

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

### Trade-offs y Límites
El fallback a hilos queda sujeto al GIL de Python si la carga es CPU-bound no serializable.

### Conclusiones Clave
1. Benchmark reproducible en examples/20_benchmarks/phase2_benchmarks.py.
2. ExecutionMode explícito: SEQUENTIAL, IO_BOUND, CPU_BOUND.
3. El fallback automático evita errores Can't pickle con locks o generadores.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
