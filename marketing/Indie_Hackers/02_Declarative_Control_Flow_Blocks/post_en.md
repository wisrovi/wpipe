# Why I built 4 composable control-flow blocks into `wpipe` instead of spinning up Redis + Celery

Hey builders! 👋

When you're shipping an MVP or a micro-SaaS backend in Python, workflow logic always starts clean—and then turns into nested `if/else` trees, manual `threading`, and `try/except` spaghetti that's painful to test.

The usual advice is "just add Redis + Celery + Postgres" (or Airflow). For a single-node product, that operational tax—extra containers, brokers, queues, and monitoring—slows shipping way down.

## What I built in `wpipe` (v2.2.0, MIT)

I exported four composable control-flow blocks directly from the top-level package—`Condition`, `For`, `Parallel`, and `Background`—backed by an embedded thread-safe SQLite WAL pool (`~300ms -> <15ms` execution overhead in `v2.1.2`) so your pipeline topology stays separate from your business steps:

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"status": "approved"}

@step(name="review")
def review(ctx):
    return {"status": "manual_review"}

pipe = Pipeline(pipeline_name="control_flow")
pipe.set_steps([
    score,
    Condition("score > 0.8", branch_true=[approve], branch_false=[review]),
])
print(pipe.run({}))
```

## Key lesson & honest trade-off

- **What works well:** Unit-testing `score`, `approve`, and `review` individually as plain functions while keeping branching declarative.
- **Where it stops:** `wpipe` is intentionally single-node and embedded (`Python >=3.9`, bounded `For` loops). If you need distributed multi-worker scheduling across servers, Celery or Airflow is still the right tool.

Try it in 10s: `pip install wpipe`

How are you handling branching and background tasks in your Python side projects without over-engineering the stack?

Repo (MIT): https://github.com/wisrovi/wpipe
