🧵 1/3 100% Sync/Async parity: PipelineAsync for FastAPI microservices

Blocking the FastAPI event loop with synchronous pipeline orchestration kills API concurrency.

---
2/3 wpipe provides PipelineAsync with the same step/control abstractions and native FastAPI/Uvicorn compatibility.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

---
3/3 MIT Open Source · Pipeline & PipelineAsync parity · FastAPI ready
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #FastAPI #AsyncIO #Microservices #WisroviSuite
