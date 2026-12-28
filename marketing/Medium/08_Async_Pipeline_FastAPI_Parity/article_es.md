# Paridad Síncrona/Asíncrona: PipelineAsync para microservicios FastAPI

## Inmersión Arquitectónica

Bloquear el event loop de FastAPI con orquestación síncrona destruye la concurrencia de tu API.

### El Dilema de Ingeniería
Muchos motores obligan a reescribir la lógica al pasar de scripts CLI a APIs asíncronas.

### Plano de Implementación
wpipe ofrece PipelineAsync con las mismas abstracciones y compatibilidad nativa con FastAPI/Uvicorn.

```python
from wpipe import PipelineAsync, step

@step(name="async_fetch")
async def async_fetch(ctx):
    return {"fetched": True}

pipe = PipelineAsync(pipeline_name="api_flow")
pipe.set_steps([async_fetch])
```

### Trade-offs y Límites
Ejecutar tests asíncronos con pytest requiere tener pytest-asyncio instalado en el entorno.

### Conclusiones Clave
1. FastAPI >=0.100.0 y Uvicorn >=0.23.0 integrados en el stack.
2. Commit final de tracking_db corregido en CHANGELOG v2.1.5.
3. Orquestación asíncrona directa para endpoints de microservicios.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
