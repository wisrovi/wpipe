# Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

You shouldn't need a SaaS observability subscription just to inspect your local or edge pipeline runs.

Teams often build custom admin scripts just to read execution histories and export metrics. wpipe includes start_dashboard() powered by FastAPI/Uvicorn, PipelineTracker, and PipelineExporter for JSON/CSV reports.

Key verified capabilities (Dia 10):
- Zero cloud lock-in: runs 100% locally against your SQLite WAL database.
- PipelineExporter outputs structured JSON and CSV files.
- 14 dashboard examples in examples/12_dashboard/.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #FastAPI #Observability #OpenSource #WisroviSuite
