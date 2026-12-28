# Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe

Cuando el paso 9 de un ETL o scraping falla a las 3 AM, reiniciar desde el paso 1 desperdicia tiempo y cuotas de API.

Los scripts estándar guardan el estado intermedio solo en RAM, perdiéndolo todo ante una excepción o caída. CheckpointManager persiste checkpoints por paso —tolerando objetos no serializables y referencias circulares— para reanudar exactamente donde quedó.

Capacidades verificadas (Día 04):
- Suite dedicada en examples/10_checkpointing incluida en el repositorio.
- Serialización resiliente ante objetos no serializables.
- Integración directa con el tracking en SQLite.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #DataEngineering #ETL #Resilience #WisroviSuite
