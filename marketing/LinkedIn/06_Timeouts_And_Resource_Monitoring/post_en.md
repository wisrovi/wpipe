# Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

A single hung HTTP call or memory leak in one step shouldn't freeze your worker for 6 hours.

Most lightweight task runners lack built-in per-step timeouts and RAM/CPU telemetry. wpipe provides timeout_sync, timeout_async, TaskTimer, and ResourceMonitor out of the box.

Key verified capabilities (Dia 06):
- Dedicated PipelineTimeoutError for deterministic fallback handling.
- Lazy-loaded psutil metrics so zero overhead when disabled.
- Verified examples in examples/14_resource and examples/22_timeouts.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SRE #Observability #DevOps #WisroviSuite
