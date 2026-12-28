---
title: "Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe"
published: false
tags:
  - python
  - fastapi
  - observability
  - dashboard
---

# Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

You shouldn't need a SaaS observability subscription just to inspect your local or edge pipeline runs.

```bash
pip install wpipe
```

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

### Why this matters
- Zero cloud lock-in: runs 100% locally against your SQLite WAL database.
- PipelineExporter outputs structured JSON and CSV files.
- 14 dashboard examples in examples/12_dashboard/.
- Verified metric: `start_dashboard() · PipelineExporter · 14 dashboard examples`

Repository: https://github.com/wisrovi/wpipe
