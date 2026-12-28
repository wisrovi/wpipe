🧵 1/3 Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe

Cuando el paso 9 de un ETL o scraping falla a las 3 AM, reiniciar desde el paso 1 desperdicia tiempo y cuotas de API.

---
2/3 CheckpointManager persiste checkpoints por paso —tolerando objetos no serializables y referencias circulares— para reanudar exactamente donde quedó.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

---
3/3 Código abierto MIT · CheckpointManager · examples/10_checkpointing
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #DataEngineering #ETL #Resilience #WisroviSuite
