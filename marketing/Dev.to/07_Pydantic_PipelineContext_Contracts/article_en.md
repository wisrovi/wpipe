---
title: "Typed data contracts between pipeline steps with Pydantic v2 PipelineContext"
published: false
tags:
  - python
  - pydantic
  - typing
  - clean-code
---

# Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

Passing untyped dictionaries between 10 pipeline steps is a KeyError waiting to happen.

```bash
pip install wpipe
```

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

### Why this matters
- Native Pydantic v2 integration declared in pyproject.toml.
- TypeValidator catches malformed payloads before step execution.
- IDE autocompletion and static analysis friendly.
- Verified metric: `Pydantic >=2.0.0 · PipelineContext · TypeValidator`

Repository: https://github.com/wisrovi/wpipe
