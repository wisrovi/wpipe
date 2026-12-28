# How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms

Hey builders! 👋

Opening per-step connections with default journal modes creates lock contention and ~300ms commit overhead. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
