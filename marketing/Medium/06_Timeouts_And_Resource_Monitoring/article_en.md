# Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

## Architectural Deep Dive

A single hung HTTP call or memory leak in one step shouldn't freeze your worker for 6 hours.

### The Engineering Dilemma
Most lightweight task runners lack built-in per-step timeouts and RAM/CPU telemetry.

### Implementation Blueprint
wpipe provides timeout_sync, timeout_async, TaskTimer, and ResourceMonitor out of the box.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

### Trade-offs & Limits
ResourceMonitor depends on optional system telemetry availability.

### Key Takeaways
1. Dedicated PipelineTimeoutError for deterministic fallback handling.
2. Lazy-loaded psutil metrics so zero overhead when disabled.
3. Verified examples in examples/14_resource and examples/22_timeouts.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
