---
title: "Aceleración 3.9x en I/O y Concurrencia Segura con Fallback de Pickle en Python usando wpipe"
published: false
tags:
  - python
  - concurrency
  - spanish
  - opensource
---

El multiprocesamiento en Python funciona muy bien hasta que `PicklingError: Can't pickle local object` tumba tu pipeline en producción.

## La solución (`wpipe` v2.2.0, MIT)

`wpipe` separa la planificación explícita de concurrencia del fallback defensivo de serialización:

1. **`ParallelExecutor` (`wpipe.parallel`):** Ejecuta pasos con `ExecutionMode.SEQUENTIAL`, `IO_BOUND` o `CPU_BOUND`, logrando una **aceleración verificada de 3.9x en I/O (`2.00s -> 0.51s`)** sobre cuatro tareas de `0.5s` en `examples/20_benchmarks/phase2_benchmarks.py`.
2. **`Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** Al orquestar un bloque `Parallel`, verifica si los pasos son serializables con `pickle.dumps` y aplica fallback automático a `ThreadPoolExecutor` (introducido en `v2.1.4`) en lugar de fallar ante closures, locks o generadores.

### Instalación

```bash
pip install wpipe
```

### Ejemplo ejecutable

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor


def io_task(data):
    time.sleep(0.5)
    return {"ok": True}


executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)

results = executor.execute({})
print(results)
```

## 4 puntos clave de ingeniería

1. **Benchmark I/O reproducible:** `examples/20_benchmarks/phase2_benchmarks.py` reduce 4 tareas I/O de 0.5s de `2.00s` a `0.51s`.
2. **`ExecutionMode` explícito:** Elige `SEQUENTIAL`, `IO_BOUND` o `CPU_BOUND` por paso sin reescribir wrappers de Pool.
3. **Bloques `Parallel` resilientes:** `Pipeline._execute_parallel` evita caídas por `PicklingError` con objetos no serializables.
4. **Límites honestos (GIL y un solo nodo):** El fallback a hilos mantiene vivo el pipeline en un solo host, pero los pasos CPU-bound en fallback siguen sujetos al GIL de Python.

¿Cómo evitas caídas por `PicklingError` en tus pipelines paralelos en Python?

**Repositorio (MIT):** https://github.com/wisrovi/wpipe
