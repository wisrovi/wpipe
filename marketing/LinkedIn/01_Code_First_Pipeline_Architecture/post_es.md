Deja de pegar scripts con cron.

La mayoría de automatizaciones en Python empiezan como un script de 30 líneas y acaban en código espagueti imposible de depurar, mientras que levantar Airflow o Celery + Redis es excesivo para microservicios y servicios embebidos.

Con wpipe v2.2.0 (Python >=3.9, licencia MIT), obtienes orquestación code-first sin necesidad de un broker de mensajes externo:

• Arquitectura con carga perezosa (_LAZY_MAP difiere módulos pesados como Rich, Tqdm y Psutil hasta su uso real)
• Pool de conexiones SQLite WAL thread-safe (reducción documentada de ~300ms a <15ms en v2.1.2)
• Propagación verificada de contexto dict entre funciones @step (con CheckpointManager y bloques Condition/Parallel integrados)

Ejemplo mínimo verificado:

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

Desliza la guía técnica adjunta de 7 diapositivas para ver la arquitectura, los trade-offs reales (enfoque single-node/embebido frente a clústeres Kubernetes) y benchmarks.

¿Dónde trazas la línea entre un script con cron y un orquestador distribuido en tus servicios Python?

Pruébalo en 10 segundos: pip install wpipe
Código fuente y 30 suites de ejemplo: https://github.com/wisrovi/wpipe
Más notas de ingeniería: https://wisrovi.dev

#Python #OpenSource #ArquitecturaSoftware #DataEngineering #WisroviSuite
