# Try wpipe in 10 seconds: YAML configs, events, alerts & 109 verified tests

Ready to replace fragile cron scripts with deterministic Python pipelines in under 10 seconds?

Evaluating a new orchestrator usually takes half a day of Docker Compose setup. Install wpipe with a single command, load YAML configs, attach pre/post hooks and alerts, and ship to production.

Key verified capabilities (Dia 12):
- pip install wpipe — Python >=3.9, MIT license.
- YAML configuration, events/hooks, and metric-based alerts included.
- Transparent QA: 109 pytest cases passing in current global audit.

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #OpenSource #DevOps #Quickstart #WisroviSuite
