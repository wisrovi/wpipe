# Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2

¡Hola builders! 👋

Los desajustes de esquema entre pasos suelen manifestarse tarde en producción. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
