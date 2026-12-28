# How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms

Using SQLite in concurrent Python pipelines usually ends in one infamous exception: OperationalError: database is locked.

Opening per-step connections with default journal modes creates lock contention and ~300ms commit overhead. wpipe patches WSQLite with a thread-safe RLock connection pool, PRAGMA journal_mode=WAL, synchronous=OFF, busy_timeout=60000, and single final commit.

Key verified capabilities (Dia 03):
- Documented latency drop from ~300ms to <15ms in v2.1.2.
- Automatic connection cleanup registered via atexit.
- Zero external Redis or Postgres required for execution tracking.

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SQLite #PerformanceEngineering #Backend #WisroviSuite
