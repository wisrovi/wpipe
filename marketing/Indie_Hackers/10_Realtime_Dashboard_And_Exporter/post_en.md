# Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

Hey builders! 👋

Teams often build custom admin scripts just to read execution histories and export metrics. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
