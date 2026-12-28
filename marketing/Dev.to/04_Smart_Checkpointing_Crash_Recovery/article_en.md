---
title: "Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe"
published: false
tags:
  - python
  - etl
  - reliability
  - opensource
---

# Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe

When step 9 of a long ETL or scraping job fails at 3 AM, restarting from step 1 wastes time and API quotas.

```bash
pip install wpipe
```

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

### Why this matters
- Dedicated examples/10_checkpointing suite included in the repository.
- Resilient serialization against non-pickleable objects.
- Seamless integration with SQLite tracking.
- Verified metric: `CheckpointManager · examples/10_checkpointing`

Repository: https://github.com/wisrovi/wpipe
