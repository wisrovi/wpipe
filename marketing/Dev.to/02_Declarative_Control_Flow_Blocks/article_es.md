---
title: "Condition, For, Parallel y Background: 4 bloques componibles de flujo en WPipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - spanish
---

Los flujos reales en Python nunca son solo `A -> B -> C`. Se ramifican según métricas en tiempo de ejecución, iteran sobre lotes, paralelizan llamadas I/O y lanzan tareas en segundo plano. Mezclar árboles `if/else` anidados y llamadas manuales a `threading.Thread` dentro de funciones de negocio vuelve los pipelines imposibles de testear o inspeccionar.

**WPipe v2.2.0** (`Python >=3.9`, licencia MIT) exporta cuatro bloques componibles de control de flujo directamente desde el paquete principal para que tus funciones `@step` sigan siendo limpias y testeables.

## Pruébalo en 10 segundos

```bash
pip install wpipe
```

## 1. Ramificación condicional con `Condition`

Enruta la ejecución dinámicamente mediante `branch_true` y `branch_false`:

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"decision": "approved"}

@step(name="reject")
def reject(ctx):
    return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
print(res)
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}
```

## 2. Aceleración paralela I/O verificada de `3.9x`

Para paralelismo I/O-bound, `ParallelExecutor` (`examples/20_benchmarks/phase2_benchmarks.py`) baja cuatro tareas de `0.5s` de `2.00s` (secuencial) a `0.51s` (paralelo):

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(ctx):
    time.sleep(0.5)
    return {}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

## 3. Por qué funciona esta arquitectura

1. **Los 4 bloques en el paquete principal:** `Condition`, `For` (bucles acotados con validación de parada), `Parallel` (con fallback Proceso a Hilo en `v2.1.4` para contextos no serializables) y `Background` (tareas *fire-and-forget* no bloqueantes).
2. **Cero broker externo:** El pool SQLite WAL con `RLock` reduce el overhead documentado de `~300ms` a `<15ms` (`v2.1.2`), junto con `30` símbolos en carga diferida (`_LAZY_MAP`).
3. **30 suites de ejemplo incluidas:** Revisa `examples/05_conditions`, `examples/17_parallel` y `examples/21_for` directamente en el repositorio.
4. **Guardarraíles honestos:** Acota siempre los bucles `For` con condiciones explícitas de parada; recuerda que el fallback a hilos en `v2.1.4` sigue sujeto al GIL de Python en tareas CPU-bound no serializables, y WPipe está diseñado para cargas single-node/embebidas, no clústeres Kubernetes.

---

**¿Cómo mantienes testeables las ramificaciones y tareas en segundo plano en tus pipelines Python?** Cuéntalo en los comentarios.

**Explora el código fuente y 30 suites de ejemplo en GitHub:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
