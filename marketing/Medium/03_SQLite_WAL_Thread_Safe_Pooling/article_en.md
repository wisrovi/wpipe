# How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms

## Architectural Deep Dive

Using SQLite in concurrent Python pipelines usually ends in one infamous exception: OperationalError: database is locked.

### The Engineering Dilemma
Opening per-step connections with default journal modes creates lock contention and ~300ms commit overhead.

### Implementation Blueprint
wpipe patches WSQLite with a thread-safe RLock connection pool, PRAGMA journal_mode=WAL, synchronous=OFF, busy_timeout=60000, and single final commit.

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

### Trade-offs & Limits
PRAGMA synchronous=OFF trades OS-crash durability for speed; best suited for local tracking and restartable pipelines.

### Key Takeaways
1. Documented latency drop from ~300ms to <15ms in v2.1.2.
2. Automatic connection cleanup registered via atexit.
3. Zero external Redis or Postgres required for execution tracking.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
