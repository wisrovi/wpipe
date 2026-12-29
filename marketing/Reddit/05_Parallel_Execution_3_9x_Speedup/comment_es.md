Versión en español para la comunidad hispanohablante (autor: Wisrovi / u/wisrovirodriguez):

El multiprocesamiento en Python funciona bien hasta que `PicklingError: Can't pickle local object` tumba tu pipeline en producción.

Muchos desarrolladores terminan volviendo a bucles secuenciales lentos o manteniendo wrappers frágiles de `ThreadPoolExecutor` / `ProcessPoolExecutor` en cada servicio.

En `wpipe` (`v2.2.0`, licencia MIT; fallback introducido en `v2.1.4`), separamos la planificación explícita de concurrencia del fallback defensivo de serialización:

**Tres detalles arquitectónicos clave:**
1. **`ParallelExecutor` (`wpipe.parallel`):** Ofrece estrategias explícitas `ExecutionMode` (`SEQUENTIAL`, `IO_BOUND`, `CPU_BOUND`), logrando una **aceleración verificada de 3.9x en I/O (`2.00s -> 0.51s`)** sobre cuatro tareas de `0.5s` en `examples/20_benchmarks/phase2_benchmarks.py`.
2. **`Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** Al orquestar un bloque `Parallel` dentro de un `Pipeline`, verifica la serializabilidad con `pickle.dumps` y aplica fallback automático a `ThreadPoolExecutor` para que closures, locks o generadores no detengan la ejecución.
3. **Prueba autocontenida (`pip install wpipe`):**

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
```

**Limitaciones honestas:**
- El fallback a hilos evita caídas por `PicklingError` en un solo nodo, pero los pasos CPU-bound en fallback siguen sujetos al GIL de Python (mantén las funciones `CPU_BOUND` picklables a nivel de módulo para ejecución multinúcleo).
- Concurrencia en un solo host; no es un planificador distribuido en clúster como Celery o Ray.

¿Cómo proteges tus pipelines paralelos en Python frente a closures o locks no picklables?

Repo (MIT): https://github.com/wisrovi/wpipe
