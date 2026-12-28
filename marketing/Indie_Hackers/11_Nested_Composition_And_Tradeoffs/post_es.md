# Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)

¡Hola builders! 👋

Los pipelines monolíticos de 50 pasos son difíciles de reutilizar, pero anidar micro-pasos triviales añade overhead. En lugar de levantar Redis + Celery + Postgres para un MVP o microservicio, integré esto en `wpipe`:

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

¿Cómo gestionáis la orquestación ligera de flujos en vuestros proyectos?

Repo: https://github.com/wisrovi/wpipe
