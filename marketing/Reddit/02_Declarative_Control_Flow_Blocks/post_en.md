**Title:** [P] Condition, For, Parallel & Background: 4 composable blocks inside wpipe

Real workflows are never just A -> B -> C; they branch, loop, fan out, and fire background jobs.

Hardcoding if/else trees and ad-hoc threads inside business logic makes pipelines impossible to test or inspect.

**How wpipe approaches this:**
1. Condition routes execution paths dynamically from context expressions.
2. For provides bounded loop execution with explicit stop validation.
3. Background runs fire-and-forget tasks without blocking the main pipeline.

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

**Honest limitation:** Complex nested loops should use For with explicit bounds to avoid runaway iterations.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
