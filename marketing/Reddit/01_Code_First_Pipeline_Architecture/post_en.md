**Title:** [P] WPipe v2.2.0: Code-first Python pipeline orchestration with SQLite WAL pooling (zero external broker)

Most of my Python automations start as a 30-line `cron` script and turn into spaghetti once they need state tracking, branching, or retries—while spinning up Airflow or Celery + Redis feels excessive for single-node services, FastAPI backends, or edge workers.

I built **wpipe** (`Python >=3.9`, MIT) to keep orchestration inside regular Python code without external message brokers:

1. **Lazy loading (`_LAZY_MAP`):** 30 top-level symbols resolve via `__getattr__`, deferring heavier UI/metrics modules (`Rich`, `Tqdm`, `Psutil`) until actually used.
2. **Thread-safe SQLite WAL pool:** Uses an `RLock` connection pool with `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, and `busy_timeout=60000`, which cut documented execution overhead from `~300ms` to `<15ms` in `v2.1.2`.
3. **Composable primitives & parallelism:** Exports `Pipeline`, `PipelineAsync`, `@step`, `Condition`, `For`, `Parallel`, `Background`, `CheckpointManager`, and `PipelineContext` (`TypedDict` contracts). In `examples/20_benchmarks/phase2_benchmarks.py`, `ParallelExecutor` (`max_workers=4`) measured a `3.9x` I/O-bound speedup (`2.00s` sequential vs. `0.51s` parallel).

Minimal verified example:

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

**Honest limitations & trade-offs:**
- Built for single-node/embedded orchestration, not multi-cluster Kubernetes scheduling like Airflow.
- `PRAGMA synchronous=OFF` trades power-loss disk-sync durability for `<15ms` local tracking speed.
- `NestedPipelineStep` adds measurable overhead on trivial no-op micro-steps, so it should only wrap meaningful stages.

Where do you draw the line between a `cron` script and a full distributed orchestrator? Feedback and architecture critiques are welcome: https://github.com/wisrovi/wpipe
