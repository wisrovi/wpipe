🧵 1/3 Stop gluing cron scripts together: code-first Python pipelines with wpipe

Most Python automations start as a 30-line script and quietly turn into unmaintainable spaghetti.

---
2/3 wpipe v2.2.0 models workflows as pure Python functions decorated with @step inside a Pipeline orchestrator with lazy-loaded modules.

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

---
3/3 MIT Open Source · 30 lazy-loaded symbols · MIT · Python >=3.9
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #OpenSource #SoftwareArchitecture #DataEngineering #WisroviSuite
