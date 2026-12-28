🧵 1/3 Deja de pegar scripts con cron: pipelines code-first en Python con wpipe

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar.

---
2/3 wpipe v2.2.0 modela flujos como funciones Python puras decoradas con @step dentro de un orquestador Pipeline con carga perezosa.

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

---
3/3 Código abierto MIT · 30 lazy-loaded symbols · MIT · Python >=3.9
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #OpenSource #SoftwareArchitecture #DataEngineering #WisroviSuite
