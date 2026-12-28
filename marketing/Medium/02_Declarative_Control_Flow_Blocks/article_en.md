# Condition, For, Parallel & Background: 4 composable blocks inside wpipe

## Architectural Deep Dive

Real workflows are never just A -> B -> C; they branch, loop, fan out, and fire background jobs.

### The Engineering Dilemma
Hardcoding if/else trees and ad-hoc threads inside business logic makes pipelines impossible to test or inspect.

### Implementation Blueprint
wpipe exports composable control blocks (Condition, For, Parallel, Background) directly from the top-level package.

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

### Trade-offs & Limits
Complex nested loops should use For with explicit bounds to avoid runaway iterations.

### Key Takeaways
1. Condition routes execution paths dynamically from context expressions.
2. For provides bounded loop execution with explicit stop validation.
3. Background runs fire-and-forget tasks without blocking the main pipeline.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
