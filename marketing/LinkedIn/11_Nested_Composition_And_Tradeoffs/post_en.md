# Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)

Reusable sub-pipelines keep large codebases clean—as long as you know when composition overhead matters.

Monolithic 50-step pipelines become hard to reuse across teams, yet blind nesting of trivial micro-steps adds overhead. NestedPipelineStep lets you compose sub-pipelines cleanly; our own phase2_benchmarks.py shows composition should wrap real I/O or compute blocks, not empty lambdas.

Key verified capabilities (Dia 11):
- Clean modular reuse via NestedPipelineStep (examples/07_nested/).
- Transparent benchmark reporting in examples/20_benchmarks/.
- Best practice: group meaningful domain stages into sub-pipelines.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SoftwareArchitecture #Engineering #Benchmarks #WisroviSuite
