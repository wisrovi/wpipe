**Title:** [P] 100% Sync/Async parity: PipelineAsync for FastAPI microservices

Blocking the FastAPI event loop with synchronous pipeline orchestration kills API concurrency.

Many workflow engines force you to rewrite your pipeline logic when moving from CLI scripts to async APIs.

**How wpipe approaches this:**
1. FastAPI >=0.100.0 & Uvicorn >=0.23.0 built into the stack.
2. tracking_db final commit fix verified in CHANGELOG v2.1.5.
3. Drop-in async orchestration for microservice endpoints.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

**Honest limitation:** Running async pytest suites requires pytest-asyncio installed in the test environment.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
