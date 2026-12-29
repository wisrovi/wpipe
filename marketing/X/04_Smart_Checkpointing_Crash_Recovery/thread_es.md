1/3 Nunca reinicies un pipeline Python de 2 horas desde el paso 1 a las 3 AM.

Guardar el estado solo en RAM lo pierde todo si falla el paso 9, desperdiciando cómputo y cuotas de API. 🧵

---
2/3 wpipe (v2.2.0, MIT) incluye CheckpointManager en SQLite:
- object_to_dict() con detección de ciclos _seen
- get_last_checkpoint() filtra status="success"

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint("etl_1", 1, "extract", "success", {"rows": 500})

---
3/3 Checkpointing en nodo único sin Redis ni Celery. Suite examples/10_checkpointing incluida. ¿Cómo reanudas tus jobs?

Pruébalo en 10s: pip install wpipe
Repo (MIT): https://github.com/wisrovi/wpipe

#Python #DataEngineering #WisroviSuite
