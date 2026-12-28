# Posicionamiento Estratégico — `wpipe` v2.2.0

## 1. Problema Principal
Los equipos de ingeniería Python quedan atrapados entre dos extremos:
- **Scripts frágiles (`try/except` + cron):** Sin checkpoints, sin paralelismo controlado, sin contratos de datos ni trazabilidad ante caídas.
- **Orquestadores pesados (Airflow, Celery + Redis, Temporal):** Exigen clústeres, brokers y bases de datos externas que multiplican el coste operativo para microservicios, nodos edge o ETLs medianos.

## 2. Solución (`wpipe`)
Orquestador *code-first* en Python puro (`pip install wpipe`) que combina decoradores `@step`, bloques componibles (`Condition`, `For`, `Parallel`, `Background`), persistencia SQLite en modo WAL sin bloqueos (`PRAGMA journal_mode=WAL`), checkpoints ante fallos, validación Pydantic v2 y dashboard FastAPI integrado.

## 3. Propuesta de Valor Única
> **Resiliencia y observabilidad de nivel orquestador en un único `pip install wpipe`, sin brokers ni clústeres externos.**

## 4. Diferenciadores Verificados
1. **Zero-Broker Persistence:** Connection pool thread-safe sobre SQLite WAL con reducción documentada de latencia (`~300ms → <15ms` en v2.1.2).
2. **Paralelismo Pragmático:** `3.9x` speedup verificado en I/O-bound (`ParallelExecutor`), más fallback automático de Procesos a Hilos si el contexto no es serializable.
3. **Paridad Síncrona/Asíncrona:** `Pipeline` y `PipelineAsync` con los mismos bloques lógicos.
4. **Depuración Forense:** Aislamiento del frame exacto del usuario en tracebacks y captura de estado en `CheckpointManager`.

## 5. Manejo de Objeciones
- *"¿Por qué no Airflow?"* → Airflow brilla en batch multi-nodo; `wpipe` evita levantar 4 contenedores cuando tu flujo vive dentro de una app Python, microservicio o dispositivo edge.
- *"¿SQLite no se bloquea en paralelo?"* → `wpipe` configura `PRAGMA journal_mode=WAL`, `busy_timeout=60000` y un pool thread-safe con commit único al finalizar.
- *"¿Y si un paso falla a mitad de camino?"* → `CheckpointManager` + políticas de retry y `TaskTimer` (`timeout_sync`/`timeout_async`).
