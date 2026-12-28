🧵 1/3 Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)

Reusable sub-pipelines keep large codebases clean—as long as you know when composition overhead matters.

---
2/3 NestedPipelineStep lets you compose sub-pipelines cleanly; our own phase2_benchmarks.py shows composition should wrap real I/O or compute blocks, not empty lambdas.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

---
3/3 MIT Open Source · NestedPipelineStep · 9 nested examples
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #SoftwareArchitecture #Engineering #Benchmarks #WisroviSuite
