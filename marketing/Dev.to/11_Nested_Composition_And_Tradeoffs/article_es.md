---
title: "Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)"
published: false
tags:
  - python
  - architecture
  - benchmarks
  - spanish
---

# Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)

Los sub-pipelines reutilizables mantienen limpio el código—siempre que conozcas cuándo importa el overhead de composición.

```bash
pip install wpipe
```

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

### Por qué marca la diferencia
- Reutilización modular limpia con NestedPipelineStep (examples/07_nested/).
- Transparencia total en benchmarks de examples/20_benchmarks/.
- Buena práctica: agrupar etapas de dominio con carga real.
- Métrica verificada: `NestedPipelineStep · 9 nested examples`

Repositorio: https://github.com/wisrovi/wpipe
