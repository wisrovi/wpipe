---
title: "Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe"
published: false
tags:
  - python
  - sre
  - observability
  - devops
---

# Stop hung jobs and RAM spikes: TaskTimer & ResourceMonitor in wpipe

A single hung HTTP call or memory leak in one step shouldn't freeze your worker for 6 hours.

```bash
pip install wpipe
```

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

### Why this matters
- Dedicated PipelineTimeoutError for deterministic fallback handling.
- Lazy-loaded psutil metrics so zero overhead when disabled.
- Verified examples in examples/14_resource and examples/22_timeouts.
- Verified metric: `timeout_sync / timeout_async / ResourceMonitor`

Repository: https://github.com/wisrovi/wpipe
