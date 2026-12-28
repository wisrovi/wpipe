# Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)

## Architectural Deep Dive

Reusable sub-pipelines keep large codebases clean—as long as you know when composition overhead matters.

### The Engineering Dilemma
Monolithic 50-step pipelines become hard to reuse across teams, yet blind nesting of trivial micro-steps adds overhead.

### Implementation Blueprint
NestedPipelineStep lets you compose sub-pipelines cleanly; our own phase2_benchmarks.py shows composition should wrap real I/O or compute blocks, not empty lambdas.

```python
from wpipe import Pipeline
from wpipe.composition import NestedPipelineStep

sub = Pipeline(pipeline_name="sub_clean")
main = Pipeline(pipeline_name="main_etl")
nested = NestedPipelineStep("clean_stage", sub)
```

### Trade-offs & Limits
Measured overhead on 100 trivial runs in phase2_benchmarks.py; avoid nesting empty micro-steps.

### Key Takeaways
1. Clean modular reuse via NestedPipelineStep (examples/07_nested/).
2. Transparent benchmark reporting in examples/20_benchmarks/.
3. Best practice: group meaningful domain stages into sub-pipelines.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
