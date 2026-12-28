# Dashboard FastAPI en tiempo real + Exportador JSON/CSV integrados en wpipe

No deberías necesitar una suscripción SaaS solo para inspeccionar las ejecuciones de tus pipelines locales.

Los equipos suelen programar scripts propios solo para consultar historiales y exportar métricas. wpipe incluye start_dashboard() con FastAPI/Uvicorn, PipelineTracker y PipelineExporter para reportes JSON/CSV.

Capacidades verificadas (Día 10):
- Cero dependencia cloud: corre 100% local sobre tu base SQLite WAL.
- PipelineExporter genera reportes estructurados en JSON y CSV.
- 14 ejemplos de dashboard en examples/12_dashboard/.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #FastAPI #Observability #OpenSource #WisroviSuite
