# Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)

Los sub-pipelines reutilizables mantienen limpio el código—siempre que conozcas cuándo importa el overhead de composición.

Los pipelines monolíticos de 50 pasos son difíciles de reutilizar, pero anidar micro-pasos triviales añade overhead. NestedPipelineStep permite componer sub-pipelines; nuestro propio phase2_benchmarks.py demuestra que conviene envolver bloques reales y no lambdas vacías.

Capacidades verificadas (Día 11):
- Reutilización modular limpia con NestedPipelineStep (examples/07_nested/).
- Transparencia total en benchmarks de examples/20_benchmarks/.
- Buena práctica: agrupar etapas de dominio con carga real.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SoftwareArchitecture #Engineering #Benchmarks #WisroviSuite
