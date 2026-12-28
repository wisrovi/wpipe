---
title: "100% Sync/Async parity: PipelineAsync for FastAPI microservices"
published: false
tags:
  - python
  - fastapi
  - asyncio
  - microservices
---

# 100% Sync/Async parity: PipelineAsync for FastAPI microservices

Blocking the FastAPI event loop with synchronous pipeline orchestration kills API concurrency.

```bash
pip install wpipe
```

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

### Why this matters
- FastAPI >=0.100.0 & Uvicorn >=0.23.0 built into the stack.
- tracking_db final commit fix verified in CHANGELOG v2.1.5.
- Drop-in async orchestration for microservice endpoints.
- Verified metric: `Pipeline & PipelineAsync parity · FastAPI ready`

Repository: https://github.com/wisrovi/wpipe
