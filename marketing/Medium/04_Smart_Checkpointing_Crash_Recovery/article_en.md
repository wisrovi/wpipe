# Never Restart a 2-Hour Python Pipeline From Step 1: Crash Recovery with `CheckpointManager`

### How `wpipe` persists step-level state to SQLite with circular-reference cycle detection so long ETL and ML jobs recover cleanly without Redis or Celery

When step 9 of a 2-hour ETL, web-scraping, or ML preprocessing pipeline fails at 3 AM, restarting from step 1 wastes compute time, money, and external API quotas.

## 1. The Technical Problem: RAM-Only Intermediate State

Standard Python scripts hold intermediate step outputs purely in memory. An unhandled exception, OOM kill, or `SIGTERM` wipes out every completed step. Even if you don't use `wpipe`, resilient batch pipelines need three primitives:

1. **Per-step persistence:** Recording each completed step's output delta to durable local storage before advancing.
2. **Safe payload normalization:** Converting Python objects (including nested or self-referential structures) without crashing the serializer.
3. **Deterministic resume:** Querying the last `status="success"` checkpoint to skip already-completed work.

## 2. Architectural Decisions in `wpipe` (`v2.2.0`, MIT)

`wpipe` provides `CheckpointManager` backed by the same SQLite WAL ecosystem used for pipeline tracking—zero external Redis or Postgres cluster required:

- **`CheckpointManager(db_path=...)`:** Stores step order, step name, status (`"pending"`, `"running"`, `"success"`, `"failed"`), and serialized payload in SQLite.
- **`object_to_dict()` with `_seen` cycle detection:** Normalizes dataclasses, Pydantic models, and custom `__dict__` objects while guarding against circular object references (`wpipe/util/transform.py`).
- **Explicit status filtering:** `get_last_checkpoint(pipeline_id)` queries `status="success"` checkpoints so failed or partial steps never masquerade as completed checkpoints.

## 3. Implementation: Runnable Python Example

```python
from wpipe import CheckpointManager, Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"rows": 500}

pipe = Pipeline(pipeline_name="resumable_etl", tracking_db="checkpoints.db")
pipe.set_steps([extract])
result = pipe.run({})

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint(
    pipeline_id="etl_run_1",
    step_order=1,
    step_name="extract",
    status="success",
    data={"rows": result["rows"]},
)
last = ckpt.get_last_checkpoint("etl_run_1")
print(last)
```

## 4. Verified Results & Ecosystem

- **Dedicated example suite (`examples/10_checkpointing`):** Includes runnable checkpointing, recovery, and stats patterns ready to copy into production jobs.
- **Zero external broker ops:** Pairs `CheckpointManager` with SQLite WAL (`wsqlite>=0.1.0`, `Python >=3.9`) on single-node deployments.

## 5. Honest Trade-offs & Serialization Limits

- **JSON serialization boundary:** `save_checkpoint()` calls `json.dumps()` after `object_to_dict()`. While dicts, dataclasses, Pydantic models, and circular references serialize cleanly, raw thread locks, open sockets, and file handles still cannot be JSON-serialized.
- **Idempotent step outputs required:** Deterministic recovery assumes your `@step` functions return meaningful dictionary deltas rather than relying on hidden global side effects.
- **Single-node scope:** `wpipe` targets embedded/single-node Python services; for distributed multi-server DAGs, Airflow or Celery remains appropriate.

## 6. Conclusions

Resilient pipelines don't require enterprise cluster infrastructure. Persisting clean dictionary deltas per step lets you recover from 3 AM failures in seconds.

Try it in 10 seconds: `pip install wpipe`

How are you persisting intermediate pipeline state for crash recovery in your Python workflows?

**Resources:**
- Source code & `examples/10_checkpointing` (MIT, 30 suites): [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
