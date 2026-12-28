🧵 1/3 Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)

Los sub-pipelines reutilizables mantienen limpio el código—siempre que conozcas cuándo importa el overhead de composición.

---
2/3 NestedPipelineStep permite componer sub-pipelines; nuestro propio phase2_benchmarks.py demuestra que conviene envolver bloques reales y no lambdas vacías.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

---
3/3 Código abierto MIT · NestedPipelineStep · 9 nested examples
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #SoftwareArchitecture #Engineering #Benchmarks #WisroviSuite
