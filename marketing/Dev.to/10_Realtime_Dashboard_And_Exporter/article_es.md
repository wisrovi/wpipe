---
title: "Dashboard FastAPI en tiempo real + Exportador JSON/CSV integrados en wpipe"
published: false
tags:
  - python
  - fastapi
  - observability
  - spanish
---

# Dashboard FastAPI en tiempo real + Exportador JSON/CSV integrados en wpipe

No deberías necesitar una suscripción SaaS solo para inspeccionar las ejecuciones de tus pipelines locales.

```bash
pip install wpipe
```

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

### Por qué marca la diferencia
- Cero dependencia cloud: corre 100% local sobre tu base SQLite WAL.
- PipelineExporter genera reportes estructurados en JSON y CSV.
- 14 ejemplos de dashboard en examples/12_dashboard/.
- Métrica verificada: `start_dashboard() · PipelineExporter · 14 dashboard examples`

Repositorio: https://github.com/wisrovi/wpipe
