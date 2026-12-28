---
title: "Stop gluing cron scripts together: code-first Python pipelines with wpipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - pipeline
---

# Stop gluing cron scripts together: code-first Python pipelines with wpipe

Most Python automations start as a 30-line script and quietly turn into unmaintainable spaghetti.

```bash
pip install wpipe
```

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

### Why this matters
- Pure Python >=3.9 with MIT license and zero external broker required.
- Lazy loading via _LAZY_MAP defers heavy UI/metrics modules until used.
- Predictable dictionary/context flow across every decorated @step.
- Verified metric: `30 lazy-loaded symbols · MIT · Python >=3.9`

Repository: https://github.com/wisrovi/wpipe
