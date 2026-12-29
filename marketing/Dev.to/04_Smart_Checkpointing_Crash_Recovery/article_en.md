---
title: "Never restart a 2-hour Python pipeline from step 1: crash recovery with CheckpointManager"
published: false
tags:
  - python
  - dataengineering
  - etl
  - opensource
---

When step 9 of a 2-hour ETL, web-scraping, or ML preprocessing job fails at 3 AM, keeping intermediate state only in RAM forces you to start over—wasting compute time and API quotas.

## The Solution (`wpipe` v2.2.0, MIT)

`CheckpointManager` persists step-level execution checkpoints to SQLite using `object_to_dict()` with `_seen` circular-reference cycle detection, pairing cleanly with `Pipeline(tracking_db=...)` without Redis or Celery.

### Install

```bash
pip install wpipe
```

### Runnable Example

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

## 4 Architectural Differentiators

1. **Dedicated `examples/10_checkpointing` suite:** Includes runnable checkpointing, recovery, and stats examples ready to adapt.
2. **Cycle-safe normalization (`object_to_dict`):** Handles dataclasses, Pydantic models, `__dict__` objects, and circular references via `_seen` tracking.
3. **Explicit `status="success"` filtering:** `get_last_checkpoint()` queries only `status="success"` checkpoints so failed or partial runs never masquerade as completed steps.
4. **Honest JSON & scope boundaries:** `save_checkpoint()` serializes normalized dicts with `json.dumps()` (raw locks, sockets, and file handles cannot be serialized), and `wpipe` targets single-node pipelines rather than distributed multi-server DAGs.

How are you persisting intermediate pipeline state for crash recovery in Python?

**Repository (MIT, 30 example suites):** https://github.com/wisrovi/wpipe
