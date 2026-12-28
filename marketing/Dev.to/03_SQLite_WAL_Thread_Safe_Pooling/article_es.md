---
title: "Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms"
published: false
tags:
  - python
  - sqlite
  - performance
  - spanish
---

# Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms

Usar SQLite en pipelines concurrentes en Python suele terminar en una excepción famosa: OperationalError: database is locked.

```bash
pip install wpipe
```

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

### Por qué marca la diferencia
- Reducción documentada de ~300ms a <15ms desde la v2.1.2.
- Limpieza automática de conexiones registrada con atexit.
- Cero Redis o Postgres externos para registrar ejecuciones.
- Métrica verificada: `~300ms -> <15ms (v2.1.2) · PRAGMA journal_mode=WAL`

Repositorio: https://github.com/wisrovi/wpipe
