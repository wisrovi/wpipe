# Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe

## Architectural Deep Dive

When step 9 of a long ETL or scraping job fails at 3 AM, restarting from step 1 wastes time and API quotas.

### The Engineering Dilemma
Standard Python scripts keep intermediate state purely in RAM, losing everything on an unhandled exception or SIGTERM.

### Implementation Blueprint
CheckpointManager persists step checkpoints safely—handling non-serializable objects and circular references—so pipelines resume cleanly.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

### Trade-offs & Limits
Requires step outputs to be meaningful dict/context deltas for deterministic resume.

### Key Takeaways
1. Dedicated examples/10_checkpointing suite included in the repository.
2. Resilient serialization against non-pickleable objects.
3. Seamless integration with SQLite tracking.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
