# Inteligencia Competitiva — `wpipe` vs Alternativas del Mercado

| Alternativa | Tipo / Licencia | Infraestructura Requerida | Fortalezas | Debilidades frente a `wpipe` | Diferenciación de `wpipe` |
|---|---|---|---|---|---|
| **Apache Airflow** | Open Source (Apache 2.0) | Scheduler, Webserver, Worker, Metadata DB (Postgres), Redis/Celery | Estándar de facto para batch empresarial a gran escala | Pesado en RAM, lento para iteración local/edge, curva de despliegue alta | `pip install wpipe` sin broker ni clúster; ideal para microservicios, edge y pipelines embebidos |
| **Prefect** | Open Source / Cloud | Server/Cloud API o agente local | Excelente DX y observabilidad cloud | Dependencia de servidor/cloud para UI completa y mayor footprint | Cero dependencia cloud; dashboard y SQLite WAL 100% locales y portables |
| **Dagster** | Open Source (Apache 2.0) | Daemon + Webserver + DB | Modelado centrado en assets de datos y tipado | Excesivo para automatizaciones ligeras o workers embebidos | Modelo mental simple (`@step`, `Condition`, `For`, `Parallel`) en Python puro |
| **Celery** | Open Source (BSD) | Broker obligatorio (Redis / RabbitMQ) | Maduro para colas distribuidas de tareas | No es un motor de DAGs/estado con checkpoints nativos ni contratos de contexto | Checkpointing nativo, estado en SQLite WAL y flujos condicionales sin broker externo |
| **Luigi** | Open Source (Apache 2.0) | Central scheduler opcional | Simple para dependencias basadas en archivos | Sintaxis verbosa basada en clases heredadas y sin `async/await` moderno | Decoradores `@step`, `PipelineAsync` y validación Pydantic v2 |
| **n8n** | Fair-code / Self-hosted | Contenedor Node.js + DB | Visual no-code con cientos de integraciones SaaS | Difícil de versionar/testear como código Python puro; mayor consumo de RAM | *Code-first* en Python puro, testeable con `pytest` y embebible en cualquier app |
| **Temporal** | Open Source (MIT) / Cloud | Clúster Temporal Server (Go + Cassandra/Postgres) | Durabilidad extrema para microservicios distribuidos | Alta complejidad operativa de infraestructura | Resiliencia pragmática (retries, timeouts, checkpoints) en un solo paquete Python |

## Conclusión Estratégica
`wpipe` **no compite por reemplazar a Airflow o Temporal en clústeres de cientos de nodos**; su océano azul es el **90% de cargas de trabajo Python en producción** (microservicios FastAPI, edge/IoT, ETLs locales, scraping resiliente y pipelines de IA/MLOps) donde levantar Redis + Celery + Postgres es *over-engineering* innecesario.
