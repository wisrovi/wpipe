# Deja de Pegar Scripts con Cron: Pipelines Code-First en Python con WPipe

## Inmersión Arquitectónica: Orquestación Zero-Broker para Microservicios y Entornos Embebidos

La mayoría de automatizaciones en Python nacen como un script de 30 líneas disparado por `cron` y evolucionan en silencio hacia código espagueti imposible de mantener. Cuando el paso 7 de un proceso de 10 etapas falla a las 3 AM, los scripts lineales pierden el estado intermedio, entierran el error real bajo stack traces de librerías externas y no ofrecen una forma limpia de ramificar o paralelizar sin reescribir todo el código.

---

### 1. El Dilema de Ingeniería: Cron vs. Clústeres Distribuidos
Cuando un equipo supera los límites de `cron`, suele saltar a orquestadores distribuidos como Apache Airflow o Celery + Redis. Aunque esas plataformas brillan en scheduling multi-nodo, imponen un impuesto operativo enorme —schedulers, webservers, brokers de mensajes y bases de datos externas— incluso cuando tu flujo vive dentro de un microservicio FastAPI, un nodo edge o un ETL local.

```text
[cron + try/except] -> Cero infra, pero sin checkpoints ni WAL
[Airflow / Celery]  -> Orquestación total, pero exige Redis/Postgres
[WPipe v2.2.0]      -> pip install wpipe: @step + Parallel + SQLite WAL
```

---

### 2. Decisiones Arquitectónicas en WPipe v2.2.0
WPipe (`Python >=3.9`, licencia MIT) embebe las primitivas de orquestación directamente en tu código Python sin requerir ningún broker de mensajes externo:

1. **Carga Diferida mediante `_LAZY_MAP`:** En `wpipe/__init__.py`, 30 símbolos del paquete principal se resuelven de forma perezosa mediante `__getattr__`, difiriendo la carga de módulos pesados de UI y telemetría (`Rich`, `Tqdm`, `Psutil`) hasta que se invocan realmente.
2. **Pool de Conexiones SQLite WAL Thread-Safe:** En lugar de exigir Redis o Postgres para el tracking, WPipe gestiona un pool SQLite protegido con `RLock` y configurado con `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000` y `busy_timeout=60000`, con cierre automático vía `atexit`. Desde la `v2.1.2`, esto redujo la latencia documentada de ejecución de `~300ms` a `<15ms`.
3. **Primitivas Componibles y Tracebacks Forenses:** WPipe exporta `Pipeline`, `PipelineAsync`, `@step`, `Condition`, `For`, `Parallel`, `Background`, `CheckpointManager`, `TaskTimer`, `ResourceMonitor` y `PipelineContext` (contratos `TypedDict` con `TypeValidator`). Ante un fallo, el reporte aísla el frame exacto del código de usuario ignorando el ruido de librerías externas (`v2.1.3`).

---

### 3. Plano de Implementación: Pasos Code-First y Aceleración Paralela
Pipeline mínimo verificado con registro mediante `@step` y propagación automática de contexto `dict`:

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"items": [1, 2, 3]}

@step(name="transform")
def transform(ctx):
    return {"total": sum(ctx["items"])}

pipe = Pipeline(pipeline_name="etl_core")
pipe.set_steps([extract, transform])
print(pipe.run({}))
# -> {'_pipeline_start_time': '...', 'items': [1, 2, 3], 'total': 6}
```

Cuando la carga es I/O-bound, `ParallelExecutor` pasa de ejecución secuencial a concurrente sin reescribir tus funciones. En nuestro benchmark reproducible (`examples/20_benchmarks/phase2_benchmarks.py`), ejecutar cuatro tareas I/O de `0.5s` bajó de `2.00s` (secuencial) a `0.51s` (paralelo), logrando una **aceleración verificada de 3.9x**:

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(ctx):
    time.sleep(0.5)
    return {}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

Para paralelismo basado en procesos, la `v2.1.4` añade además un fallback automático de Procesos a Hilos cuando el contexto contiene objetos no serializables (como locks o generadores).

---

### 4. Trade-Offs y Límites de Alcance
La ingeniería rigurosa exige dejar claro dónde **no** encaja una herramienta:
- **Enfoque Single-Node / Embebido:** WPipe está diseñado para servicios embebidos, microservicios y nodos edge, no para scheduling distribuido en clústeres Kubernetes de cientos de nodos.
- **Durabilidad vs. Latencia:** `PRAGMA synchronous=OFF` prioriza baja latencia (`<15ms`) para tracking local y flujos reanudables frente a garantías de sincronización en disco ante un corte eléctrico.
- **Overhead en Composición Anidada:** Nuestro propio `phase2_benchmarks.py` muestra que `NestedPipelineStep` añade sobrecoste medible en 100 ejecuciones triviales sin carga; reserva el anidamiento para sub-pipelines de dominio con trabajo real.

---

### 5. Conclusiones Clave
1. **Cero Infraestructura de Broker:** Instala en un comando (`pip install wpipe`) con 10 dependencias core enfocadas y persistencia local SQLite WAL.
2. **30 Suites de Ejemplo Incluidas:** Explora patrones reales —checkpoints, reintentos, dashboard FastAPI y benchmarks— directamente en `examples/`.
3. **Ergonomía de Producción:** Separa los límites de orquestación de tu lógica de negocio sin salir de Python.

---

**¿Dónde trazas la línea entre un script con `cron` y un orquestador distribuido en tus servicios Python?** Comparte tu criterio en las respuestas.

**Prueba WPipe en 10 segundos (`pip install wpipe`) y explora el código fuente:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) *(Notas del autor: [wisrovi.dev](https://wisrovi.dev))*
