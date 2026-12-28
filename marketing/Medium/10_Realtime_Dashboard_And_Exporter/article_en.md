# Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

## Architectural Deep Dive

You shouldn't need a SaaS observability subscription just to inspect your local or edge pipeline runs.

### The Engineering Dilemma
Teams often build custom admin scripts just to read execution histories and export metrics.

### Implementation Blueprint
wpipe includes start_dashboard() powered by FastAPI/Uvicorn, PipelineTracker, and PipelineExporter for JSON/CSV reports.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

### Trade-offs & Limits
Designed for single-instance/local observability rather than multi-tenant cloud clusters.

### Key Takeaways
1. Zero cloud lock-in: runs 100% locally against your SQLite WAL database.
2. PipelineExporter outputs structured JSON and CSV files.
3. 14 dashboard examples in examples/12_dashboard/.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
