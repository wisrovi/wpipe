# Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms

¡Hola builders! 👋

Abrir conexiones por cada paso con el modo journal por defecto genera contención de bloqueos y ~300ms de sobrecoste. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
