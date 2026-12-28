🧵 1/3 Condition, For, Parallel y Background: 4 bloques componibles en wpipe

Los flujos reales nunca son solo A -> B -> C; se ramifican, iteran, paralelizan y lanzan tareas en segundo plano.

---
2/3 wpipe exporta bloques de control componibles (Condition, For, Parallel, Background) directamente desde el paquete principal.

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
3/3 Código abierto MIT · 4 native control-flow blocks · 30 example directories
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #WorkflowAutomation #CleanCode #OpenSource #WisroviSuite
