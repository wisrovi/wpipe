# Deterministic Step Timeouts and Lazy Resource Telemetry in Python Workers

## How wpipe separates signal-based timeouts, asyncio timeouts, and lazy-imported psutil monitoring without framework bloat

A single hung HTTP request or gradual memory leak in one pipeline step can stall a Python worker for hours—or trigger a sudden OS OOM kill with zero step-level attribution.

Most lightweight task runners force you to choose between rolling fragile ad-hoc `signal` wrappers or importing heavy distributed telemetry stacks for a single-node service.

In **wpipe** (`v2.2.0`, MIT), per-step timeouts and process resource monitoring are built into the core package while keeping startup overhead minimal.

---

## 1. Architectural Decisions

1. **Deterministic Timeout Primitives (`wpipe/timeout/timeout.py`):** `timeout_sync`, `timeout_async`, and `TaskTimer` raise `PipelineTimeoutError` (`wpipe.timeout.timeout.TimeoutError`) when a step exceeds its time budget, allowing callers to handle timeouts deterministically rather than catching generic `Exception`.
2. **Lazy Module Loading (`wpipe/__init__.py` `_LAZY_MAP`):** `ResourceMonitor` lives in `wpipe.resource_monitor.monitor` (which imports `psutil` at module level). Because `wpipe/__init__.py` defers importing `wpipe.resource_monitor` via `_LAZY_MAP`, pipelines that do not access `ResourceMonitor` pay zero import cost.
3. **Runnable Reference Suites:** Complete examples ship in `examples/14_resource` and `examples/22_timeouts`.

---

## 2. Implementation & Runnable Example

```bash
pip install wpipe
```

```python
from wpipe import PipelineTimeoutError, ResourceMonitor, timeout_sync

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}

with ResourceMonitor("fetch_external") as mon:
    try:
        result = fetch_external({})
    except PipelineTimeoutError as err:
        result = {"error": str(err)}

print("Result:", result, "Peak RAM (MB):", mon.peak_ram_mb)
```

---

## 3. Honest Trade-offs & Engineering Limits

- **POSIX Main-Thread Constraint (`wpipe/timeout/timeout.py#L40-L56`):** `timeout_sync` relies on `signal.signal(signal.SIGALRM, ...)` and `signal.alarm(int(seconds))`. If called outside the main thread (such as inside worker threads), it returns the wrapped function result without enforcing a signal timeout. Use `timeout_async` for `asyncio` coroutines.
- **Single-Host Process Telemetry:** `ResourceMonitor` samples local process CPU and RSS memory via `psutil`, making it ideal for single-node workers rather than distributed multi-host cluster quotas.

---

## 4. Conclusions

Separating explicit `PipelineTimeoutError` handling from lazy-imported `ResourceMonitor` telemetry keeps Python workers observable and resilient without requiring Redis, Celery, or external agents.

How do you enforce per-step timeouts and peak RAM budgets in your single-node Python pipelines?

**Resources:**
- Source code, `examples/14_resource`, and `examples/22_timeouts` (MIT): https://github.com/wisrovi/wpipe
