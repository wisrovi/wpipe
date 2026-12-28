---
title: "Deja de pegar scripts con cron: pipelines code-first en Python con wpipe"
published: false
tags:
  - python
  - opensource
  - architecture
  - spanish
---

# Deja de pegar scripts con cron: pipelines code-first en Python con wpipe

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar.

```bash
pip install wpipe
```

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"items": [1, 2, 3]}

@step(name="transform")
def transform(ctx):
    return {"total": sum(ctx["items"])}

pipe = Pipeline(pipeline_name="etl_core")
pipe.set_steps([extract, transform])
print(pipe.run({}))
```

### Por qué marca la diferencia
- Python puro >=3.9 bajo licencia MIT y sin necesidad de broker externo.
- Lazy loading mediante _LAZY_MAP para diferir módulos pesados hasta su uso.
- Flujo predecible de contexto entre cada @step decorado.
- Métrica verificada: `30 lazy-loaded symbols · MIT · Python >=3.9`

Repositorio: https://github.com/wisrovi/wpipe
