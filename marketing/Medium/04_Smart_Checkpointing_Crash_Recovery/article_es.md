# Nunca reinicies un pipeline de 2 horas desde el paso 1: CheckpointManager en wpipe

## Inmersión Arquitectónica

Cuando el paso 9 de un ETL o scraping falla a las 3 AM, reiniciar desde el paso 1 desperdicia tiempo y cuotas de API.

### El Dilema de Ingeniería
Los scripts estándar guardan el estado intermedio solo en RAM, perdiéndolo todo ante una excepción o caída.

### Plano de Implementación
CheckpointManager persiste checkpoints por paso —tolerando objetos no serializables y referencias circulares— para reanudar exactamente donde quedó.

```python
from wpipe import CheckpointManager, Pipeline

ckpt = CheckpointManager(checkpoint_dir="./checkpoints")
pipe = Pipeline(pipeline_name="resumable_etl")
# Persist and resume state across executions
```

### Trade-offs y Límites
Requiere que los pasos devuelvan deltas de contexto consistentes para reanudación determinista.

### Conclusiones Clave
1. Suite dedicada en examples/10_checkpointing incluida en el repositorio.
2. Serialización resiliente ante objetos no serializables.
3. Integración directa con el tracking en SQLite.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
