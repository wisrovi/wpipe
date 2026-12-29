# Cómo `wpipe` eliminó `database is locked` y bajó la latencia SQLite de ~300ms a <15ms

### Por dentro del pool `RLock`, los PRAGMAs WAL y la arquitectura de commit único que mantienen rápido el tracking Python en un solo nodo sin Redis ni Postgres

Usar SQLite para registrar ejecuciones concurrentes de pipelines en Python suele terminar en un fallo clásico: `OperationalError: database is locked`.

La reacción habitual es levantar Redis + Postgres para evitar la contención de bloqueos. Para servicios single-node, despliegues en edge o flujos MLOps locales, ese coste operativo suele ser innecesario si gestionas bien el ciclo de vida de las conexiones y las transacciones en SQLite.

## 1. El Problema Técnico: Conexiones por Paso y Sobrecoste de Commit

Abrir una conexión SQLite nueva en cada paso con el modo journal `DELETE` por defecto genera dos cuellos de botella:

1. **Contención de escritura:** Hilos o pasos concurrentes chocan por el bloqueo de escritura cuando lectores y escritores coinciden.
2. **Sobrecoste por commit:** Abrir, confirmar y cerrar conexiones en cada frontera de paso añade ~300ms de latencia por ejecución.

Incluso si no usas `wpipe`, resolver la concurrencia de SQLite en Python exige alinear el pool de conexiones, el modo journal y el límite de transacciones.

## 2. Decisiones Arquitectónicas en `wpipe` (`v2.2.0`, MIT)

En `wpipe/__init__.py`, `wpipe` parchea `WSQLite` con un pool de conexiones thread-safe basado en `RLock` y aplica cuatro PRAGMAs al inicializar cada conexión:

```python
# Configuración interna del pool en wpipe/__init__.py
# Aplicada automáticamente a las conexiones SQLite del pool:
# conn.execute("PRAGMA journal_mode=WAL")
# conn.execute("PRAGMA synchronous=OFF")
# conn.execute("PRAGMA cache_size=-10000")
# conn.execute("PRAGMA busy_timeout=60000")
```

Por qué importa cada decisión:

- **`journal_mode=WAL`:** Write-Ahead Logging permite lecturas concurrentes mientras hay escrituras sin bloquear a los lectores.
- **`busy_timeout=60000`:** Concede hasta 60 segundos a escritores concurrentes para adquirir el bloqueo en lugar de fallar de inmediato con `database is locked`.
- **`cache_size=-10000`:** Reserva ~10 MB de caché de páginas en memoria para reducir lecturas a disco durante el tracking.
- **Pool `RLock` + limpieza `atexit`:** Reutiliza conexiones seguras entre hilos y registra su cierre automático al terminar el intérprete.
- **Commit único al finalizar:** Agrupa los commits de metadatos en lugar de pagar `fsync` en cada paso intermedio.

## 3. Implementación: Ejemplo Python Ejecutable

Como desarrollador o CTO evaluando `wpipe`, no tienes que configurar ninguno de estos PRAGMAs manualmente; basta con pasar `tracking_db` a `Pipeline`:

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
result = pipe.run({})
print(result)
```

## 4. Resultados Verificados

- **Reducción de latencia (`CHANGELOG v2.1.2`):** Combinar commit único al finalizar, `PRAGMA synchronous=OFF` y carga perezosa de módulos redujo la latencia de ejecución de `~300ms` a `<15ms`.
- **Cero brokers externos:** El tracking local corre sobre `SQLite` + `wsqlite>=0.1.0` sin aprovisionar Redis ni Postgres.

## 5. Trade-offs Honestos y Límites

Toda optimización de rendimiento tiene un coste:

- **Trade-off de durabilidad con `PRAGMA synchronous=OFF`:** Desactivar el `fsync` del sistema operativo en los commits desbloquea `<15ms` de latencia, pero implica que un corte eléctrico o caída abrupta del SO puede corromper el estado local no volcado.
- **Cuándo usar `wpipe`:** Ideal para servicios Python single-node, nodos edge/IoT y pipelines reanudables donde los logs de ejecución son telemetría, no libros contables financieros.
- **Cuándo usar Postgres:** Si necesitas workers distribuidos en múltiples servidores o durabilidad ACID estricta ante cortes de energía, aprovisiona PostgreSQL.

## 6. Conclusiones y Siguiente Paso

No necesitas un clúster de bases de datos solo para trazar pipelines Python en un único nodo. Combinando pooling con `RLock`, `WAL`, `busy_timeout` y commit diferido, SQLite se vuelve rápido, predecible y sin mantenimiento operativo.

Pruébalo en 10 segundos: `pip install wpipe`

¿Cómo estás evitando hoy la contención de bloqueos en SQLite en tus servicios Python?

**Recursos:**
- Código fuente y 30 suites de ejemplo (MIT): [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe)
