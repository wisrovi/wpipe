1/3 Never restart a 2-hour Python pipeline from step 1 at 3 AM.

Keeping intermediate state only in RAM loses everything when step 9 fails—wasting compute time and API quotas. 🧵

---
2/3 wpipe (v2.2.0, MIT) adds SQLite CheckpointManager:
- _seen cycle-safe object_to_dict()
- get_last_checkpoint() checks status="success"

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint("etl_1", 1, "extract", "success", {"rows": 500})

---
3/3 Single-node SQLite checkpointing (no Redis/Celery). Dedicated examples/10_checkpointing suite. How do you resume failed jobs?

Try in 10s: pip install wpipe
Repo (MIT): https://github.com/wisrovi/wpipe

#Python #DataEngineering #WisroviSuite
