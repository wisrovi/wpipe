**Title:** [P] Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

A single hung HTTP call or memory leak in one step shouldn't freeze your worker for 6 hours.

Most lightweight task runners lack built-in per-step timeouts and RAM/CPU telemetry.

**How wpipe approaches this:**
1. Dedicated PipelineTimeoutError for deterministic fallback handling.
2. Lazy-loaded psutil metrics so zero overhead when disabled.
3. Verified examples in examples/14_resource and examples/22_timeouts.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

**Honest limitation:** ResourceMonitor depends on optional system telemetry availability.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
