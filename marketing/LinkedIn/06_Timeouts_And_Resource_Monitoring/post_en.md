Stop hung jobs and silent RAM spikes in Python workers with TaskTimer and ResourceMonitor in wpipe.

A single hung HTTP call or memory leak in one pipeline step should not freeze a worker for hours—yet most lightweight task runners lack built-in per-step timeouts and CPU/RAM telemetry.

In wpipe (v2.2.0, MIT), timeouts and resource monitoring ship out of the box with zero configuration boilerplate:

1. Deterministic timeouts (wpipe/timeout/timeout.py): timeout_sync, timeout_async, and TaskTimer raise PipelineTimeoutError (TimeoutError) when a step exceeds its budget.
2. Lazy-imported ResourceMonitor (wpipe/__init__.py): wpipe.resource_monitor is only imported when accessed, keeping startup overhead zero until you measure CPU and RAM via psutil.
3. Reproducible examples: runnable suites in examples/14_resource and examples/22_timeouts.

Install in 10 seconds:
pip install wpipe

Minimal example:

from wpipe import PipelineTimeoutError, ResourceMonitor, timeout_sync

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}

with ResourceMonitor("fetch_external") as mon:
    try:
        out = fetch_external({})
    except PipelineTimeoutError as err:
        out = {"error": str(err)}
print(out, mon.peak_ram_mb)

Honest trade-offs:
- timeout_sync relies on signal.SIGALRM and signal.alarm(int(seconds)), so it enforces timeouts only in the Unix main thread (background threads bypass it; use timeout_async for asyncio coroutines).
- ResourceMonitor tracks single-host process telemetry via psutil rather than distributed cluster metrics.

Swipe through the attached 7-slide technical guide for the architecture diagram, code patterns, and anti-patterns.

How do you enforce per-step timeouts and RAM budgets in your Python workers?

Source & examples (MIT): https://github.com/wisrovi/wpipe

#Python #SRE #Observability #DevOps #OpenSource
