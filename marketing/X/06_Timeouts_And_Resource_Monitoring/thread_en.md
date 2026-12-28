🧵 1/3 Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

A single hung HTTP call or memory leak in one step shouldn't freeze your worker for 6 hours.

---
2/3 wpipe provides timeout_sync, timeout_async, TaskTimer, and ResourceMonitor out of the box.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

---
3/3 MIT Open Source · timeout_sync / timeout_async / ResourceMonitor
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #SRE #Observability #DevOps #WisroviSuite
