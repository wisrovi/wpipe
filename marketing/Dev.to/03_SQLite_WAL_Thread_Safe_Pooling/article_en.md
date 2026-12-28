---
title: "How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms"
published: false
tags:
  - python
  - sqlite
  - performance
  - architecture
---

# How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms

Using SQLite in concurrent Python pipelines usually ends in one infamous exception: OperationalError: database is locked.

```bash
pip install wpipe
```

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

### Why this matters
- Documented latency drop from ~300ms to <15ms in v2.1.2.
- Automatic connection cleanup registered via atexit.
- Zero external Redis or Postgres required for execution tracking.
- Verified metric: `~300ms -> <15ms (v2.1.2) · PRAGMA journal_mode=WAL`

Repository: https://github.com/wisrovi/wpipe
