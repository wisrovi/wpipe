**[ES — Comentario oficial del autor]**

Al registrar pasos concurrentes de pipelines en Python sobre SQLite, abrir una conexión por paso con el modo journal `DELETE` por defecto suele terminar en `OperationalError: database is locked` y `~300ms` de sobrecoste por commit.

Para evitar levantar Redis o Postgres en despliegues single-node, parcheé `WSQLite` en `wpipe/__init__.py` (`wpipe` v2.2.0, MIT) con tres decisiones concretas:

1. **Pool thread-safe `RLock` + limpieza `atexit`:** Reutiliza conexiones entre pasos concurrentes y registra el cierre automático al terminar el intérprete.
2. **WAL + commit único (`~300ms -> <15ms` en `v2.1.2`):** Aplica `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000` y `busy_timeout=60000`, difiriendo el commit de tracking en lugar de pagar `fsync` en cada paso.
3. **Cero brokers externos:** Ejecuta el tracking local sobre `SQLite` + `wsqlite>=0.1.0` (`Python >=3.9`, MIT).

**Ejemplo mínimo ejecutable (`pip install wpipe`):**

```python
from wpipe import Pipeline, step

@step(name="extract")
def extract(ctx):
    return {"records": 1200}

@step(name="transform")
def transform(ctx):
    return {"clean_records": ctx["records"] - 5}

pipe = Pipeline(pipeline_name="wal_tracked", tracking_db="runs.db")
pipe.set_steps([extract, transform])
print(pipe.run({}))
```

**Limitaciones honestas:**
- `PRAGMA synchronous=OFF` prioriza `<15ms` frente a durabilidad ante corte eléctrico del SO: sirve para telemetría local y flujos reanudables, **no** para libros contables financieros.
- `wpipe` es intencionadamente single-node y embebido; si necesitas workers distribuidos entre servidores o ACID estricto multi-nodo, usa PostgreSQL + Celery/Airflow.

Se agradece crítica arquitectónica sobre el balance entre pool `RLock` y `synchronous=OFF`. ¿Cómo gestionas la contención de escritura en SQLite en tus herramientas Python?

GitHub (MIT, 30 suites de ejemplo): https://github.com/wisrovi/wpipe
