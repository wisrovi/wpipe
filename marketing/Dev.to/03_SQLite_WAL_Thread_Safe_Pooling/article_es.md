---
title: "Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms"
published: false
tags:
  - python
  - sqlite
  - opensource
  - spanish
---

Ejecutar pipelines concurrentes en Python sobre SQLite suele terminar en una excepción famosa: `OperationalError: database is locked`.

Abrir una conexión SQLite nueva por cada paso con el modo journal `DELETE` por defecto genera contención de bloqueos de escritura y `~300ms` de sobrecoste por ejecución.

## La Solución (`wpipe` v2.2.0, MIT)

En `wpipe/__init__.py`, `wpipe` parchea `WSQLite` con un pool thread-safe basado en `RLock`, limpieza automática vía `atexit`, un único commit final y cuatro PRAGMAs ajustados (`journal_mode=WAL`, `synchronous=OFF`, `cache_size=-10000`, `busy_timeout=60000`).

### Instalación

```bash
pip install wpipe
```

### Ejemplo Ejecutable

Pasa `tracking_db` a `Pipeline` sin configurar PRAGMAs manualmente:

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

## 4 Diferenciadores Arquitectónicos

1. **Reducción de latencia verificada (`CHANGELOG v2.1.2`):** Commit único al finalizar, `PRAGMA synchronous=OFF` y carga perezosa bajan la latencia de ejecución de `~300ms` a `<15ms`.
2. **Pool `RLock` thread-safe + limpieza `atexit`:** Reutiliza conexiones entre pasos concurrentes y las cierra automáticamente al salir.
3. **Cero brokers externos:** El tracking local funciona con `SQLite` + `wsqlite>=0.1.0` sin aprovisionar Redis ni Postgres.
4. **Límite honesto de durabilidad:** `PRAGMA synchronous=OFF` prioriza `<15ms` de rendimiento frente a durabilidad ante corte eléctrico del SO; ideal para telemetría single-node y flujos reanudables; usa PostgreSQL para cargas ACID distribuidas.

¿Cómo evitas la contención de bloqueos en SQLite en tus servicios Python concurrentes?

**Repositorio (MIT, 30 suites de ejemplo):** https://github.com/wisrovi/wpipe
