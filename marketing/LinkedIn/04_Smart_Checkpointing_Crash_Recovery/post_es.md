Nunca vuelvas a reiniciar un pipeline de 2 horas desde el paso 1 tras un fallo en el paso 9

Cuando un ETL largo, un scraping o un preprocesamiento ML falla a mitad de ejecución, mantener el estado intermedio solo en RAM te obliga a empezar de cero, desperdiciando cómputo y cuotas de API.

En wpipe (v2.2.0, MIT), CheckpointManager persiste checkpoints por paso en SQLite usando object_to_dict() con detección de ciclos para referencias circulares, permitiéndote inspeccionar y reanudar ejecuciones fallidas de forma limpia:

from wpipe import CheckpointManager

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint("etl_run_1", 3, "transform", "success", {"rows": 500})
last = ckpt.get_last_checkpoint("etl_run_1")

Tres beneficios verificados para ingenieros de Data y ML:
1. Checkpointing por paso en SQLite respaldado por la suite dedicada examples/10_checkpointing.
2. Normalización segura a diccionario vía object_to_dict() que gestiona referencias circulares mediante _seen.
3. Integración directa con Pipeline(tracking_db=...) y SQLite WAL sin colas externas de Redis o Celery.

Trade-off honesto de ingeniería: save_checkpoint() serializa los diccionarios normalizados con json.dumps(), por lo que objetos con __dict__, dataclasses o referencias circulares funcionan sin problema, mientras que locks de hilo o manejadores de archivo abiertos siguen sin ser serializables en JSON.

Desliza la guía técnica adjunta de 7 diapositivas para ver la arquitectura de recuperación y sus límites.

¿Cómo estás persistiendo el estado intermedio de tus pipelines en Python para recuperarte ante caídas?

Pruébalo en 10s: pip install wpipe
GitHub (MIT): https://github.com/wisrovi/wpipe

#Python #DataEngineering #ETL #Resilience #WisroviSuite
