# 100% Sync/Async parity: PipelineAsync for FastAPI microservices

Blocking the FastAPI event loop with synchronous pipeline orchestration kills API concurrency.

Many workflow engines force you to rewrite your pipeline logic when moving from CLI scripts to async APIs. wpipe provides PipelineAsync with the same step/control abstractions and native FastAPI/Uvicorn compatibility.

Key verified capabilities (Dia 08):
- FastAPI >=0.100.0 & Uvicorn >=0.23.0 built into the stack.
- tracking_db final commit fix verified in CHANGELOG v2.1.5.
- Drop-in async orchestration for microservice endpoints.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #FastAPI #AsyncIO #Microservices #WisroviSuite
