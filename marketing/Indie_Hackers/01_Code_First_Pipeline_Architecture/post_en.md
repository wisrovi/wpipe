# Stop gluing cron scripts together: code-first Python pipelines with wpipe

Hey builders! 👋

When shipping an MVP, side project, or FastAPI microservice, most Python automations start as a 30-line `cron` script and turn into fragile spaghetti—while spinning up Apache Airflow or Celery + Redis adds a whole cluster of infra you have to pay for and maintain.

I built **wpipe** (`v2.2.0`, `Python >=3.9`, MIT license) so you can keep workflow orchestration right inside your Python app with zero external message broker:

- **Local SQLite WAL pool (`<15ms` overhead in `v2.1.2`):** Thread-safe `RLock` connection pooling with `PRAGMA journal_mode=WAL` and `synchronous=OFF`—no Redis or Postgres required for execution tracking.
- **Fast startup (`_LAZY_MAP`):** 30 top-level symbols resolve lazily via `__getattr__`, deferring `Rich`, `Tqdm`, and `Psutil` until used.
- **Built-in parallelism:** In `examples/20_benchmarks/phase2_benchmarks.py`, `ParallelExecutor` (`max_workers=4`) measured a `3.9x` I/O speedup (`2.00s` -> `0.51s`).

Minimal runnable example (`pip install wpipe`):

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"items": [1, 2, 3]}

@step(name="transform")
def transform(ctx):
    return {"total": sum(ctx["items"])}

pipe = Pipeline(pipeline_name="etl_core")
pipe.set_steps([extract, transform])
print(pipe.run({}))
# -> {'_pipeline_start_time': '...', 'items': [1, 2, 3], 'total': 6}
```

**What I learned & honest limits:** Keeping it single-node/embedded (not a multi-cluster Kubernetes scheduler) and trading OS-crash disk-sync (`PRAGMA synchronous=OFF`) for `<15ms` local speed keeps MVPs simple without over-engineering.

How are you handling lightweight background workflows and ETLs in your side projects?

Repo (MIT, 30 example suites): https://github.com/wisrovi/wpipe
