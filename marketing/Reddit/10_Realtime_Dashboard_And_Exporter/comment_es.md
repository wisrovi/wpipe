**[ES — Comentario oficial del autor]**

No deberías necesitar una suscripción SaaS solo para inspeccionar las ejecuciones de tus pipelines locales.

1. Cero dependencia cloud: corre 100% local sobre tu base SQLite WAL.
2. PipelineExporter genera reportes estructurados en JSON y CSV.
3. 14 ejemplos de dashboard en examples/12_dashboard/.

Limitación conocida: Diseñado para observabilidad local/single-instance, no para clústeres multi-tenant.

Repositorio: https://github.com/wisrovi/wpipe
