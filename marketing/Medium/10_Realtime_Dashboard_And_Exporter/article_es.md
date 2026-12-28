# Dashboard FastAPI en tiempo real + Exportador JSON/CSV integrados en wpipe

## Inmersión Arquitectónica

No deberías necesitar una suscripción SaaS solo para inspeccionar las ejecuciones de tus pipelines locales.

### El Dilema de Ingeniería
Los equipos suelen programar scripts propios solo para consultar historiales y exportar métricas.

### Plano de Implementación
wpipe incluye start_dashboard() con FastAPI/Uvicorn, PipelineTracker y PipelineExporter para reportes JSON/CSV.

```python
from wpipe import start_dashboard, PipelineExporter

# Launch local FastAPI observability UI
# start_dashboard(db_path="pipeline.db", port=8000)
```

### Trade-offs y Límites
Diseñado para observabilidad local/single-instance, no para clústeres multi-tenant.

### Conclusiones Clave
1. Cero dependencia cloud: corre 100% local sobre tu base SQLite WAL.
2. PipelineExporter genera reportes estructurados en JSON y CSV.
3. 14 ejemplos de dashboard en examples/12_dashboard/.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
