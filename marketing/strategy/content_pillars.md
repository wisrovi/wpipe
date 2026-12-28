# Pilares Editoriales — Campaña `wpipe` (12 Días de Alto Impacto)

1. **Orquestación Code-First sin Infraestructura Pesada** (Días 01, 02): Por qué `@step`, `Condition`, `For` y `Background` superan a los scripts lineales sin requerir Redis ni Airflow.
2. **Resiliencia y Persistencia SQLite WAL** (Días 03, 04): Connection pooling thread-safe, reducción de latencia (`~300ms → <15ms`) y `CheckpointManager` ante caídas.
3. **Paralelismo y Control de Recursos** (Días 05, 06): `3.9x` speedup verificado en I/O-bound, fallback Process→Thread, `TaskTimer` y `ResourceMonitor`.
4. **Contratos de Datos y Paridad Async** (Días 07, 08): Validación en runtime con `PipelineContext` (Pydantic v2) y `PipelineAsync` para FastAPI.
5. **Observabilidad Forense y Composición** (Días 09, 10): Tracebacks al frame del usuario, `PipelineTracker`, Dashboard Web FastAPI y `NestedPipelineStep` (con trade-offs honestos).
6. **Operación en Producción y Ecosistema** (Días 11, 12): YAML config, `PipelineExporter` (JSON/CSV), alertas/eventos y caso completo *Try-in-10-Seconds*.
