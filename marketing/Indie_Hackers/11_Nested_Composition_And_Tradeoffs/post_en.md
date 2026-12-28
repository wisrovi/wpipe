# Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)

Hey builders! 👋

Monolithic 50-step pipelines become hard to reuse across teams, yet blind nesting of trivial micro-steps adds overhead. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
