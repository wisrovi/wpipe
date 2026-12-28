# Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe

¡Hola builders! 👋

Los scripts estándar guardan el estado intermedio solo en RAM, perdiéndolo todo ante una excepción o caída. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
