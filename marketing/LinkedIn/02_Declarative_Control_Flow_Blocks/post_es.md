# Condition, For, Parallel y Background: 4 bloques componibles en wpipe

Los flujos reales nunca son solo A -> B -> C; se ramifican, iteran, paralelizan y lanzan tareas en segundo plano.

Mezclar árboles if/else y threads manuales dentro de la lógica de negocio hace que el flujo sea imposible de testear. wpipe exporta bloques de control componibles (Condition, For, Parallel, Background) directamente desde el paquete principal.

Capacidades verificadas (Día 02):
- Condition enruta ramas dinámicamente según expresiones del contexto.
- For ofrece bucles acotados con validación explícita de parada.
- Background ejecuta tareas fire-and-forget sin bloquear el flujo principal.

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

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #WorkflowAutomation #CleanCode #OpenSource #WisroviSuite
