**Title:** [P] WPipe v2.2.0: Separating Python workflow control flow (Condition, For, Parallel, Background) from business steps

Real workflows rarely stay `A -> B -> C`. Hardcoding nested `if/else` trees, loops, and manual `threading.Thread` calls inside business functions makes pipelines hard to test and inspect.

In **wpipe** (`Python >=3.9`, MIT), four composable control-flow blocks are exported at top-level (`wpipe/pipe/components/logic_blocks.py`) so `@step` functions remain decoupled:

1. **`Condition(expression, branch_true, branch_false)`:** Routes execution dynamically against context expressions.
2. **`For`:** Bounded loop execution with explicit stop validation (`examples/21_for/`).
3. **`Parallel` & `ParallelExecutor`:** Concurrent execution (`3.9x` I/O speedup `2.00s -> 0.51s` in `examples/20_benchmarks/phase2_benchmarks.py`) with automatic Process-to-Thread fallback in `v2.1.4` for non-pickleable contexts.
4. **`Background`:** Non-blocking fire-and-forget tasks.

Minimal verified example (`pip install wpipe`):

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"decision": "approved"}

@step(name="reject")
def reject(ctx):
    return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
print(res)
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}
```

**Honest limitations & trade-offs:**
- Always pair `For` loops with explicit stop conditions to avoid runaway iterations.
- The `v2.1.4` Process-to-Thread fallback prevents `Can't pickle` crashes, but unpickleable CPU-bound tasks remain subject to the Python GIL.
- Built for single-node/embedded workflows rather than multi-cluster Kubernetes scheduling.

How do you keep branching and background tasks testable in your Python pipelines? Feedback welcome: https://github.com/wisrovi/wpipe
