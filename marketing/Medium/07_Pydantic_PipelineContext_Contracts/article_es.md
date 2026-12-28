# Contratos de datos tipados entre pasos con PipelineContext y Pydantic v2

## Inmersión Arquitectónica

Pasar diccionarios sin tipar entre 10 pasos de un pipeline es un KeyError esperando ocurrir.

### El Dilema de Ingeniería
Los desajustes de esquema entre pasos suelen manifestarse tarde en producción.

### Plano de Implementación
PipelineContext y TypeValidator aprovechan Pydantic >=2.0.0 para validar contratos de datos en runtime.

```python
from wpipe import PipelineContext

class UserPayload(PipelineContext):
    name: str
    age: int
    email: str
```

### Trade-offs y Límites
La validación estricta añade comprobaciones menores en cada frontera validada.

### Conclusiones Clave
1. Integración nativa con Pydantic v2 declarada en pyproject.toml.
2. TypeValidator detecta payloads inválidos antes de ejecutar el paso.
3. Compatible con autocompletado de IDE y análisis estático.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
