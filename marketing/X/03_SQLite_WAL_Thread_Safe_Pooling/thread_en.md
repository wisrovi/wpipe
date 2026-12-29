🧵 1/3 OperationalError: database is locked.

Opening per-step SQLite connections in concurrent Python pipelines triggers lock contention and ~300ms commit overhead.

WPipe v2.2.0 cuts execution latency to <15ms with an RLock WAL pool & single final commit. 👇

---
2/3 Auto-tuned WAL, busy_timeout & atexit cleanup in 1 call:

from wpipe import Pipeline, step
@step(name="e")
def e(c): return {"ok": 1}
p = Pipeline(pipeline_name="t", tracking_db="r.db")
p.set_steps([e])
p.run({})

---
3/3 MIT · Python >=3.9 · PRAGMA synchronous=OFF trades OS power-loss durability for <15ms speed.

How do you avoid SQLite lock contention in Python?

Try in 10s: pip install wpipe
⭐ https://github.com/wisrovi/wpipe

#Python #SQLite #WisroviSuite
