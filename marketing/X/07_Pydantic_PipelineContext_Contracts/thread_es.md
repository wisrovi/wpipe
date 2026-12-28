🧵 1/3 Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2

Pasar diccionarios sin tipar entre 10 pasos de un pipeline es un KeyError esperando ocurrir.

---
2/3 PipelineContext y TypeValidator aprovechan Pydantic >=2.0.0 para validar contratos de datos en runtime.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

---
3/3 Código abierto MIT · Pydantic >=2.0.0 · PipelineContext · TypeValidator
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #Pydantic #TypeSafety #CleanCode #WisroviSuite
