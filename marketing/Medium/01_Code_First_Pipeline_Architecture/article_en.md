# Stop gluing cron scripts together: code-first Python pipelines with wpipe

## Architectural Deep Dive

Most Python automations start as a 30-line script and quietly turn into unmaintainable spaghetti.

### The Engineering Dilemma
Linear scripts lack state tracking, step boundaries, and structured context passing, while Airflow is overkill for embedded services.

### Implementation Blueprint
wpipe v2.2.0 models workflows as pure Python functions decorated with @step inside a Pipeline orchestrator with lazy-loaded modules.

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

### Trade-offs & Limits
Designed for single-node/embedded orchestration, not multi-cluster Kubernetes scheduling like Airflow.

### Key Takeaways
1. Pure Python >=3.9 with MIT license and zero external broker required.
2. Lazy loading via _LAZY_MAP defers heavy UI/metrics modules until used.
3. Predictable dictionary/context flow across every decorated @step.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
