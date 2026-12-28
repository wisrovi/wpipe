---
title: "Paridad Síncrona/Asíncrona: PipelineAsync para microservicios FastAPI"
published: false
tags:
  - python
  - fastapi
  - asyncio
  - spanish
---

# Paridad Síncrona/Asíncrona: PipelineAsync para microservicios FastAPI

Bloquear el event loop de FastAPI con orquestación síncrona destruye la concurrencia de tu API.

```bash
pip install wpipe
```

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

### Por qué marca la diferencia
- FastAPI >=0.100.0 y Uvicorn >=0.23.0 integrados en el stack.
- Commit final de tracking_db corregido en CHANGELOG v2.1.5.
- Orquestación asíncrona directa para endpoints de microservicios.
- Métrica verificada: `Pipeline & PipelineAsync parity · FastAPI ready`

Repositorio: https://github.com/wisrovi/wpipe
