🧵 1/3 Local real-time FastAPI Dashboard + JSON/CSV Exporter built into wpipe

You shouldn't need a SaaS observability subscription just to inspect your local or edge pipeline runs.

---
2/3 wpipe includes start_dashboard() powered by FastAPI/Uvicorn, PipelineTracker, and PipelineExporter for JSON/CSV reports.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

---
3/3 MIT Open Source · start_dashboard() · PipelineExporter · 14 dashboard examples
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #FastAPI #Observability #OpenSource #WisroviSuite
