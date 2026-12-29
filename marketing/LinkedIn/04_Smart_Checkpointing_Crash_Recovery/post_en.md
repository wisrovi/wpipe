Never restart a 2-hour Python pipeline from step 1 after a crash at step 9

When a long ETL, scraping, or ML preprocessing job fails mid-run, keeping intermediate state only in RAM forces you to start over—wasting compute time and API quotas.

In wpipe (v2.2.0, MIT), CheckpointManager persists step-level execution checkpoints to SQLite using object_to_dict() with cycle detection for circular references, so you can inspect and resume failed runs cleanly:

from wpipe import CheckpointManager

ckpt = CheckpointManager(db_path="checkpoints.db")
ckpt.save_checkpoint("etl_run_1", 3, "transform", "success", {"rows": 500})
last = ckpt.get_last_checkpoint("etl_run_1")

Three verified benefits for Data & ML engineers:
1. Step-level SQLite checkpointing backed by the dedicated examples/10_checkpointing suite.
2. Safe dictionary normalization via object_to_dict() that handles circular object references via _seen tracking.
3. Seamless pairing with Pipeline(tracking_db=...) and SQLite WAL mode without external Redis or Celery queues.

Honest engineering trade-off: save_checkpoint() serializes normalized dictionaries with json.dumps(), so custom objects with __dict__, dataclasses, or circular references work smoothly, whereas raw locks or open file handles still cannot be JSON-serialized.

Swipe through the 7-slide technical guide below for the checkpoint recovery architecture and trade-offs.

How are you persisting intermediate pipeline state for crash recovery in Python?

Try it in 10s: pip install wpipe
GitHub (MIT): https://github.com/wisrovi/wpipe

#Python #DataEngineering #ETL #Resilience #WisroviSuite
