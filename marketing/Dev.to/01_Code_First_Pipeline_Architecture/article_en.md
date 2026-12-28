---
title: "Stop Gluing Cron Scripts Together: Code-First Python Pipelines with WPipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - pipeline
---

# Stop Gluing Cron Scripts Together: Code-First Python Pipelines with WPipe

Most Python automations start as a 30-line `cron` script and quietly evolve into unmaintainable spaghetti. When a step fails halfway through, you lose intermediate state, dig through third-party tracebacks, and struggle to parallelize—while spinning up Apache Airflow or Celery + Redis is overkill for microservices, edge nodes, and local ETL workers.

**WPipe v2.2.0** (`Python >=3.9`, MIT license) brings code-first orchestration directly into your Python app with zero external message broker required.

## Try it in 10 seconds

```bash
pip install wpipe
```

## 1. Minimal `@step` Pipeline

Define steps as standard Python functions and let `Pipeline` propagate dictionary context automatically:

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

## 2. Verified `3.9x` Parallel I/O Speedup

When tasks become I/O-bound, `ParallelExecutor` switches from sequential execution to concurrent workers (`2.00s` -> `0.51s` on four `0.5s` tasks in `examples/20_benchmarks/phase2_benchmarks.py`):

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(ctx):
    time.sleep(0.5)
    return {}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

## 4 Engineering Differentiators

1. **Zero-Broker SQLite WAL Pool:** Thread-safe `RLock` connection pool with `PRAGMA journal_mode=WAL`, `synchronous=OFF`, and `busy_timeout=60000`, reducing documented execution overhead from `~300ms` to `<15ms` (`v2.1.2`).
2. **Deferred Loading via `_LAZY_MAP`:** 30 top-level symbols resolve lazily via `__getattr__`, deferring `Rich`, `Tqdm`, and `Psutil` until invoked.
3. **Resilience & Contracts Built In:** Includes `CheckpointManager`, `Condition`, `For`, `Parallel`, `Background`, `TaskTimer`, `ResourceMonitor`, `PipelineContext` (`TypedDict` contracts), `v2.1.3` user-frame traceback isolation, and `v2.1.4` Process-to-Thread fallback.
4. **Honest Scope Limits:** Built for single-node, microservice, and edge workloads—not multi-cluster Kubernetes scheduling—and `PRAGMA synchronous=OFF` trades power-loss disk sync for `<15ms` speed.

---

**How do you decide when a Python `cron` script has outgrown `try/except` and needs a real orchestrator?** Drop your thoughts below!

**Explore the source code & 30 example suites:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) *(Author: [wisrovi.dev](https://wisrovi.dev))*
