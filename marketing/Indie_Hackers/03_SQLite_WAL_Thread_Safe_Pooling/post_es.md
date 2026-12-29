# Cómo bajé la latencia SQLite de ~300ms a <15ms en `wpipe` en lugar de levantar Redis + Postgres

¡Hola builders! 👋

Cuando lanzas un MVP o backend single-node en Python, registrar pasos de un flujo en SQLite suele romperse rápido: `OperationalError: database is locked` y `~300ms` de sobrecoste por commit en cada ejecución.

El consejo habitual es "aprovisiona Redis + Postgres". Para un producto en un solo servidor, pagar ese impuesto operativo —contenedores extra, backups y gestión de conexiones— frena cada entrega.

## Qué construí en `wpipe` (v2.2.0, MIT)

En `wpipe/__init__.py` parcheé `WSQLite` con un pool de conexiones thread-safe basado en `RLock`, limpieza `atexit`, commit único al finalizar y cuatro PRAGMAs ajustados (`journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, `busy_timeout=60000`). Eso redujo la latencia de ejecución de `~300ms` a `<15ms` en `v2.1.2`:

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

## Aprendizaje clave y trade-off honesto

- **Lo que funciona bien:** Tracking local sin brokers externos (`SQLite` + `wsqlite>=0.1.0`, `Python >=3.9`) y sin configuración manual de PRAGMAs.
- **Dónde se detiene:** `PRAGMA synchronous=OFF` sacrifica durabilidad ante corte eléctrico del SO a cambio de `<15ms`: perfecto para telemetría local y pipelines reanudables, **no** para libros contables financieros. Y si creces más allá de un servidor y necesitas ACID distribuido, Postgres sigue siendo la elección correcta.

Pruébalo en 10s: `pip install wpipe`

¿Cómo gestionáis el tracking de ejecuciones en vuestros proyectos Python sin sobredimensionar la base de datos?

Repo (MIT, 30 suites de ejemplo): https://github.com/wisrovi/wpipe
