Stop gluing cron scripts together.

Most Python automations start as a 30-line script and quietly turn into unmaintainable spaghetti—while spinning up Airflow or Celery + Redis is overkill for embedded services and microservices.

With wpipe v2.2.0 (Python >=3.9, MIT license), you get code-first orchestration with zero external message broker required:

• Lazy-loaded architecture (_LAZY_MAP defers heavy UI/metrics modules like Rich, Tqdm, and Psutil until used)
• Thread-safe SQLite WAL connection pooling (documented drop from ~300ms to <15ms execution overhead in v2.1.2)
• Verified dict-context propagation across @step functions (with CheckpointManager & Condition/Parallel blocks built in)

Minimal verified example:

from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"items": [1, 2, 3]}

@step(name="transform")
def transform(ctx):
    return {"total": sum(ctx["items"])}

pipe = Pipeline(pipeline_name="etl_core")
pipe.set_steps([extract, transform])
print(pipe.run({}))
# -> {'_pipeline_start_time': '...', 'items': [1, 2, 3], 'total': 6}

Swipe through the attached 7-slide technical guide for the architecture breakdown, trade-offs (single-node/embedded focus vs. multi-cluster Kubernetes), and benchmarks.

Where do you draw the line between a plain cron script and a full distributed orchestrator in your Python services?

Try it in 10 seconds: pip install wpipe
Explore the code & 30 example suites: https://github.com/wisrovi/wpipe
More engineering notes: https://wisrovi.dev

#Python #OpenSource #SoftwareArchitecture #DataEngineering #WisroviSuite
