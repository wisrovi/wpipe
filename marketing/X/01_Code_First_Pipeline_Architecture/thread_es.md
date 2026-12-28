🧵 1/3 Deja de pegar scripts con cron.

Muchas automatizaciones en Python empiezan con 30 líneas y acaban en espagueti—y Airflow o Celery + Redis sobran para microservicios y nodos edge.

WPipe v2.2.0: orquestación code-first sin broker externo. 👇

---
2/3 Pool SQLite WAL (<15ms en v2.1.2) + 30 símbolos _LAZY_MAP:

from wpipe import Pipeline, step
@step(name="extract")
def extract(c): return {"items": [1, 2, 3]}
Pipeline(pipeline_name="etl").set_steps([extract]).run({})
# {'_pipeline_start_time': '...', 'items': [1, 2, 3]}

---
3/3 MIT · Python >=3.9 · Enfoque single-node (no clústeres K8s).

¿Dónde trazas la línea entre cron y un orquestador completo?

Prueba en 10s: pip install wpipe
⭐ https://github.com/wisrovi/wpipe

#Python #OpenSource #WisroviSuite
