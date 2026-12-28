# Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

Hey builders! 👋

Most lightweight task runners lack built-in per-step timeouts and RAM/CPU telemetry. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
