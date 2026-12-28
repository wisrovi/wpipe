# Condition, For, Parallel y Background: 4 bloques componibles en wpipe

¡Hola builders! 👋

Mezclar árboles if/else y threads manuales dentro de la lógica de negocio hace que el flujo sea imposible de testear. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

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

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
