# Por qué integré 4 bloques de control en `wpipe` en lugar de levantar Redis + Celery

¡Hola builders! 👋

Cuando lanzas un MVP o un backend micro-SaaS en Python, el flujo siempre empieza limpio… hasta que aparecen árboles `if/else` anidados, hilos manuales y `try/except` imposibles de testear.

El consejo habitual es "mete Redis + Celery + Postgres" (o Airflow). Para un producto en un solo nodo, ese impuesto operativo —contenedores extra, brokers, colas y monitorización— frena cada entrega.

## Qué construí en `wpipe` (v2.2.0, MIT)

Exporté cuatro bloques de control componibles directamente desde el paquete principal —`Condition`, `For`, `Parallel` y `Background`— respaldados por un pool SQLite WAL thread-safe (`~300ms -> <15ms` de latencia de ejecución en `v2.1.2`) para separar la topología del flujo de tu lógica de negocio:

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"status": "approved"}

@step(name="review")
def review(ctx):
    return {"status": "manual_review"}

pipe = Pipeline(pipeline_name="control_flow")
pipe.set_steps([
    score,
    Condition("score > 0.8", branch_true=[approve], branch_false=[review]),
])
print(pipe.run({}))
```

## Aprendizaje clave y trade-off honesto

- **Lo que funciona bien:** Testear `score`, `approve` y `review` de forma unitaria como funciones simples, manteniendo la ramificación declarativa.
- **Dónde se detiene:** `wpipe` es intencionadamente single-node y embebido (`Python >=3.9`, bucles `For` acotados). Si necesitas programación distribuida entre múltiples servidores, Celery o Airflow siguen siendo la herramienta adecuada.

Pruébalo en 10s: `pip install wpipe`

¿Cómo gestionáis las ramificaciones y tareas en segundo plano en vuestros proyectos Python sin sobredimensionar el stack?

Repo (MIT): https://github.com/wisrovi/wpipe
