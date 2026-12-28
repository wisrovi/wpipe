# Análisis del Repositorio — `wpipe` v2.2.0

## 1. Resumen Ejecutivo
- **Proyecto:** `wpipe` (`v2.2.0`, Licencia MIT) — Librería Python (`>=3.9`) de orquestación de pipelines y flujos de trabajo desacoplados con persistencia SQLite en modo WAL, ejecución paralela, checkpoints, validación de contexto con Pydantic v2 y dashboard web integrado con FastAPI.
- **Autor y Mantenedor:** William Steve Rodriguez Villamizar (`wisrovi.rodriguez@gmail.com`) — [GitHub](https://github.com/wisrovi/wpipe) | [PyPI](https://pypi.org/project/wpipe/) | [Docs](https://wpipe.readthedocs.io/en/latest/).
- **Rama Analizada:** `DEV-WSRV/marketing` (commit base `11dad8d`).
- **Instalación:** `pip install wpipe` (distribuido vía `hatchling`).

## 2. Stack Tecnológico Verificado
- **Lenguaje:** Python `>=3.9` (clasificadores hasta Python 3.13).
- **Dependencias Core (`pyproject.toml`):** `requests`, `loguru`, `pandas`, `pyyaml`, `tqdm`, `rich`, `pydantic>=2.0.0`, `fastapi>=0.100.0`, `uvicorn>=0.23.0`, `wsqlite>=0.1.0`.
- **Calidad y Docs:** `pytest`, `pytest-cov`, `black`, `ruff`, `mypy`, `sphinx` + `myst-parser`.

## 3. Inventario Funcional y Evidencias
| Funcionalidad | Evidencia | Estado | Beneficio | Audiencia |
|---|---|---|---|---|
| Orquestación `Pipeline` & `PipelineAsync` | `wpipe/pipe/`, `wpipe/__init__.py` | `IMPLEMENTED` | Paridad síncrona/asíncrona sin cambiar arquitectura | Developers / Backend |
| `@step`, `Condition`, `For`, `Parallel`, `Background` | `wpipe/decorators/`, `wpipe/pipe/components/` | `IMPLEMENTED` | Flujos complejos declarativos en Python puro | Developers / Data Eng |
| SQLite WAL Connection Pool (`PRAGMA synchronous=OFF`) | `wpipe/__init__.py#L14-L74`, `CHANGELOG.md` | `VERIFIED` | Evita `database is locked` y reduce overhead (~300ms → <15ms) | CTO / Edge / Backend |
| `ParallelExecutor` (Threads/Processes + fallback) | `examples/20_benchmarks/phase2_benchmarks.py` | `VERIFIED` | **3.9x speedup** en tareas I/O-bound (2.00s → 0.51s) | Data Eng / MLOps |
| `CheckpointManager` | `wpipe/checkpoint/`, `examples/10_checkpointing/` | `IMPLEMENTED` | Reanudación determinista ante caídas o fallos parciales | MLOps / Scraping / ETL |
| `PipelineContext` & `TypeValidator` (Pydantic v2) | `wpipe/type_hinting/`, `examples/28_type_hinting/` | `IMPLEMENTED` | Contratos de datos estrictos entre pasos | Backend / Teams |
| `ResourceMonitor` & `TaskTimer` (`timeout_sync`/`async`) | `wpipe/resource_monitor/`, `wpipe/timeout/` | `IMPLEMENTED` | Control de RAM/CPU y prevención de tareas colgadas | SRE / CTO |
| Dashboard Web (`start_dashboard`) & `PipelineExporter` | `wpipe/dashboard/`, `wpipe/export/` | `IMPLEMENTED` | Observabilidad local en tiempo real y exportación JSON/CSV | Tech Leads / Ops |
| Captura forense de tracebacks | `CHANGELOG.md#L25-L27` | `IMPLEMENTED` | Aísla el frame exacto del usuario en lugar de librerías internas | Developers |

## 4. Métricas y Limitaciones Reales Detectadas
- **Suite de Tests (`pytest`):** **109 passed, 25 failed** (14.99s) en el entorno global actual. Los fallos se concentran en tests `async` (requieren plugin `pytest-asyncio` no instalado en el Python global) y algunos casos de `test_tracking.py` / `test_export.py`.
- **Overhead de Composición Anidada:** En `phase2_benchmarks.py`, `NestedPipelineStep` sobre 100 iteraciones triviales mostró overhead frente a pipeline plano (`20.513s` vs ejecución directa), por lo que debe recomendarse para subflujos con carga real, no micro-pasos vacíos.
- **Bug en ejemplo de benchmark:** `examples/20_benchmarks/phase2_benchmarks.py#L90` importa `from wpipe.decorators import step` (submódulo en vez de función `from wpipe import step`), provocando `TypeError`. No se modificó el código de producción/ejemplos para respetar la regla de aislamiento.
- **Entorno Audiovisual:** `google-chrome` está disponible para compilar PDFs A6, pero `ffmpeg`, `ffprobe` y `edge-tts` no están instalados en el sistema actual.
