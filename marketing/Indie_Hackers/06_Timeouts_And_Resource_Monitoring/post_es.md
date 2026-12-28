# Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe

¡Hola builders! 👋

La mayoría de ejecutores ligeros carecen de timeouts por paso y telemetría de RAM/CPU integrada. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
