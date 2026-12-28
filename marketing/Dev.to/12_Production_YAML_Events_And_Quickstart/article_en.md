---
title: "Try wpipe in 10 seconds: YAML configs, events, alerts & 109 verified tests"
published: false
tags:
  - python
  - opensource
  - devops
  - quickstart
---

# Try wpipe in 10 seconds: YAML configs, events, alerts & 109 verified tests

Ready to replace fragile cron scripts with deterministic Python pipelines in under 10 seconds?

```bash
pip install wpipe
```

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

### Why this matters
- pip install wpipe — Python >=3.9, MIT license.
- YAML configuration, events/hooks, and metric-based alerts included.
- Transparent QA: 109 pytest cases passing in current global audit.
- Verified metric: `pip install wpipe · 109 passed pytest · 30 example suites`

Repository: https://github.com/wisrovi/wpipe
