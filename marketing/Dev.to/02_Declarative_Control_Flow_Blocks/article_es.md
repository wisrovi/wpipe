---
title: "Condition, For, Parallel y Background: 4 bloques componibles en wpipe"
published: false
tags:
  - python
  - workflow
  - automation
  - spanish
---

# Condition, For, Parallel y Background: 4 bloques componibles en wpipe

Los flujos reales nunca son solo A -> B -> C; se ramifican, iteran, paralelizan y lanzan tareas en segundo plano.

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

### Por qué marca la diferencia
- Condition enruta ramas dinámicamente según expresiones del contexto.
- For ofrece bucles acotados con validación explícita de parada.
- Background ejecuta tareas fire-and-forget sin bloquear el flujo principal.
- Métrica verificada: `4 native control-flow blocks · 30 example directories`

Repositorio: https://github.com/wisrovi/wpipe
