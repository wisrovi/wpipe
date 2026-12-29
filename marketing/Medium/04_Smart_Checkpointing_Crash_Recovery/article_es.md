# Nunca Vuelvas a Reiniciar un Pipeline de 2 Horas Desde el Paso 1: Recuperación ante Caídas con `CheckpointManager`

### Cómo `wpipe` persiste el estado por paso en SQLite con detección de ciclos en referencias circulares para que tus jobs ETL y ML se recuperen sin Redis ni Celery

Cuando el paso 9 de un pipeline ETL, de web-scraping o de preprocesamiento ML de 2 horas falla a las 3 de la mañana, reiniciar desde el paso 1 desperdicia cómputo, dinero y cuotas de APIs externas.

## 1. El Problema Técnico: Estado Intermedio Solo en RAM

Los scripts Python estándar mantienen las salidas intermedias únicamente en memoria. Una excepción no controlada, un OOM kill o un `SIGTERM` borran todos los pasos ya completados. Incluso si no usas `wpipe`, los pipelines batch resilientes necesitan tres primitivas:

1. **Persistencia por paso:** Guardar el delta de salida de cada paso completado en almacenamiento local durable antes de avanzar.
2. **Normalización segura de payloads:** Convertir objetos Python (incluidas estructuras anidadas o autorreferenciales) sin romper el serializador.
3. **Reanudación determinista:** Consultar el último checkpoint con `status="success"` para saltar el trabajo ya completado.

## 2. Decisiones Arquitectónicas en `wpipe` (`v2.2.0`, MIT)

`wpipe` incorpora `CheckpointManager` sobre el mismo ecosistema SQLite WAL usado para tracking de pipelines, sin requerir Redis ni Postgres externos:

- **`CheckpointManager(db_path=...)`:** Guarda orden de paso, nombre, estado (`"pending"`, `"running"`, `"success"`, `"failed"`) y payload serializado en SQLite.
- **`object_to_dict()` con detección de ciclos `_seen`:** Normaliza dataclasses, modelos Pydantic y objetos con `__dict__`, protegiendo contra referencias circulares (`wpipe/util/transform.py`).
- **Filtrado explícito por estado:** `get_last_checkpoint(pipeline_id)` consulta únicamente checkpoints `status="success"` para que pasos fallidos o parciales nunca se confundan con pasos completados.

## 3. Implementación: Ejemplo Python Ejecutable

```python
from wpipe import CheckpointManager, Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"rows": 500}

pipe = Pipeline(pipeline_name="resumable_etl", tracking_db="checkpoints.db")
pipe.set_steps([extract])
result = pipe.run({})

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint(
    pipeline_id="etl_run_1",
    step_order=1,
    step_name="extract",
    status="success",
    data={"rows": result["rows"]},
)
last = ckpt.get_last_checkpoint("etl_run_1")
print(last)
```

## 4. Resultados Verificados y Ecosistema

- **Suite dedicada de ejemplos (`examples/10_checkpointing`):** Incluye patrones ejecutables de checkpointing, recuperación y estadísticas listos para producción.
- **Cero brokers externos:** Combina `CheckpointManager` con SQLite WAL (`wsqlite>=0.1.0`, `Python >=3.9`) en despliegues single-node.

## 5. Trade-offs Honestos y Límites de Serialización

- **Límite de serialización JSON:** `save_checkpoint()` ejecuta `json.dumps()` tras `object_to_dict()`. Diccionarios, dataclasses, modelos Pydantic y referencias circulares se serializan sin problema, pero locks de hilo, sockets abiertos o manejadores de archivo siguen sin poder serializarse en JSON.
- **Pasos con salidas idempotentes:** La recuperación determinista asume que tus funciones `@step` devuelven deltas de diccionario significativos en lugar de depender de efectos secundarios globales ocultos.
- **Alcance single-node:** `wpipe` está pensado para servicios Python embebidos o en un solo nodo; para DAGs distribuidos entre múltiples servidores, Airflow o Celery siguen siendo la opción adecuada.

## 6. Conclusiones

Los pipelines resilientes no exigen infraestructura de clúster empresarial. Persistir deltas limpios de diccionario por paso permite recuperarte de fallos nocturnos en segundos.

Pruébalo en 10 segundos: `pip install wpipe`

¿Cómo estás persistiendo hoy el estado intermedio en tus flujos Python para recuperarte tras caídas?

**Recursos:**
- Código fuente y `examples/10_checkpointing` (MIT, 30 suites): [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
