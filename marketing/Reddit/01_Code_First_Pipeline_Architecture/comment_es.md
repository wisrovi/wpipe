**[ES — Comentario oficial del autor]**

Para la comunidad hispanohablante: construí **wpipe** (`Python >=3.9`, licencia MIT) para evitar que los scripts de 30 líneas con `cron` acaben en código espagueti sin necesidad de levantar Airflow ni Celery + Redis en servicios embebidos, FastAPI o nodos edge:

1. **Carga diferida (`_LAZY_MAP`):** 30 símbolos principales se resuelven vía `__getattr__`, difiriendo `Rich`, `Tqdm` y `Psutil` hasta que se usan.
2. **Pool SQLite WAL thread-safe:** Protegido con `RLock`, `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000` y `busy_timeout=60000`, reduciendo el overhead documentado de `~300ms` a `<15ms` (`v2.1.2`).
3. **Primitivas componibles y paralelismo:** Exporta `Pipeline`, `PipelineAsync`, `@step`, `Condition`, `For`, `Parallel`, `Background`, `CheckpointManager` y `PipelineContext` (contratos `TypedDict`). En `examples/20_benchmarks/phase2_benchmarks.py`, `ParallelExecutor` (`max_workers=4`) midió `3.9x` de aceleración I/O (`2.00s` -> `0.51s`).

Ejemplo mínimo verificado (`pip install wpipe`):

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

**Limitaciones y trade-offs honestos:**
- Enfoque single-node/embebido (no sustituye a Kubernetes/Airflow en clústeres multi-nodo).
- `PRAGMA synchronous=OFF` prioriza `<15ms` de latencia frente a sincronización en disco ante corte eléctrico.
- `NestedPipelineStep` añade overhead en micro-pasos vacíos; úsalo solo para subflujos con carga real.

¿Dónde trazáis la línea entre `cron` y un orquestador distribuido? Críticas técnicas bienvenidas: https://github.com/wisrovi/wpipe
