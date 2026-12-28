"""40 Verified Bilingual/Spanish Studio Episodes for WPipe v2.2.0 (5 Seasons x 8 Episodes).

Every claim, API symbol, example path, and metric is strictly anchored to:
- pyproject.toml (v2.2.0, MIT, Python >=3.9, 10 core deps)
- wpipe/__init__.py (_LAZY_MAP 30 symbols, RLock SQLite WAL pool)
- CHANGELOG.md (v2.1.2 ~300ms -> <15ms, v2.1.3 user-frame tracebacks, v2.1.4 Process->Thread fallback, v2.1.5 tracking_db)
- examples/ (30 real example directories)
- examples/20_benchmarks/phase2_benchmarks.py (3.9x I/O speedup 2.00s -> 0.51s)
- test/ (109 passed, 25 failed in global audit)
"""

COHOSTS = ["Sofia Hellen", "Ana Florence", "Claribel Dervla", "Daisy Studious"]
HOSTS = ["Dionisio Schuyler", "Andrew Chipper", "Viktor Eka", "Royston Min"]

RAW_EPISODES = [
    # SEASON 1: Fundamentos & Control de Flujo (Ep 1-8)
    ("ep01_code_first_orchestration", "T1 · Ep. 1/40", "Orquestación Code-First sin Brokers",
     "¿Sigues levantando Redis y Celery para 5 pasos en Python?",
     "WPipe convierte funciones Python en pipelines resilientes sin brokers externos.",
     "@step + Pipeline + SQLite WAL (<15ms) + 30 símbolos lazy.",
     "Ep. 2/40: El Decorador @step y Contexto Dict",
     ["from wpipe import Pipeline, step", "@step(name='extract')", "def extract(ctx): return {'items': [1, 2, 3]}", "res = Pipeline(pipeline_name='etl').set_steps([extract]).run({})"],
     "30 símbolos _LAZY_MAP  |  SQLite WAL <15ms  |  MIT", "EV-001, EV-003, EV-004, EV-005, EV-013"),

    ("ep02_step_decorator_ergonomics", "T1 · Ep. 2/40", "El Decorador @step y Contexto Dict",
     "¿Pasas diccionarios gigantes entre funciones sin saber qué falló?",
     "En Ep. 1 vimos Pipeline sin brokers. Hoy ordenamos cada paso con @step.",
     "@step registra nombre, metadatos y propaga deltas dict automáticamente.",
     "Ep. 3/40: Ramificación condicional con Condition",
     ["from wpipe import Pipeline, step", "@step(name='clean')", "def clean(ctx): return {'ok': True}", "Pipeline(pipeline_name='s1').set_steps([clean]).run({})"],
     "@step Registry  |  Propagación automática dict  |  MIT", "EV-009, EV-010, EV-013"),

    ("ep03_condition_branching", "T1 · Ep. 3/40", "Ramificación Declarativa con Condition",
     "¿Tus pipelines son un laberinto de if y else imposibles de testear?",
     "Tras ordenar pasos con @step en Ep. 2, hoy separamos la topología con Condition.",
     "Condition(expr, branch_true, branch_false) evalúa el contexto en runtime.",
     "Ep. 4/40: Bucles seguros con el bloque For",
     ["from wpipe import Pipeline, Condition, step", "@step(name='ok')\ndef ok(c): return {'status': 'pass'}", "cond = Condition('score > 0.8', branch_true=[ok], branch_false=[])", "Pipeline(pipeline_name='cf').set_steps([cond]).run({'score': 0.9})"],
     "Condition(branch_true / branch_false)  |  MIT", "EV-009, EV-014"),

    ("ep04_for_bounded_loops", "T1 · Ep. 4/40", "Bucles Acotados con el Bloque For",
     "¿Un bucle infinito en un worker te ha tumbado la RAM alguna vez?",
     "Ya sabemos ramificar con Condition (Ep. 3); hoy iteramos con seguridad usando For.",
     "El bloque For ejecuta bucles acotados con validación explícita de parada.",
     "Ep. 5/40: Tareas en segundo plano con Background",
     ["from wpipe import For, Pipeline, step", "@step(name='inc')\ndef inc(c): return {'n': c.get('n', 0) + 1}", "loop = For(steps=[inc], validation_expression='n < 3')", "Pipeline(pipeline_name='for_demo').set_steps([loop]).run({'n': 0})"],
     "For Block  |  Validación explícita de parada  |  examples/21_for", "EV-009, EV-010"),

    ("ep05_background_fire_forget", "T1 · Ep. 5/40", "Tareas No Bloqueantes con Background",
     "¿Tu pipeline espera 5 segundos extra solo por enviar una notificación?",
     "Tras Condition y For, hoy desacoplamos tareas secundarias con Background.",
     "Background ejecuta tareas fire-and-forget sin bloquear el flujo principal.",
     "Ep. 6/40: Carga diferida con _LAZY_MAP",
     ["from wpipe import Background, Pipeline, step", "@step(name='notify')\ndef notify(c): return {'sent': True}", "bg = Background(step=notify)", "Pipeline(pipeline_name='bg_demo').set_steps([bg]).run({})"],
     "Background Block  |  Ejecución no bloqueante  |  MIT", "EV-009"),

    ("ep06_lazy_map_fast_startup", "T1 · Ep. 6/40", "Arranque Rápido con _LAZY_MAP",
     "¿Por qué tarda tanto en importar tu CLI si solo usas 2 funciones?",
     "Tras tareas Background (Ep. 5), hoy vemos cómo WPipe evita cargas pesadas al importar.",
     "__getattr__ y _LAZY_MAP difieren 30 símbolos como Rich, Tqdm y Psutil hasta su uso real.",
     "Ep. 7/40: Utilidades de contexto dict y objetos",
     ["from wpipe import Pipeline, step", "# wpipe/__init__.py resuelve 30 símbolos en _LAZY_MAP vía __getattr__", "@step(name='fast')\ndef fast(c): return {'startup': 'lazy'}", "Pipeline(pipeline_name='cli').set_steps([fast]).run({})"],
     "30 símbolos en _LAZY_MAP  |  Carga diferida v2.1.2", "EV-003, EV-005"),

    ("ep07_context_utilities", "T1 · Ep. 7/40", "Utilidades auto_dict_input y to_obj",
     "¿Cansado de convertir objetos y diccionarios a mano en cada paso?",
     "En Ep. 6 optimizamos el arranque; hoy simplificamos la entrada de datos.",
     "WPipe exporta auto_dict_input, object_to_dict, to_obj y dict_to_sns.",
     "Ep. 8/40: Registro automático con StepRegistry",
     ["from wpipe import auto_dict_input, object_to_dict, to_obj, dict_to_sns", "ns = dict_to_sns({'env': 'prod', 'workers': 4})", "d = object_to_dict(ns)"],
     "auto_dict_input / to_obj / dict_to_sns  |  wpipe.util", "EV-003, EV-009"),

    ("ep08_step_registry_autoregister", "T1 · Ep. 8/40", "AutoRegister y StepRegistry Modular",
     "¿Tienes 20 pasos repartidos en módulos y los registras uno a uno?",
     "Cerramos Temporada 1 unificando pasos dispersos con StepRegistry.",
     "get_step_registry() y AutoRegister centralizan pasos etiquetados por módulo.",
     "Ep. 9/40: Cómo WPipe eliminó 'database is locked'",
     ["from wpipe import AutoRegister, Pipeline, get_step_registry", "pipe = Pipeline(pipeline_name='modular')", "reg = get_step_registry()", "AutoRegister.register_all(pipe, reg)"],
     "StepRegistry + AutoRegister  |  examples/19_decorators", "EV-003, EV-009, EV-010"),

    # SEASON 2: Persistencia, Resiliencia & Checkpoints (Ep 9-16)
    ("ep09_sqlite_wal_no_locks", "T2 · Ep. 9/40", "Adios 'database is locked' en SQLite",
     "¿OperationalError: database is locked cada vez que paralelizas?",
     "Arranca Temporada 2: resiliencia local sin levantar Redis ni Postgres.",
     "Pool RLock + PRAGMA journal_mode=WAL + busy_timeout=60000 en __init__.py.",
     "Ep. 10/40: De ~300ms a <15ms en SQLite",
     ["conn.execute('PRAGMA journal_mode=WAL')", "conn.execute('PRAGMA busy_timeout=60000')", "# Pool thread-safe con cierre automatico atexit"],
     "SQLite WAL + RLock Pool  |  Cero locks en concurrencia", "EV-004"),

    ("ep10_latency_300ms_to_15ms", "T2 · Ep. 10/40", "De ~300ms a <15ms por Ejecucion",
     "¿Por que tus pipelines locales tardan 300ms antes de hacer nada?",
     "En Ep. 9 activamos WAL; hoy vemos como v2.1.2 bajo el overhead a <15ms.",
     "Commit unico al finalizar + PRAGMA synchronous=OFF + cache_size=-10000.",
     "Ep. 11/40: Reanudar tras fallos con CheckpointManager",
     ["conn.execute('PRAGMA synchronous=OFF')", "conn.execute('PRAGMA cache_size=-10000')", "# Trade-off honesto: velocidad local vs sync ante corte electrico"],
     "~300ms -> <15ms (CHANGELOG v2.1.2)  |  PRAGMA WAL", "EV-004, EV-005"),

    ("ep11_checkpoint_manager", "T2 · Ep. 11/40", "Checkpoints Inteligentes ante Caidas",
     "¿Falla el paso 9 de un ETL de 2 horas y empiezas desde el 1?",
     "Con WAL a <15ms (Ep. 10), hoy guardamos estado recuperable por paso.",
     "CheckpointManager tolera objetos no serializables y referencias circulares.",
     "Ep. 12/40: Reintentos con backoff exponencial",
     ["from wpipe import CheckpointManager", "ckpt = CheckpointManager(checkpoint_dir='./checkpoints')", "# Ver examples/10_checkpointing/"],
     "CheckpointManager  |  examples/10_checkpointing  |  MIT", "EV-009, EV-010"),

    ("ep12_retry_backoff_logic", "T2 · Ep. 12/40", "Reintentos Inteligentes con Backoff",
     "¿Un microcorte de red de 2 segundos tumba todo tu batch nocturno?",
     "Tras CheckpointManager (Ep. 11), hoy blindamos llamadas externas con retries.",
     "9 ejemplos dedicados en examples/08_retry/ incluyendo retry con backoff.",
     "Ep. 13/40: Filtrado selectivo de excepciones",
     ["# Ver examples/08_retry/06_retry_with_backoff_example/", "# Reintentos configurables sin contaminar la logica de negocio"],
     "examples/08_retry/  |  9 patrones de reintento", "EV-010"),

    ("ep13_exception_filtering", "T2 · Ep. 13/40", "Filtrado Selectivo de Excepciones",
     "¿Reintentas errores de validacion que nunca van a funcionar?",
     "No todo fallo merece retry; hoy filtramos excepciones transitorias vs fatales.",
     "Soporte para filtrar clases de excepcion y encadenar recuperacion parcial.",
     "Ep. 14/40: Timeouts reales con TaskTimer",
     ["# Ver examples/08_retry/03_filter_exceptions_example/", "# Reintenta TimeoutError, falla rapido ante ValueError"],
     "Exception Filtering  |  examples/08_retry/", "EV-010"),

    ("ep14_timeouts_task_timer", "T2 · Ep. 14/40", "Deten Tareas Colgadas con TaskTimer",
     "¿Una peticion HTTP sin timeout ha dejado tu worker colgado toda la noche?",
     "Tras filtrar excepciones (Ep. 13), hoy ponemos reloj limite a cada paso.",
     "timeout_sync, timeout_async, TaskTimer y PipelineTimeoutError integrados.",
     "Ep. 15/40: Tracebacks forenses al codigo de usuario",
     ["from wpipe import timeout_sync, PipelineTimeoutError", "@timeout_sync(seconds=5)", "def fetch(ctx): return {'ok': True}"],
     "TaskTimer + timeout_sync/async  |  examples/22_timeouts", "EV-009, EV-010"),

    ("ep15_forensic_tracebacks", "T2 · Ep. 15/40", "Tracebacks Forenses al Frame Exacto",
     "¿Logs de 80 lineas de numpy que ocultan tu bug real?",
     "En Ep. 14 cortamos tareas colgadas; hoy diagnosticamos fallos al instante.",
     "Desde v2.1.3, WPipe aisla el archivo y linea exactos del codigo de usuario.",
     "Ep. 16/40: Persistencia local con WSQLite Wrapper",
     ["# CHANGELOG v2.1.3: ignora frames de librerias externas", "# Reporta el nombre real del paso decorado y su linea"],
     "User-Frame Traceback Isolation (v2.1.3)  |  loguru", "EV-011"),

    ("ep16_wsqlite_wrapper", "T2 · Ep. 16/40", "Persistencia SQLite Integrada",
     "¿Escribes SQL manual solo para guardar resultados de tu pipeline?",
     "Cerramos Temporada 2 viendo como WPipe integra wsqlite de serie.",
     "WsqliteWrapper y SQLite comparten el pool WAL para guardar salidas tipadas.",
     "Ep. 17/40 (T3): Aceleracion verificada 3.9x en paralelo",
     ["from wpipe import SQLite, Wsqlite", "# examples/06_sqlite/: batch insert, update y queries"],
     "wsqlite>=0.1.0 Core Dep  |  9 ejemplos en 06_sqlite", "EV-002, EV-010"),

    # SEASON 3: Paralelismo, Async & Microservicios (Ep 17-24)
    ("ep17_parallel_3_9x_speedup", "T3 · Ep. 17/40", "Aceleracion Verificada 3.9x I/O-Bound",
     "De 2.00s a 0.51s: 3.9x mas rapido en Python sin Celery.",
     "Arranca Temporada 3: paralelismo real medido en benchmark reproducible.",
     "ParallelExecutor(max_workers=4) con ExecutionMode.IO_BOUND logro 3.9x.",
     "Ep. 18/40: Fallback Proceso a Hilo (sin Can't pickle)",
     ["from wpipe.parallel import ExecutionMode, ParallelExecutor", "ex = ParallelExecutor(max_workers=4)", "# Benchmark real: 2.00s -> 0.51s (3.9x speedup)"],
     "3.9x Speedup Verificado  |  phase2_benchmarks.py", "EV-006"),

    ("ep18_process_to_thread_fallback", "T3 · Ep. 18/40", "Adios 'Can't pickle' al Paralelizar",
     "¿Multiprocessing explota en produccion con locks o generadores?",
     "En Ep. 17 vimos el speedup 3.9x; hoy evitamos caidas de serializacion.",
     "Desde v2.1.4, Parallel hace fallback automatico de Procesos a Hilos.",
     "Ep. 19/40: Paridad 100% Async con PipelineAsync",
     ["# CHANGELOG v2.1.4: fallback automatico Process -> Thread", "# Trade-off: cargas CPU no serializables quedan sujetas al GIL"],
     "Auto Fallback Process -> Thread (v2.1.4)  |  Resiliencia", "EV-007"),

    ("ep19_pipeline_async_parity", "T3 · Ep. 19/40", "Paridad Total con PipelineAsync",
     "¿Reescribes todo tu pipeline al pasar de script CLI a FastAPI?",
     "Tras el paralelismo en Ep. 18, hoy pasamos al event loop asincrono.",
     "PipelineAsync replica la API de Pipeline con await nativo y tracking_db fijo.",
     "Ep. 20/40: Microservicios FastAPI + Uvicorn",
     ["from wpipe import PipelineAsync, step", "@step(name='fetch')", "async def fetch(ctx): return {'ok': True}"],
     "PipelineAsync + tracking_db fix (v2.1.5)  |  FastAPI", "EV-009"),

    ("ep20_fastapi_microservices", "T3 · Ep. 20/40", "WPipe en Microservicios FastAPI",
     "¿Bloqueas el event loop de FastAPI ejecutando flujos sincronos?",
     "En Ep. 19 vimos PipelineAsync; hoy lo integramos en endpoints reales.",
     "FastAPI>=0.100 y Uvicorn>=0.23 vienen en el stack; 9 ejemplos en 24_microservice.",
     "Ep. 21/40: Contratos de datos con PipelineContext",
     ["# Ver examples/24_microservice/: health check, metrics y estado", "# Cero bloqueo del event loop en peticiones concurrentes"],
     "FastAPI + Uvicorn Core  |  examples/24_microservice", "EV-002, EV-010"),

    ("ep21_pipeline_context_contracts", "T3 · Ep. 21/40", "Contratos Tipados con PipelineContext",
     "¿Un KeyError en el paso 8 te rompe el flujo por un typo?",
     "Tras integrar FastAPI (Ep. 20), hoy blindamos el esquema de datos.",
     "PipelineContext usa TypedDict y TypeValidator para validar entradas/salidas.",
     "Ep. 22/40: GenericPipeline para tipado estatico",
     ["from wpipe import PipelineContext, TypeValidator", "# Validacion de contratos sin perder flexibilidad en runtime"],
     "TypedDict PipelineContext + TypeValidator  |  wpipe", "EV-009, EV-010"),

    ("ep22_generic_pipeline_typing", "T3 · Ep. 22/40", "GenericPipeline y Type Hints Completos",
     "¿Tu IDE no autocompleta los datos que fluyen por tu pipeline?",
     "Complementando PipelineContext (Ep. 21), hoy activamos tipado generico.",
     "GenericPipeline ofrece anotaciones de tipo completas compatibles con mypy.",
     "Ep. 23/40: Monitoreo de RAM y CPU con ResourceMonitor",
     ["from wpipe import GenericPipeline", "# examples/28_type_hinting/: mypy & IDE autocompletion"],
     "GenericPipeline + Type Hints  |  examples/28_type_hinting", "EV-009, EV-010"),

    ("ep23_resource_monitor_ram_cpu", "T3 · Ep. 23/40", "Control de RAM y CPU con ResourceMonitor",
     "¿Un paso de datos te dispara la memoria hasta el OOM Killer?",
     "Con flujos tipados (Ep. 22), hoy vigilamos recursos por ejecucion.",
     "ResourceMonitor y ResourceMonitorRegistry rastrean RAM y CPU bajo demanda.",
     "Ep. 24/40: Utilidades de memoria en wpipe.ram",
     ["from wpipe import ResourceMonitor", "# Carga perezosa: cero overhead si no se activa monitoreo"],
     "ResourceMonitor  |  examples/14_resource  |  Lazy psutil", "EV-003, EV-009, EV-010"),

    ("ep24_memory_control_utils", "T3 · Ep. 24/40", "Utilidades de Memoria con wpipe.ram",
     "¿Procesas lotes grandes en Python y la memoria no baja?",
     "Cerramos Temporada 3 combinando ResourceMonitor con control de memoria.",
     "El modulo wpipe.ram exporta memory para auditar consumo en pasos pesados.",
     "Ep. 25/40 (T4): Dashboard web en tiempo real",
     ["from wpipe import memory", "# Auditoria ligera de memoria en pipelines embebidos"],
     "wpipe.ram.memory  |  Observabilidad de recursos", "EV-009"),

    # SEASON 4: Observabilidad, Dashboard & Ecosistema (Ep 25-32)
    ("ep25_realtime_fastapi_dashboard", "T4 · Ep. 25/40", "Dashboard Web Local en Tiempo Real",
     "¿Pagas un SaaS solo para ver si tus pipelines locales terminaron?",
     "Arranca Temporada 4: observabilidad local 100% propia con FastAPI.",
     "start_dashboard() levanta UI web local sobre tu SQLite WAL; 14 ejemplos.",
     "Ep. 26/40: Trazabilidad con PipelineTracker",
     ["from wpipe import start_dashboard", "# start_dashboard(db_path='pipeline.db', port=8000)"],
     "start_dashboard() FastAPI  |  14 ejemplos 12_dashboard", "EV-002, EV-009, EV-010"),

    ("ep26_pipeline_tracker_metrics", "T4 · Ep. 26/40", "Metricas y Severidad con PipelineTracker",
     "¿Sabes cuanto tarda cada paso de tu flujo en produccion?",
     "El dashboard de Ep. 25 se alimenta de PipelineTracker, Metric y Severity.",
     "Registra metricas por ejecucion y niveles de severidad sin servicios externos.",
     "Ep. 27/40: Exportacion JSON y CSV con PipelineExporter",
     ["from wpipe import PipelineTracker, Metric, Severity", "# Tracking granular almacenado en SQLite WAL"],
     "PipelineTracker + Metric + Severity  |  wpipe.tracking", "EV-009"),

    ("ep27_pipeline_exporter_json_csv", "T4 · Ep. 27/40", "Exporta Reportes a JSON y CSV",
     "¿Necesitas enviar estadisticas de ejecucion a BI o auditorias?",
     "Tras capturar metricas (Ep. 26), hoy las exportamos en un comando.",
     "PipelineExporter genera reportes JSON y CSV listos para analisis.",
     "Ep. 28/40: Alertas y Eventos Pre/Post Ejecucion",
     ["from wpipe import PipelineExporter", "# Ver examples/15_export/ para exportacion JSON y CSV"],
     "PipelineExporter JSON/CSV  |  examples/15_export", "EV-009, EV-010"),

    ("ep28_events_hooks_alerts", "T4 · Ep. 28/40", "Alertas y Hooks Pre/Post Ejecucion",
     "¿Quieres disparar alertas automaticas solo cuando una metrica cae?",
     "Con metricas exportables (Ep. 27), hoy reaccionamos en tiempo real.",
     "Soporte nativo de eventos pre/post y alertas configurables en 09_alerts y 23_events.",
     "Ep. 29/40: Configuracion declarativa en YAML",
     ["# Ver examples/09_alerts/ y examples/23_events/", "# Desacopla alertas y hooks de tus funciones @step"],
     "Alerts + Pre/Post Hooks  |  examples/09_alerts & 23_events", "EV-010"),

    ("ep29_yaml_configuration", "T4 · Ep. 29/40", "Pipelines Configurables por YAML",
     "¿Hardcodeas parametros de entorno dentro del codigo del pipeline?",
     "Tras hooks y alertas (Ep. 28), externalizamos parametros con PyYAML.",
     "examples/11_config/ incluye 9 patrones de lectura, validacion y env vars.",
     "Ep. 30/40: Composicion anidada y su overhead real",
     ["# pyyaml>=6.0.1 en core deps", "# Ver examples/11_config/08_validation_example/"],
     "PyYAML>=6.0.1  |  9 ejemplos en 11_config", "EV-002, EV-010"),

    ("ep30_nested_pipelines_tradeoffs", "T4 · Ep. 30/40", "Pipelines Anidados y Trade-Offs Reales",
     "¿Conviene anidar sub-pipelines para todo? Te enseno el benchmark.",
     "Tras YAML (Ep. 29), analizamos NestedPipelineStep con datos reales.",
     "NestedPipelineStep modulariza etapas, pero phase2_benchmarks.py mide overhead en no-ops.",
     "Ep. 31/40: Integracion de APIs y Workers Remotos",
     ["from wpipe.composition import NestedPipelineStep", "# Usa anidamiento en etapas reales, no en micro-lambdas vacias"],
     "NestedPipelineStep  |  9 ejemplos 07_nested + Benchmark", "EV-006, EV-010"),

    ("ep31_api_client_workers", "T4 · Ep. 31/40", "Registro de Workers y API Integration",
     "¿Necesitas reportar estado de ejecucion hacia una API central?",
     "WPipe incluye cliente de API y registro de workers en wpipe/api_client.",
     "Conecta ejecuciones locales con APIs externas via requests>=2.31.0.",
     "Ep. 32/40: Logging estructurado con Loguru",
     ["# wpipe/api_client + examples/03_api/", "# Reporte automatico de estado y progreso"],
     "requests>=2.31.0  |  examples/03_api", "EV-002, EV-010"),

    ("ep32_structured_logging_loguru", "T4 · Ep. 32/40", "Logs Estructurados con Loguru y Rich",
     "¿Sigues usando print() para depurar pipelines en produccion?",
     "Cerramos Temporada 4 con logging estructurado y progreso visual.",
     "new_logger() combina loguru>=0.7.0 con barras Rich cargadas bajo demanda.",
     "Ep. 33/40 (T5): WPipe vs Cron en produccion",
     ["from wpipe import new_logger", "# loguru + rich + tqdm integrados en pyproject.toml"],
     "new_logger() + Loguru + Rich  |  examples/16_log", "EV-002, EV-009, EV-010"),

    # SEASON 5: Casos Reales & Comparativas Arquitectonicas (Ep 33-40)
    ("ep33_wpipe_vs_cron", "T5 · Ep. 33/40", "WPipe vs Cron + Try/Except",
     "¿Cuando deja de ser suficiente un script de 30 lineas con cron?",
     "Arranca Temporada 5: comparativas honestas y casos reales.",
     "Cron no tiene checkpoints ni WAL; WPipe anade resiliencia en 1 pip install.",
     "Ep. 34/40: WPipe vs Apache Airflow",
     ["# Cron + try/except -> sin estado ante caida a las 3 AM", "# WPipe -> CheckpointManager + SQLite WAL <15ms"],
     "Zero-Broker vs Cron  |  pip install wpipe", "EV-004, EV-005, EV-009"),

    ("ep34_wpipe_vs_airflow", "T5 · Ep. 34/40", "WPipe vs Apache Airflow",
     "¿Necesitas Airflow entero para orquestar un microservicio Python?",
     "En Ep. 33 superamos a cron; hoy comparamos frente a Apache Airflow.",
     "Airflow brilla en batch multi-nodo; WPipe evita Postgres/Redis en single-node.",
     "Ep. 35/40: WPipe vs Celery + Redis",
     ["# Airflow -> Scheduler + Webserver + Metadata DB", "# WPipe -> Embebido en tu app Python (MIT)"],
     "Single-Node Embebido vs Multi-Nodo  |  Trade-off honesto", "EV-001, EV-002"),

    ("ep35_wpipe_vs_celery_redis", "T5 · Ep. 35/40", "WPipe vs Celery + Redis",
     "¿Pagas un servidor Redis solo para encadenar 4 pasos en Python?",
     "Tras comparar con Airflow (Ep. 34), analizamos Celery + Redis.",
     "Celery exige broker externo y carece de Condition/CheckpointManager nativos.",
     "Ep. 36/40: WPipe vs Prefect y Dagster",
     ["# Celery -> Broker Redis/RabbitMQ obligatorio", "# WPipe -> SQLite WAL + Condition + Parallel en 1 paquete"],
     "Cero Broker Externo  |  SQLite WAL Pool", "EV-002, EV-004, EV-009"),

    ("ep36_wpipe_vs_prefect_dagster", "T5 · Ep. 36/40", "WPipe vs Prefect y Dagster",
     "¿Que aporta WPipe frente a Prefect o Dagster en proyectos ligeros?",
     "Cerramos comparativas enfrentando huella operativa y modelo mental.",
     "Dashboard FastAPI 100% local sin servidor cloud ni daemon externo.",
     "Ep. 37/40: Caso real en Edge e IoT",
     ["# Prefect/Dagster -> Daemons/Cloud UI", "# WPipe -> start_dashboard() local + SQLite WAL"],
     "100% Local & Portable  |  Sin dependencia Cloud", "EV-001, EV-009"),

    ("ep37_edge_iot_use_case", "T5 · Ep. 37/40", "Caso Real: Pipelines en Edge e IoT",
     "¿Como orquestas tareas en una Raspberry Pi o nodo edge sin RAM?",
     "Aplicamos lo visto en Ep. 33-36 a hardware con recursos limitados.",
     "_LAZY_MAP difiere modulos pesados y SQLite WAL opera sin brokers externos.",
     "Ep. 38/40: Caso real en Scraping Resiliente",
     ["# Ideal en single-node/edge: cero Redis, cero Docker Compose extra", "# ResourceMonitor controla RAM/CPU por ejecucion"],
     "Edge & Embedded Ready  |  _LAZY_MAP + WAL", "EV-003, EV-004, EV-009"),

    ("ep38_resilient_scraping_etl", "T5 · Ep. 38/40", "Caso Real: Scraping y ETL Resiliente",
     "¿Te bloquean una peticion a mitad de un scraping de 10.000 URLs?",
     "Combinamos ParallelExecutor (3.9x), retries y CheckpointManager.",
     "Paralelismo I/O + reintentos con backoff + reanudacion por checkpoint.",
     "Ep. 39/40: Transparencia QA y Benchmarks",
     ["# 3.9x speedup I/O + examples/08_retry + examples/10_checkpointing", "# Reanuda sin perder progreso ni cuotas"],
     "3.9x I/O + Retries + Checkpoints  |  Verificado", "EV-006, EV-010"),

    ("ep39_transparent_qa_benchmarks", "T5 · Ep. 39/40", "QA Transparente: 109 Tests y Bug Conocido",
     "¿Por que ocultarian otros proyectos los tests que fallan? Nosotros no.",
     "En WPipe la credibilidad tecnica va primero: auditamos nuestro propio repo.",
     "109 pytest pasan; 25 fallan sin pytest-asyncio y phase2_benchmarks tiene bug en L90.",
     "Ep. 40/40: Cierre de Serie — Prueba en 10 Segundos",
     ["# pytest audit: 109 passed, 25 failed (14.99s)", "# Bug documentado EV-012 en phase2_benchmarks.py#L90"],
     "109 passed pytest  |  Transparencia Total EV-008 & EV-012", "EV-008, EV-012"),

    ("ep40_series_finale_quickstart", "T5 · Ep. 40/40", "Cierre de Serie: Prueba WPipe en 10s",
     "40 episodios de Python real: listo para reemplazar tus scripts cron?",
     "Llegamos al final de la serie WPipe v2.2.0 con todo lo necesario para empezar.",
     "pip install wpipe: licencia MIT, 30 suites de ejemplo y dashboard integrado.",
     "Serie completa en github.com/wisrovi/wpipe",
     ["# pip install wpipe", "from wpipe import Pipeline, step", "@step(name='hello')", "def hello(ctx): return {'ready': True}", "print(Pipeline(pipeline_name='go').set_steps([hello]).run({}))"],
     "pip install wpipe  |  30 Suites  |  github.com/wisrovi/wpipe", "EV-001, EV-009, EV-010"),
]


def _phonetic_es(text: str) -> str:
    """Normalize English tech acronyms and symbols so Spanish XTTS-v2 pronounces them naturally."""
    import re
    out = re.sub(r"Ep\.\s*(\d+)/40:\s*", r"En el episodio \1: ", text)
    replacements = [
        ("WPipe", "doble u pipe"),
        ("wpipe", "doble u pipe"),
        ("@step", "el decorador step"),
        ("Condition", "condición"),
        ("Background", "background"),
        ("AutoRegister", "auto register"),
        ("StepRegistry", "step registry"),
        ("auto_dict_input", "auto dict input"),
        ("object_to_dict", "object to dict"),
        ("dict_to_sns", "dict to ese ene ese"),
        ("to_obj", "to object"),
        (" + ", ", "),
        ("v2.2.0", "versión dos punto dos"),
        ("v2.1.2", "versión dos punto uno punto dos"),
        ("v2.1.3", "versión dos punto uno punto tres"),
        ("v2.1.4", "versión dos punto uno punto cuatro"),
        ("v2.1.5", "versión dos punto uno punto cinco"),
        ("SQLite", "ese cu ele ite"),
        ("FastAPI", "fast a p i"),
        ("PyYAML", "pai yamel"),
        ("TypedDict", "taip dict"),
        ("_LAZY_MAP", "lazy map"),
        ("3.9x", "tres coma nueve veces"),
        ("2.00s", "dos segundos"),
        ("0.51s", "cero coma cincuenta y un segundos"),
        ("<15ms", "menos de quince milisegundos"),
        ("~300ms", "trescientos milisegundos"),
        ("I/O-Bound", "de entrada y salida"),
        ("I/O", "de entrada y salida"),
        ("CPU-bound", "de procesador"),
        ("CPU", "procesador"),
        ("RAM", "memoria ram"),
        ("CLI", "consola"),
        ("API", "a p i"),
        ("JSON/CSV", "jaison y ce ese uve"),
        ("JSON", "jaison"),
        ("CSV", "ce ese uve"),
        ("YAML", "yamel"),
        ("pip install", "pip instal"),
        ("30", "treinta"),
        ("40", "cuarenta"),
        ("109", "ciento nueve"),
        ("25", "veinticinco"),
        ("10", "diez"),
        ("5", "cinco"),
    ]
    for k, v in replacements:
        out = out.replace(k, v)
    return out


def get_episodes() -> list[dict]:
    episodes = []
    for idx, item in enumerate(RAW_EPISODES):
        slug, ep_badge, title, hook, recap, solution, next_ep, code, metric, ev = item
        cohost = COHOSTS[idx % len(COHOSTS)]
        host = HOSTS[idx % len(HOSTS)]
        acts = [
            ("ACTO 1  |  HOOK", hook, _phonetic_es(f"¡Ojo! {hook}"), "#38bdf8", "HOST_A", cohost),
            ("ACTO 2  |  RECAP & CONTEXTO", recap, _phonetic_es(recap), "#6366f1", "HOST_A", cohost),
            ("ACTO 3  |  SOLUCIÓN & DATOS", solution, _phonetic_es(solution), "#10b981", "HOST_B", host),
            ("ACTO 4  |  PRUEBA & SIGUIENTE", f"pip install wpipe  |  {next_ep}", _phonetic_es(f"Pruébalo en diez segundos con pip install wpipe, link en el comentario fijado. {next_ep}."), "#38bdf8", "HOST_B", host),
        ]
        episodes.append({
            "num": idx + 1,
            "slug": slug,
            "ep_badge": f"Serie WPipe  |  {ep_badge}",
            "title": title,
            "cohost": cohost,
            "acts": acts,
            "code": code,
            "metric": metric,
            "evidence": ev,
        })
    return episodes
