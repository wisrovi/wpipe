# How I cut SQLite pipeline overhead from ~300ms to <15ms in `wpipe` instead of spinning up Redis + Postgres

Hey builders! 👋

When you're shipping a Python MVP or single-node backend, tracking workflow steps in SQLite usually breaks down fast: `OperationalError: database is locked` and `~300ms` of commit overhead per run.

The standard advice is "just provision Redis + Postgres." For a single-server product, paying that ops tax—extra containers, backups, and connection management—slows everything down.

## What I built in `wpipe` (v2.2.0, MIT)

In `wpipe/__init__.py`, I patched `WSQLite` with a thread-safe `RLock` connection pool, `atexit` cleanup, a single final commit, and four tuned PRAGMAs (`journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, `busy_timeout=60000`). That dropped execution latency from `~300ms` to `<15ms` in `v2.1.2`:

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
print(pipe.run({}))
```

## Key lesson & honest trade-off

- **What works well:** Zero-broker local execution tracking (`SQLite` + `wsqlite>=0.1.0`, `Python >=3.9`) with no manual PRAGMA boilerplate.
- **Where it stops:** `PRAGMA synchronous=OFF` trades OS power-loss durability for `<15ms` throughput—great for local telemetry and restartable pipelines, **not** financial ledgers. And if you outgrow a single server and need distributed ACID, Postgres is still the right call.

Try it in 10s: `pip install wpipe`

How are you handling execution tracking in your Python side projects without over-engineering the database stack?

Repo (MIT, 30 example suites): https://github.com/wisrovi/wpipe
