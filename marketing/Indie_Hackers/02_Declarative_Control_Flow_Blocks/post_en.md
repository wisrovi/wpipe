# Condition, For, Parallel & Background: 4 composable blocks inside wpipe

Hey builders! 👋

Hardcoding if/else trees and ad-hoc threads inside business logic makes pipelines impossible to test or inspect. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
from wpipe import Pipeline, Condition, Parallel, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

pipe = Pipeline(pipeline_name="control_flow")
pipe.set_steps([
    score,
    Condition("score > 0.8", true_steps=[], false_steps=[]),
])
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
