# Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

Hey builders! 👋

Schema mismatches between upstream and downstream steps usually surface only late in production. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
