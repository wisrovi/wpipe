# Paridad Síncrona/Asíncrona: PipelineAsync para microservicios FastAPI

¡Hola builders! 👋

Muchos motores obligan a reescribir la lógica al pasar de scripts CLI a APIs asíncronas. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
