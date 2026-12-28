# 100% Sync/Async parity: PipelineAsync for FastAPI microservices

## Architectural Deep Dive

Blocking the FastAPI event loop with synchronous pipeline orchestration kills API concurrency.

### The Engineering Dilemma
Many workflow engines force you to rewrite your pipeline logic when moving from CLI scripts to async APIs.

### Implementation Blueprint
wpipe provides PipelineAsync with the same step/control abstractions and native FastAPI/Uvicorn compatibility.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

### Trade-offs & Limits
Running async pytest suites requires pytest-asyncio installed in the test environment.

### Key Takeaways
1. FastAPI >=0.100.0 & Uvicorn >=0.23.0 built into the stack.
2. tracking_db final commit fix verified in CHANGELOG v2.1.5.
3. Drop-in async orchestration for microservice endpoints.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
