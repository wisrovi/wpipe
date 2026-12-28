# Stop gluing cron scripts together: code-first Python pipelines with wpipe

Hey builders! 👋

Linear scripts lack state tracking, step boundaries, and structured context passing, while Airflow is overkill for embedded services. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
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
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
