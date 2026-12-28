**Title:** [P] Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

You shouldn't need a SaaS observability subscription just to inspect your local or edge pipeline runs.

Teams often build custom admin scripts just to read execution histories and export metrics.

**How wpipe approaches this:**
1. Zero cloud lock-in: runs 100% locally against your SQLite WAL database.
2. PipelineExporter outputs structured JSON and CSV files.
3. 14 dashboard examples in examples/12_dashboard/.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

**Honest limitation:** Designed for single-instance/local observability rather than multi-tenant cloud clusters.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
