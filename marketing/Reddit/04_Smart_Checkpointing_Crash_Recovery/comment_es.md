**[ES — Comentario oficial del autor (`u/wisrovirodriguez`)]**

Versión en español para la comunidad hispanohablante:

Cuando el paso 9 de un ETL, web scraping o preprocesamiento ML falla a las 3 AM, mantener el estado intermedio solo en RAM te obliga a reiniciar desde el paso 1, desperdiciando cómputo y cuotas de API. En lugar de levantar Redis o Celery solo para persistir pasos, integré `CheckpointManager` en `wpipe` (`v2.2.0`, MIT) respaldado por SQLite local.

**Tres detalles arquitectónicos:**
1. **Normalización segura ante ciclos (`object_to_dict`):** Normaliza dataclasses, modelos Pydantic y objetos `__dict__` con seguimiento `_seen` para evitar fallos por referencias circulares.
2. **Filtrado explícito `status="success"`:** `get_last_checkpoint()` solo devuelve checkpoints guardados con `status="success"`, evitando que ejecuciones parciales o fallidas se tomen como pasos completados.
3. **Suite dedicada `examples/10_checkpointing`:** Incluye ejemplos ejecutables de checkpointing, recuperación y estadísticas listos para revisar.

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

**Limitaciones honestas:**
- `save_checkpoint()` serializa diccionarios normalizados con `json.dumps()`, por lo que locks crudos del SO, sockets o file handles abiertos no pueden persistirse.
- `wpipe` está enfocado en pipelines de nodo único, no en DAGs distribuidos multi-servidor.

¿Cómo gestionáis la recuperación tras caídas y la persistencia por paso en pipelines Python de nodo único sin orquestadores pesados?

Repositorio (MIT, 30 suites de ejemplos): https://github.com/wisrovi/wpipe
