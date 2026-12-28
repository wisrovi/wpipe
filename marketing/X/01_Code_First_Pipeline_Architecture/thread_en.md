🧵 1/3 Stop gluing cron scripts together.

Most Python automations start at 30 lines and turn into spaghetti—while Airflow or Celery + Redis is overkill for microservices & edge workers.

Meet WPipe v2.2.0: code-first orchestration with zero external broker. 👇

---
2/3 SQLite WAL (<15ms in v2.1.2) + 30 _LAZY_MAP symbols:

from wpipe import Pipeline, step
@step(name="extract")
def extract(c): return {"items": [1, 2, 3]}
Pipeline(pipeline_name="etl").set_steps([extract]).run({})
# {'_pipeline_start_time': '...', 'items': [1, 2, 3]}

---
3/3 MIT · Python >=3.9 · Single-node/embedded focus (not K8s clusters).

Where do you draw the line between cron and a full orchestrator?

Try in 10s: pip install wpipe
⭐ https://github.com/wisrovi/wpipe

#Python #OpenSource #WisroviSuite
