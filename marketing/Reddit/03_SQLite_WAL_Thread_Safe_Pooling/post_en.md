**Title:** [P] How I fixed `database is locked` in Python SQLite pipelines (`~300ms -> <15ms` overhead) with an `RLock` WAL pool (`wpipe` v2.2.0, MIT)

When tracking concurrent Python pipeline steps in SQLite, opening a fresh connection per step with the default `DELETE` journal mode usually ends in `OperationalError: database is locked` and `~300ms` of commit overhead per run.

Instead of requiring Redis or Postgres just to track single-node executions, I patched `WSQLite` in `wpipe/__init__.py` around three architectural choices:

1. **Thread-safe `RLock` connection pool + `atexit` cleanup:** Reuses connections safely across concurrent steps and registers automatic teardown at interpreter exit.
2. **WAL + single final commit (`~300ms -> <15ms` in `v2.1.2`):** Applies `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, and `busy_timeout=60000`, deferring the tracking commit instead of paying `fsync` on every step boundary.
3. **Zero external broker ops:** Runs local execution tracking on `SQLite` + `wsqlite>=0.1.0` (`Python >=3.9`, MIT).

**Minimal runnable example (`pip install wpipe`):**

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

**Honest limitations & trade-offs:**
- `PRAGMA synchronous=OFF` trades OS power-loss durability for `<15ms` throughput—appropriate for local telemetry and restartable pipelines, **not** financial ledgers.
- `wpipe` is intentionally single-node and embedded; if you need multi-server workers or strict distributed ACID guarantees, use PostgreSQL + Celery/Airflow instead.

Would appreciate architecture critique on the `RLock` pool vs. `synchronous=OFF` trade-offs—how are you handling SQLite write contention in concurrent Python tools?

GitHub (MIT, 30 example suites): https://github.com/wisrovi/wpipe
