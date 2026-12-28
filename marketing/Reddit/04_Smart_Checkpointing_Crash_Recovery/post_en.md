**Title:** [P] Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe

When step 9 of a long ETL or scraping job fails at 3 AM, restarting from step 1 wastes time and API quotas.

Standard Python scripts keep intermediate state purely in RAM, losing everything on an unhandled exception or SIGTERM.

**How wpipe approaches this:**
1. Dedicated examples/10_checkpointing suite included in the repository.
2. Resilient serialization against non-pickleable objects.
3. Seamless integration with SQLite tracking.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

**Honest limitation:** Requires step outputs to be meaningful dict/context deltas for deterministic resume.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
