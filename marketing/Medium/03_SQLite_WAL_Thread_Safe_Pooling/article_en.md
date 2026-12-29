# How `wpipe` Eliminated `database is locked` and Cut SQLite Pipeline Overhead from ~300ms to <15ms

### Inside the `RLock` connection pool, WAL PRAGMAs, and single-commit architecture that keep single-node Python execution tracking fast without Redis or Postgres

Using SQLite for concurrent Python pipeline tracking usually ends in one infamous failure: `OperationalError: database is locked`.

Most teams immediately reach for Redis + Postgres to escape lock contention. For single-node services, edge deployments, and local MLOps workflows, that operational tax is often unnecessary—if you fix how SQLite connections and commits are managed.

## 1. The Technical Problem: Per-Step Connections and Commit Tax

Opening a fresh SQLite connection on every pipeline step with the default `DELETE` rollback journal creates two bottlenecks:

1. **Write-lock contention:** Concurrent threads or steps collide on database locks when readers and writers overlap.
2. **Per-step commit overhead:** Repeatedly opening, committing, and closing connections adds ~300ms of execution overhead per pipeline run.

Even if you don't use `wpipe`, fixing SQLite concurrency in Python requires addressing connection lifecycle, journal mode, and transaction boundaries together.

## 2. Architectural Decisions in `wpipe` (`v2.2.0`, MIT)

In `wpipe/__init__.py`, `wpipe` patches `WSQLite` with a thread-safe `RLock` connection pool and applies four tuned PRAGMAs at connection initialization:

```python
# Internal pool configuration in wpipe/__init__.py
# Applied automatically to pooled SQLite connections:
# conn.execute("PRAGMA journal_mode=WAL")
# conn.execute("PRAGMA synchronous=OFF")
# conn.execute("PRAGMA cache_size=-10000")
# conn.execute("PRAGMA busy_timeout=60000")
```

Why each decision matters:

- **`journal_mode=WAL`:** Write-Ahead Logging allows concurrent reads alongside writes without blocking readers.
- **`busy_timeout=60000`:** Gives concurrent writers up to 60 seconds to acquire the write lock instead of failing immediately with `database is locked`.
- **`cache_size=-10000`:** Allocates ~10MB of page cache in memory to reduce disk reads during step tracking.
- **`RLock` pool + `atexit` cleanup:** Reuses thread-safe connections across steps and registers automatic teardown at interpreter exit.
- **Single final commit:** Batches execution metadata commits instead of paying fsync/commit overhead on every step boundary.

## 3. Implementation: Runnable Python Example

As a developer or CTO evaluating `wpipe`, you don't configure any of these PRAGMAs manually—pass `tracking_db` to `Pipeline`:

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"records": 1200}

@step(name="transform")
def transform(ctx):
    return {"clean_records": ctx["records"] - 5}

pipe = Pipeline(pipeline_name="wal_tracked", tracking_db="runs.db")
pipe.set_steps([extract, transform])
result = pipe.run({})
print(result)
```

## 4. Verified Results

- **Latency reduction (`CHANGELOG v2.1.2`):** Combining single final commit, `PRAGMA synchronous=OFF`, and lazy module loading reduced pipeline execution overhead from `~300ms` to `<15ms`.
- **Zero external broker tax:** Local execution tracking runs on `SQLite` + `wsqlite>=0.1.0` without provisioning Redis or Postgres.

## 5. Honest Trade-offs & Boundaries

Every performance optimization has a cost:

- **`PRAGMA synchronous=OFF` durability trade-off:** Disabling OS-level `fsync` on SQLite commits is what unlocks `<15ms` throughput, but it means an abrupt OS crash or power loss can corrupt uncommitted local tracking state.
- **When to use `wpipe`:** Ideal for single-node Python services, edge/IoT nodes, and restartable pipelines where execution logs are telemetry, not financial ledgers.
- **When to use Postgres instead:** If you require distributed multi-node workers or strict ACID durability across power-loss events, provision PostgreSQL.

## 6. Conclusions & Next Steps

You don't need a distributed database cluster just to track single-node Python pipelines. By combining `RLock` connection pooling, `WAL`, `busy_timeout`, and deferred commits, SQLite becomes fast, predictable, and zero-ops.

Try it in 10 seconds: `pip install wpipe`

**Resources:**
- Source code & 30 example suites (MIT): [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
- Author portal: [https://wisrovi.dev](https://wisrovi.dev)
