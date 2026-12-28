# Try wpipe in 10 seconds: YAML configs, events, alerts & 109 verified tests

## Architectural Deep Dive

Ready to replace fragile cron scripts with deterministic Python pipelines in under 10 seconds?

### The Engineering Dilemma
Evaluating a new orchestrator usually takes half a day of Docker Compose setup.

### Implementation Blueprint
Install wpipe with a single command, load YAML configs, attach pre/post hooks and alerts, and ship to production.

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

### Trade-offs & Limits
25 tests in the global environment failed (primarily async tests needing pytest-asyncio); tracked openly in QA report.

### Key Takeaways
1. pip install wpipe — Python >=3.9, MIT license.
2. YAML configuration, events/hooks, and metric-based alerts included.
3. Transparent QA: 109 pytest cases passing in current global audit.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
