🧵 1/3 Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

Passing untyped dictionaries between 10 pipeline steps is a KeyError waiting to happen.

---
2/3 PipelineContext and TypeValidator leverage Pydantic >=2.0.0 to enforce strict yet extensible runtime data contracts.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

---
3/3 MIT Open Source · Pydantic >=2.0.0 · PipelineContext · TypeValidator
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #Pydantic #TypeSafety #CleanCode #WisroviSuite
