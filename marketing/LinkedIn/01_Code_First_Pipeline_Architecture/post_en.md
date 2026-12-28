# Stop gluing cron scripts together: code-first Python pipelines with wpipe

Most Python automations start as a 30-line script and quietly turn into unmaintainable spaghetti.

Linear scripts lack state tracking, step boundaries, and structured context passing, while Airflow is overkill for embedded services. wpipe v2.2.0 models workflows as pure Python functions decorated with @step inside a Pipeline orchestrator with lazy-loaded modules.

Key verified capabilities (Dia 01):
- Pure Python >=3.9 with MIT license and zero external broker required.
- Lazy loading via _LAZY_MAP defers heavy UI/metrics modules until used.
- Predictable dictionary/context flow across every decorated @step.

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

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #OpenSource #SoftwareArchitecture #DataEngineering #WisroviSuite
