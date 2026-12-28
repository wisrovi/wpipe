# Cómo evité levantar Redis y Airflow en mis MVPs Python con pipelines code-first

¡Hola builders! 👋

Al lanzar un MVP, un proyecto personal o un microservicio FastAPI, casi todas las automatizaciones en Python empiezan como un script de 30 líneas con `cron` y acaban en código espagueti frágil—mientras que levantar Apache Airflow o Celery + Redis añade todo un clúster de infraestructura que hay que pagar y mantener.

Construí **wpipe** (`v2.2.0`, `Python >=3.9`, licencia MIT) para mantener la orquestación de flujos dentro de tu propia app Python sin ningún broker de mensajes externo:

- **Pool SQLite WAL local (`<15ms` de overhead en `v2.1.2`):** Conexiones thread-safe con `RLock`, `PRAGMA journal_mode=WAL` y `synchronous=OFF`—cero Redis o Postgres para guardar el estado de ejecución.
- **Arranque rápido (`_LAZY_MAP`):** 30 símbolos del paquete principal se cargan bajo demanda vía `__getattr__`, difiriendo `Rich`, `Tqdm` y `Psutil` hasta que se utilizan.
- **Paralelismo integrado:** En `examples/20_benchmarks/phase2_benchmarks.py`, `ParallelExecutor` (`max_workers=4`) midió `3.9x` de aceleración I/O (`2.00s` -> `0.51s`).

Ejemplo mínimo ejecutable (`pip install wpipe`):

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

**Lo que aprendí y límites honestos:** Mantenerlo en enfoque single-node/embebido (no es un scheduler multi-clúster para Kubernetes) y priorizar velocidad local (`<15ms` con `PRAGMA synchronous=OFF`) frente a sincronización en disco ante corte eléctrico mantiene los MVPs simples sin caer en *over-engineering*.

¿Cómo gestionáis los flujos en segundo plano y ETLs ligeros en vuestros proyectos?

Repo (MIT, 30 suites de ejemplo): https://github.com/wisrovi/wpipe
