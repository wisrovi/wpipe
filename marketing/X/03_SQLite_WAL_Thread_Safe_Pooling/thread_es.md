🧵 1/3 Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms

Usar SQLite en pipelines concurrentes en Python suele terminar en una excepción famosa: OperationalError: database is locked.

---
2/3 wpipe incorpora un pool thread-safe con RLock, PRAGMA journal_mode=WAL, synchronous=OFF, busy_timeout=60000 y commit único al finalizar.

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

---
3/3 Código abierto MIT · ~300ms -> <15ms (v2.1.2) · PRAGMA journal_mode=WAL
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #SQLite #PerformanceEngineering #Backend #WisroviSuite
