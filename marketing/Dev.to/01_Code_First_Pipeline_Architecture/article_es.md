---
title: "Deja de pegar scripts con cron: pipelines code-first en Python con WPipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - spanish
---

La mayoría de automatizaciones en Python nacen como un script de 30 líneas con `cron` y acaban convertidas en código espagueti imposible de depurar. Cuando un paso falla a mitad de ejecución, pierdes el estado intermedio, buscas errores entre stack traces de terceros y no tienes forma limpia de paralelizar—mientras que levantar Apache Airflow o Celery + Redis es excesivo para microservicios, nodos edge o ETLs locales.

**WPipe v2.2.0** (`Python >=3.9`, licencia MIT) integra orquestación *code-first* directamente en tu aplicación Python sin necesidad de ningún broker de mensajes externo.

## Pruébalo en 10 segundos

```bash
pip install wpipe
```

## 1. Pipeline mínimo con `@step`

Define pasos como funciones Python estándar y deja que `Pipeline` propague el contexto `dict` automáticamente:

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"items": [1, 2, 3]}

@step(name="transform")
def transform(ctx):
    return {"total": sum(ctx["items"])}

pipe = Pipeline(pipeline_name="etl_core")
pipe.set_steps([extract, transform])
print(pipe.run({}))
# -> {'_pipeline_start_time': '...', 'items': [1, 2, 3], 'total': 6}
```

## 2. Aceleración paralela I/O verificada de `3.9x`

Cuando la carga es I/O-bound, `ParallelExecutor` pasa de ejecución secuencial a concurrente (`2.00s` -> `0.51s` en cuatro tareas de `0.5s` en `examples/20_benchmarks/phase2_benchmarks.py`):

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

## 4 diferenciadores de ingeniería

1. **Pool SQLite WAL sin broker:** Pool thread-safe con `RLock`, `PRAGMA journal_mode=WAL`, `synchronous=OFF` y `busy_timeout=60000`, reduciendo la latencia documentada de ejecución de `~300ms` a `<15ms` (`v2.1.2`).
2. **Carga diferida mediante `_LAZY_MAP`:** 30 símbolos del paquete principal se resuelven bajo demanda vía `__getattr__`, difiriendo `Rich`, `Tqdm` y `Psutil` hasta su uso real.
3. **Resiliencia y contratos integrados:** Incluye `CheckpointManager`, `Condition`, `For`, `Parallel`, `Background`, `TaskTimer`, `ResourceMonitor`, `PipelineContext` (contratos `TypedDict`), aislamiento de tracebacks al código de usuario (`v2.1.3`) y fallback Proceso a Hilo (`v2.1.4`).
4. **Límites de alcance honestos:** Diseñado para cargas single-node, microservicios y edge—no para scheduling en clústeres Kubernetes—y `PRAGMA synchronous=OFF` prioriza velocidad (`<15ms`) frente a sincronización ante corte eléctrico.

---

**¿En qué punto decides que un script con `cron` superó a `try/except` y necesita un orquestador real?** Cuéntalo en los comentarios.

**Explora el código fuente y 30 suites de ejemplo en GitHub:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
