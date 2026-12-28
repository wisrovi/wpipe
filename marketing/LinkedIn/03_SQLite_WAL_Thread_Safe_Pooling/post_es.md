# Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms

Usar SQLite en pipelines concurrentes en Python suele terminar en una excepción famosa: OperationalError: database is locked.

Abrir conexiones por cada paso con el modo journal por defecto genera contención de bloqueos y ~300ms de sobrecoste. wpipe incorpora un pool thread-safe con RLock, PRAGMA journal_mode=WAL, synchronous=OFF, busy_timeout=60000 y commit único al finalizar.

Capacidades verificadas (Día 03):
- Reducción documentada de ~300ms a <15ms desde la v2.1.2.
- Limpieza automática de conexiones registrada con atexit.
- Cero Redis o Postgres externos para registrar ejecuciones.

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SQLite #PerformanceEngineering #Backend #WisroviSuite
