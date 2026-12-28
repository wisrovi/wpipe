# Deja de pegar scripts con cron: pipelines code-first en Python con wpipe

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar.

Los scripts lineales carecen de trazabilidad, límites de pasos y contratos de contexto, mientras que Airflow es excesivo para servicios embebidos. wpipe v2.2.0 modela flujos como funciones Python puras decoradas con @step dentro de un orquestador Pipeline con carga perezosa.

Capacidades verificadas (Día 01):
- Python puro >=3.9 bajo licencia MIT y sin necesidad de broker externo.
- Lazy loading mediante _LAZY_MAP para diferir módulos pesados hasta su uso.
- Flujo predecible de contexto entre cada @step decorado.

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

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #OpenSource #SoftwareArchitecture #DataEngineering #WisroviSuite
