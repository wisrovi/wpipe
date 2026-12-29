**Title:** [P] Never restart a 2-hour Python pipeline from step 1: SQLite checkpointing with CheckpointManager (`wpipe` v2.2.0, MIT)

When step 9 of an ETL, web-scraping, or ML preprocessing job fails at 3 AM, keeping intermediate state only in RAM forces you to restart from step 1—wasting compute and API quotas.

Instead of pulling in Redis or Celery just to persist step state, I built a lightweight `CheckpointManager` into `wpipe` backed by local SQLite.

**Three architectural details:**
1. **Cycle-safe normalization (`object_to_dict`):** Normalizes dataclasses, Pydantic models, and `__dict__` objects while tracking `_seen` references to avoid circular-reference crashes.
2. **Explicit `status="success"` filtering:** `get_last_checkpoint()` only returns checkpoints saved with `status="success"`, preventing partial or failed runs from being treated as completed steps.
3. **Dedicated `examples/10_checkpointing` suite:** Includes runnable checkpointing, recovery, and stats examples ready to inspect.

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
```

**Honest limitations:**
- `save_checkpoint()` serializes normalized dicts via `json.dumps()`, so raw OS locks, sockets, or open file handles cannot be persisted.
- `wpipe` targets single-node pipelines, not distributed multi-server DAGs.

How are you handling crash recovery and step-level persistence in single-node Python pipelines without heavyweight orchestrators?

Repo (MIT, 30 example suites): https://github.com/wisrovi/wpipe
