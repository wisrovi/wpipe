# Dashboard FastAPI en tiempo real + Exportador JSON/CSV integrados en wpipe

¡Hola builders! 👋

Los equipos suelen programar scripts propios solo para consultar historiales y exportar métricas. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
