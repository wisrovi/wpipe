**[ES — Comentario oficial del autor]**

Cuando el paso 9 de un ETL o scraping falla a las 3 AM, reiniciar desde el paso 1 desperdicia tiempo y cuotas de API.

1. Suite dedicada en examples/10_checkpointing incluida en el repositorio.
2. Serialización resiliente ante objetos no serializables.
3. Integración directa con el tracking en SQLite.

Limitación conocida: Requiere que los pasos devuelvan deltas de contexto consistentes para reanudación determinista.

Repositorio: https://github.com/wisrovi/wpipe
