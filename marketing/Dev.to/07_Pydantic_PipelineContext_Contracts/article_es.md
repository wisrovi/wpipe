---
title: "Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2"
published: false
tags:
  - python
  - pydantic
  - typing
  - spanish
---

# Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2

Pasar diccionarios sin tipar entre 10 pasos de un pipeline es un KeyError esperando ocurrir.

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

### Por qué marca la diferencia
- Integración nativa con Pydantic v2 declarada en pyproject.toml.
- TypeValidator detecta payloads inválidos antes de ejecutar el paso.
- Compatible con autocompletado de IDE y análisis estático.
- Métrica verificada: `Pydantic >=2.0.0 · PipelineContext · TypeValidator`

Repositorio: https://github.com/wisrovi/wpipe
