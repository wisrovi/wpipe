# Never restart a 2-hour pipeline from step 1: CheckpointManager in wpipe

When step 9 of a long ETL or scraping job fails at 3 AM, restarting from step 1 wastes time and API quotas.

Standard Python scripts keep intermediate state purely in RAM, losing everything on an unhandled exception or SIGTERM. CheckpointManager persists step checkpoints safely—handling non-serializable objects and circular references—so pipelines resume cleanly.

Key verified capabilities (Dia 04):
- Dedicated examples/10_checkpointing suite included in the repository.
- Resilient serialization against non-pickleable objects.
- Seamless integration with SQLite tracking.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #DataEngineering #ETL #Resilience #WisroviSuite
