**Title:** [P] Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

Passing untyped dictionaries between 10 pipeline steps is a KeyError waiting to happen.

Schema mismatches between upstream and downstream steps usually surface only late in production.

**How wpipe approaches this:**
1. Native Pydantic v2 integration declared in pyproject.toml.
2. TypeValidator catches malformed payloads before step execution.
3. IDE autocompletion and static analysis friendly.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

**Honest limitation:** Strict validation adds minor serialization checks per validated boundary.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
