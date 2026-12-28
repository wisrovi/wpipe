---
title: "Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe"
published: false
tags:
  - python
  - etl
  - reliability
  - spanish
---

# Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe

Cuando el paso 9 de un ETL o scraping falla a las 3 AM, reiniciar desde el paso 1 desperdicia tiempo y cuotas de API.

```bash
pip install wpipe
```

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

### Por qué marca la diferencia
- Suite dedicada en examples/10_checkpointing incluida en el repositorio.
- Serialización resiliente ante objetos no serializables.
- Integración directa con el tracking en SQLite.
- Métrica verificada: `CheckpointManager · examples/10_checkpointing`

Repositorio: https://github.com/wisrovi/wpipe
