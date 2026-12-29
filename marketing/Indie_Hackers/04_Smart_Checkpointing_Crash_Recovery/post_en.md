# Never restart a 2-hour Python job from step 1: SQLite crash recovery with `CheckpointManager`

When step 9 of an ETL, web-scraping, or ML preprocessing pipeline fails at 3 AM, keeping intermediate state only in RAM forces you to restart from step 1—wasting compute time and paid API quotas.

Most builders assume they have to spin up Redis or Celery just to persist step checkpoints.

## What we built in `wpipe` (v2.2.0, MIT)

We added `CheckpointManager` backed by local SQLite directly into `wpipe`:
- `object_to_dict()` normalizes dataclasses, Pydantic models, and `__dict__` objects with `_seen` circular-reference cycle detection.
- `get_last_checkpoint()` filters explicitly for `status="success"` so partial or failed runs never masquerade as completed steps.
- Dedicated `examples/10_checkpointing` suite ready to adapt.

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

## Honest lesson & scope

`save_checkpoint()` serializes normalized dicts with `json.dumps()`, so raw OS locks, sockets, or open file handles cannot be persisted, and `wpipe` is built for single-node pipelines rather than distributed multi-server DAGs.

How are you handling crash recovery in your single-node Python pipelines without over-engineering your stack?

GitHub (MIT, 30 example suites): https://github.com/wisrovi/wpipe
