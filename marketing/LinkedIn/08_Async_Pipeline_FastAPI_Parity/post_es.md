# Paridad Síncrona/Asíncrona: PipelineAsync para microservicios FastAPI

Bloquear el event loop de FastAPI con orquestación síncrona destruye la concurrencia de tu API.

Muchos motores obligan a reescribir la lógica al pasar de scripts CLI a APIs asíncronas. wpipe ofrece PipelineAsync con las mismas abstracciones y compatibilidad nativa con FastAPI/Uvicorn.

Capacidades verificadas (Día 08):
- FastAPI >=0.100.0 y Uvicorn >=0.23.0 integrados en el stack.
- Commit final de tracking_db corregido en CHANGELOG v2.1.5.
- Orquestación asíncrona directa para endpoints de microservicios.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #FastAPI #AsyncIO #Microservices #WisroviSuite
