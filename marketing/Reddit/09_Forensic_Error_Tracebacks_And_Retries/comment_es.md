**[ES — Comentario oficial del autor]**

Los logs genéricos de 'Task failed' hacen perder horas buscando entre stack traces internos del framework.

1. Aislamiento del frame de usuario ignorando ruido de librerías externas.
2. Ejemplos completos en examples/08_retry/ (backoff, filtros, excepciones).
3. Logging estructurado con loguru.

Limitación conocida: El filtrado de excepciones requiere declarar explícitamente las clases de excepción.

Repositorio: https://github.com/wisrovi/wpipe
