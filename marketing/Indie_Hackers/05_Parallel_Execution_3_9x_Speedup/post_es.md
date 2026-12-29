# Por qué dejé de pelear con errores PicklingError en pipelines paralelos de Python

Cuando desarrollas un producto de datos o IA en Python con un equipo pequeño, el multiprocessing parece sencillo en un prototipo—hasta que `PicklingError: Can't pickle local object` tumba tu pipeline en producción.

Una sola closure, un logger o un lock en el payload de contexto basta para romper `ProcessPoolExecutor`, obligando al equipo a volver a bucles secuenciales lentos o a mantener wrappers frágiles de pools.

En **wpipe** (`v2.2.0`, MIT; fallback introducido en `v2.1.4`), separamos la planificación explícita de concurrencia del fallback defensivo de serialización:

```bash
pip install wpipe
```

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

**Lo que funcionó en producción:**
- **Aceleración I/O verificada de 3.9x (`2.00s -> 0.51s`):** Reproducible en `examples/20_benchmarks/phase2_benchmarks.py` sobre cuatro tareas de `0.5s` usando `ExecutionMode.IO_BOUND`.
- **Fallback automático en `Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** Al ejecutar un bloque `Parallel` dentro de un `Pipeline` con `use_processes=True`, comprueba la serializabilidad del payload de contexto mediante `pickle.dumps(loop_data)` y cae automáticamente a `ThreadPoolExecutor` si algún objeto del payload no es picklable.

**El trade-off honesto:** El fallback a hilos evita caídas por `PicklingError` en payloads (`loop_data`) en ejecuciones de un solo nodo, aunque los callables `step` deben seguir siendo picklables si corre `ProcessPoolExecutor` y las tareas CPU en fallback siguen sujetas al GIL de Python (mantén picklables funciones y payloads `CPU_BOUND` para usar múltiples núcleos). Además, `wpipe` está pensado para ejecución en un solo host, no en clusters distribuidos.

¿Cómo evitáis que vuestros pipelines paralelos en Python caigan cuando los payloads en runtime capturan estado no serializable?

https://github.com/wisrovi/wpipe
