---
title: "Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)"
published: false
tags:
  - python
  - architecture
  - benchmarks
  - engineering
---

# Modular Nested Pipelines in wpipe (plus honest overhead benchmarks)

Reusable sub-pipelines keep large codebases clean—as long as you know when composition overhead matters.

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

### Why this matters
- Clean modular reuse via NestedPipelineStep (examples/07_nested/).
- Transparent benchmark reporting in examples/20_benchmarks/.
- Best practice: group meaningful domain stages into sub-pipelines.
- Verified metric: `NestedPipelineStep · 9 nested examples`

Repository: https://github.com/wisrovi/wpipe
