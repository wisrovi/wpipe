🧵 1/3 Condition, For, Parallel & Background: 4 composable blocks inside wpipe

Real workflows are never just A -> B -> C; they branch, loop, fan out, and fire background jobs.

---
2/3 wpipe exports composable control blocks (Condition, For, Parallel, Background) directly from the top-level package.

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

---
3/3 MIT Open Source · 4 native control-flow blocks · 30 example directories
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #WorkflowAutomation #CleanCode #OpenSource #WisroviSuite
