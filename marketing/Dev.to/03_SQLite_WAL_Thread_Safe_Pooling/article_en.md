---
title: "How wpipe eliminated 'database is locked' and cut SQLite overhead from ~300ms to <15ms"
published: false
tags:
  - python
  - sqlite
  - opensource
  - architecture
---

Running concurrent Python pipelines on SQLite usually ends in one infamous exception: `OperationalError: database is locked`.

Opening a fresh SQLite connection per step with default `DELETE` journaling triggers write-lock contention and `~300ms` of commit overhead per run.

## The Solution (`wpipe` v2.2.0, MIT)

In `wpipe/__init__.py`, `wpipe` patches `WSQLite` with a thread-safe `RLock` pool, `atexit` cleanup, a single final commit, and four tuned PRAGMAs (`journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, `busy_timeout=60000`).

### Install

```bash
pip install wpipe
```

### Runnable Example

Pass `tracking_db` to `Pipeline`—no manual PRAGMA boilerplate required:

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

## 4 Architectural Differentiators

1. **Verified latency drop (`CHANGELOG v2.1.2`):** Single final commit, `PRAGMA synchronous=OFF`, and lazy loading cut execution overhead from `~300ms` to `<15ms`.
2. **Thread-safe `RLock` pool + `atexit` teardown:** Reuses connections safely across concurrent steps and cleans up automatically on exit.
3. **Zero external broker tax:** Local execution tracking works on `SQLite` + `wsqlite>=0.1.0` without provisioning Redis or Postgres.
4. **Honest durability boundary:** `PRAGMA synchronous=OFF` trades OS power-loss durability for `<15ms` throughput—ideal for single-node telemetry and restartable pipelines; use PostgreSQL for distributed ACID workloads.

How are you avoiding SQLite lock contention in your concurrent Python services?

**Repository (MIT, 30 example suites):** https://github.com/wisrovi/wpipe
