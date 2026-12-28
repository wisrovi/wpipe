# Typed data contracts between pipeline steps with Pydantic v2 PipelineContext

Passing untyped dictionaries between 10 pipeline steps is a KeyError waiting to happen.

Schema mismatches between upstream and downstream steps usually surface only late in production. PipelineContext and TypeValidator leverage Pydantic >=2.0.0 to enforce strict yet extensible runtime data contracts.

Key verified capabilities (Dia 07):
- Native Pydantic v2 integration declared in pyproject.toml.
- TypeValidator catches malformed payloads before step execution.
- IDE autocompletion and static analysis friendly.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Pydantic #TypeSafety #CleanCode #WisroviSuite
