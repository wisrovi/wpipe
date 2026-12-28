# Deja de pegar scripts con cron: pipelines code-first en Python con wpipe

## Inmersión Arquitectónica

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar.

### El Dilema de Ingeniería
Los scripts lineales carecen de trazabilidad, límites de pasos y contratos de contexto, mientras que Airflow es excesivo para servicios embebidos.

### Plano de Implementación
wpipe v2.2.0 modela flujos como funciones Python puras decoradas con @step dentro de un orquestador Pipeline con carga perezosa.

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

### Trade-offs y Límites
Diseñado para orquestación embebida/single-node, no para scheduling multi-clúster en Kubernetes.

### Conclusiones Clave
1. Python puro >=3.9 bajo licencia MIT y sin necesidad de broker externo.
2. Lazy loading mediante _LAZY_MAP para diferir módulos pesados hasta su uso.
3. Flujo predecible de contexto entre cada @step decorado.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
