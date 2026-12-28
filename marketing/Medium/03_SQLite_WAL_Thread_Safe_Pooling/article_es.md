# Cómo wpipe eliminó 'database is locked' y bajó la latencia SQLite de ~300ms a <15ms

## Inmersión Arquitectónica

Usar SQLite en pipelines concurrentes en Python suele terminar en una excepción famosa: OperationalError: database is locked.

### El Dilema de Ingeniería
Abrir conexiones por cada paso con el modo journal por defecto genera contención de bloqueos y ~300ms de sobrecoste.

### Plano de Implementación
wpipe incorpora un pool thread-safe con RLock, PRAGMA journal_mode=WAL, synchronous=OFF, busy_timeout=60000 y commit único al finalizar.

```python
# Inside wpipe/__init__.py connection pool
conn.execute("PRAGMA journal_mode=WAL")
conn.execute("PRAGMA synchronous=OFF")
conn.execute("PRAGMA cache_size=-10000")
conn.execute("PRAGMA busy_timeout=60000")
```

### Trade-offs y Límites
PRAGMA synchronous=OFF prioriza velocidad frente a durabilidad ante corte eléctrico; ideal para tracking local y flujos reanudables.

### Conclusiones Clave
1. Reducción documentada de ~300ms a <15ms desde la v2.1.2.
2. Limpieza automática de conexiones registrada con atexit.
3. Cero Redis o Postgres externos para registrar ejecuciones.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
