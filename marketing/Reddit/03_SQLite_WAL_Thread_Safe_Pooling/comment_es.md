**[ES — Comentario oficial del autor]**

Usar SQLite en pipelines concurrentes en Python suele terminar en una excepción famosa: OperationalError: database is locked.

1. Reducción documentada de ~300ms a <15ms desde la v2.1.2.
2. Limpieza automática de conexiones registrada con atexit.
3. Cero Redis o Postgres externos para registrar ejecuciones.

Limitación conocida: PRAGMA synchronous=OFF prioriza velocidad frente a durabilidad ante corte eléctrico; ideal para tracking local y flujos reanudables.

Repositorio: https://github.com/wisrovi/wpipe
