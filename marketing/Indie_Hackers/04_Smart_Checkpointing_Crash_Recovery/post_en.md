# Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe

Hey builders! 👋

Standard Python scripts keep intermediate state purely in RAM, losing everything on an unhandled exception or SIGTERM. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
