# Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2

Pasar diccionarios sin tipar entre 10 pasos de un pipeline es un KeyError esperando ocurrir.

Los desajustes de esquema entre pasos suelen manifestarse tarde en producción. PipelineContext y TypeValidator aprovechan Pydantic >=2.0.0 para validar contratos de datos en runtime.

Capacidades verificadas (Día 07):
- Integración nativa con Pydantic v2 declarada en pyproject.toml.
- TypeValidator detecta payloads inválidos antes de ejecutar el paso.
- Compatible con autocompletado de IDE y análisis estático.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Pydantic #TypeSafety #CleanCode #WisroviSuite
