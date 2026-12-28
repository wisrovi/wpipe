# Condition, For, Parallel & Background: 4 composable blocks inside wpipe

Real workflows are never just A -> B -> C; they branch, loop, fan out, and fire background jobs.

Hardcoding if/else trees and ad-hoc threads inside business logic makes pipelines impossible to test or inspect. wpipe exports composable control blocks (Condition, For, Parallel, Background) directly from the top-level package.

Key verified capabilities (Dia 02):
- Condition routes execution paths dynamically from context expressions.
- For provides bounded loop execution with explicit stop validation.
- Background runs fire-and-forget tasks without blocking the main pipeline.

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

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #WorkflowAutomation #CleanCode #OpenSource #WisroviSuite
