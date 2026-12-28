# Pipelines anidados modulares en wpipe (y benchmarks honestos de overhead)

## Inmersión Arquitectónica

Los sub-pipelines reutilizables mantienen limpio el código—siempre que conozcas cuándo importa el overhead de composición.

### El Dilema de Ingeniería
Los pipelines monolíticos de 50 pasos son difíciles de reutilizar, pero anidar micro-pasos triviales añade overhead.

### Plano de Implementación
NestedPipelineStep permite componer sub-pipelines; nuestro propio phase2_benchmarks.py demuestra que conviene envolver bloques reales y no lambdas vacías.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

### Trade-offs y Límites
Overhead medido en 100 ejecuciones triviales en phase2_benchmarks.py; evitar anidar micro-pasos vacíos.

### Conclusiones Clave
1. Reutilización modular limpia con NestedPipelineStep (examples/07_nested/).
2. Transparencia total en benchmarks de examples/20_benchmarks/.
3. Buena práctica: agrupar etapas de dominio con carga real.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
