# Segmentación de Audiencias y Conversión — `wpipe`

| Persona | Perfil | Dolores Principales | Evidencias que Valora | CTA Único Principal |
|---|---|---|---|---|
| **PERSONA A — CTO / Tech Lead** | Lidera equipos backend, datos o edge | Sobrecoste de clústeres Airflow/Celery, tareas colgadas, falta de trazabilidad | SQLite WAL (`~300ms → <15ms`), `ResourceMonitor`, `TaskTimer`, Dashboard local | Evaluar arquitectura en GitHub (`https://github.com/wisrovi/wpipe`) / contacto técnico (`wisrovi.rodriguez@gmail.com`) |
| **PERSONA B — Data / ML Engineer** | Construye pipelines de ingesta, scraping o inferencia | Pérdida de progreso tras horas de ejecución, errores `Can't pickle`, cuellos I/O | `CheckpointManager`, `ParallelExecutor` (`3.9x` speedup), fallback Process→Thread | Reproducir `examples/20_benchmarks/phase2_benchmarks.py` y revisar docs |
| **PERSONA C — Python / FastAPI Developer** | Desarrolla microservicios y automatizaciones | Código espagueti, validación manual de dicts, bloqueo de event loop | `@step`, `PipelineContext` (Pydantic v2), `PipelineAsync`, `Background` | *Try-in-10-Seconds*: `pip install wpipe` + ⭐ en GitHub |
