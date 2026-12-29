# Nunca reinicies un job Python de 2 horas desde el paso 1: recuperación en SQLite con `CheckpointManager`

Cuando el paso 9 de un ETL, web scraping o preprocesamiento ML falla a las 3 AM, mantener el estado intermedio solo en RAM te obliga a reiniciar desde el paso 1, desperdiciando cómputo y cuotas de API de pago.

Muchos builders asumen que necesitan levantar Redis o Celery solo para persistir checkpoints por paso.

## Qué construí en `wpipe` (`v2.2.0`, MIT)

Integré `CheckpointManager` respaldado por SQLite local directamente en `wpipe`:
- `object_to_dict()` normaliza dataclasses, modelos Pydantic y objetos `__dict__` con detección de ciclos `_seen` para referencias circulares.
- `get_last_checkpoint()` filtra explícitamente por `status="success"` para que ejecuciones parciales o fallidas nunca se confundan con pasos completados.
- Suite dedicada `examples/10_checkpointing` lista para adaptar.

```python
from wpipe import CheckpointManager, Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"rows": 500}

pipe = Pipeline(pipeline_name="resumable_etl", tracking_db="checkpoints.db")
pipe.set_steps([extract])
result = pipe.run({})

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint(
    pipeline_id="etl_run_1",
    step_order=1,
    step_name="extract",
    status="success",
    data={"rows": result["rows"]},
)
last = ckpt.get_last_checkpoint("etl_run_1")
```

## Lección y alcance honesto

`save_checkpoint()` serializa diccionarios normalizados con `json.dumps()`, por lo que locks crudos del SO, sockets o file handles abiertos no pueden persistirse, y `wpipe` está pensado para pipelines en nodo único en lugar de DAGs distribuidos multi-servidor.

¿Cómo gestionas la recuperación tras caídas en tus pipelines Python de nodo único sin sobre-ingeniería?

GitHub (MIT, 30 suites de ejemplos): https://github.com/wisrovi/wpipe
