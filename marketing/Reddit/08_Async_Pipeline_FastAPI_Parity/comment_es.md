**[ES — Comentario oficial del autor]**

Bloquear el event loop de FastAPI con orquestación síncrona destruye la concurrencia de tu API.

1. FastAPI >=0.100.0 y Uvicorn >=0.23.0 integrados en el stack.
2. Commit final de tracking_db corregido en CHANGELOG v2.1.5.
3. Orquestación asíncrona directa para endpoints de microservicios.

Limitación conocida: Ejecutar tests asíncronos con pytest requiere tener pytest-asyncio instalado en el entorno.

Repositorio: https://github.com/wisrovi/wpipe
