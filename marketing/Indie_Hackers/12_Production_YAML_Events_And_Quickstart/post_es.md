# Prueba wpipe en 10 segundos: config YAML, eventos, alertas y 109 tests verificados

¡Hola builders! 👋

Evaluar un nuevo orquestador suele llevar medio día configurando Docker Compose. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
