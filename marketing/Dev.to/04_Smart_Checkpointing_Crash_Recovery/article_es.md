---
title: "Nunca reinicies un pipeline de 2 horas desde el paso 1: recuperación con CheckpointManager"
published: false
tags:
  - python
  - etl
  - opensource
  - spanish
---

Cuando el paso 9 de un ETL, web scraping o preprocesamiento ML de 2 horas falla a las 3 AM, mantener el estado intermedio solo en RAM te obliga a empezar de cero, desperdiciando cómputo y cuotas de API.

## La Solución (`wpipe` v2.2.0, MIT)

`CheckpointManager` persiste checkpoints a nivel de paso en SQLite usando `object_to_dict()` con detección de ciclos `_seen` para referencias circulares, integrándose con `Pipeline(tracking_db=...)` sin necesidad de Redis ni Celery.

### Instalación

```bash
pip install wpipe
```

### Ejemplo Ejecutable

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
print(last)
```

## 4 Diferenciadores Arquitectónicos

1. **Suite dedicada `examples/10_checkpointing`:** Incluye ejemplos ejecutables de checkpointing, recuperación y estadísticas listos para adaptar.
2. **Normalización segura ante ciclos (`object_to_dict`):** Maneja dataclasses, modelos Pydantic, objetos `__dict__` y referencias circulares mediante seguimiento `_seen`.
3. **Filtrado explícito `status="success"`:** `get_last_checkpoint()` consulta únicamente checkpoints con `status="success"` para que ejecuciones fallidas o parciales nunca se confundan con pasos completados.
4. **Límites transparentes de JSON y alcance:** `save_checkpoint()` serializa diccionarios normalizados con `json.dumps()` (locks crudos, sockets y file handles no son serializables), y `wpipe` está pensado para pipelines en nodo único en lugar de DAGs distribuidos multi-servidor.

¿Cómo estás persistiendo el estado intermedio de tus pipelines en Python para recuperarte tras caídas?

**Repositorio (MIT, 30 suites de ejemplos):** https://github.com/wisrovi/wpipe
