---
title: "Condition, For, Parallel & Background: 4 composable blocks inside wpipe"
published: false
tags:
  - python
  - workflow
  - automation
  - opensource
---

# Condition, For, Parallel & Background: 4 composable blocks inside wpipe

Real workflows are never just A -> B -> C; they branch, loop, fan out, and fire background jobs.

```bash
pip install wpipe
```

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

### Why this matters
- Condition routes execution paths dynamically from context expressions.
- For provides bounded loop execution with explicit stop validation.
- Background runs fire-and-forget tasks without blocking the main pipeline.
- Verified metric: `4 native control-flow blocks · 30 example directories`

Repository: https://github.com/wisrovi/wpipe
