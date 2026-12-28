**[ES — Comentario oficial del autor]**

Pasar diccionarios sin tipar entre 10 pasos de un pipeline es un KeyError esperando ocurrir.

1. Integración nativa con Pydantic v2 declarada en pyproject.toml.
2. TypeValidator detecta payloads inválidos antes de ejecutar el paso.
3. Compatible con autocompletado de IDE y análisis estático.

Limitación conocida: La validación estricta añade comprobaciones menores en cada frontera validada.

Repositorio: https://github.com/wisrovi/wpipe
