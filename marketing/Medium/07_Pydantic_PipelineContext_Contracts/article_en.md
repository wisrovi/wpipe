# Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

## Architectural Deep Dive

Passing untyped dictionaries between 10 pipeline steps is a KeyError waiting to happen.

### The Engineering Dilemma
Schema mismatches between upstream and downstream steps usually surface only late in production.

### Implementation Blueprint
PipelineContext and TypeValidator leverage Pydantic >=2.0.0 to enforce strict yet extensible runtime data contracts.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

### Trade-offs & Limits
Strict validation adds minor serialization checks per validated boundary.

### Key Takeaways
1. Native Pydantic v2 integration declared in pyproject.toml.
2. TypeValidator catches malformed payloads before step execution.
3. IDE autocompletion and static analysis friendly.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
