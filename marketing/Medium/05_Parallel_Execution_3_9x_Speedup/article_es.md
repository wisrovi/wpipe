# Cómo eliminar el boilerplate de concurrencia en Python: aceleración 3.9x en I/O y fallback seguro Proceso a Hilo

## Por qué separar las estrategias de ParallelExecutor del fallback contra PicklingError en Pipeline._execute_parallel mantiene tus pipelines rápidos y estables en producción

El multiprocesamiento en Python suele verse limpio en prototipos hasta que falla en producción con una sola excepción: `PicklingError: Can't pickle local object`.

Cuando un pipeline mezcla closures, conexiones a bases de datos, locks de hilos o generadores con ejecución basada en procesos, `ProcessPoolExecutor` aborta. Muchos equipos reaccionan volviendo a bucles secuenciales lentos o manteniendo wrappers frágiles y duplicados de `ThreadPoolExecutor` / `ProcessPoolExecutor` en cada microservicio.

Este artículo detalla la arquitectura de concurrencia en dos capas de **wpipe** (MIT, `v2.2.0`; fallback Proceso a Hilo introducido en `v2.1.4`) y sus trade-offs de ingeniería—patrones que puedes aplicar en cualquier orquestador Python.

---

## 1. El problema técnico: fragilidad de pickle frente a latencia de reloj

En Python, la concurrencia se divide en dos cuellos de botella incompatibles:
- **Cargas I/O-bound** (llamadas HTTP, consultas DB, lectura de disco) desperdician tiempo esperando sockets si se ejecutan secuencialmente. Los hilos las manejan con sobrecarga mínima.
- **Cargas CPU-bound** (cálculo numérico, preprocesado de imagen) quedan serializadas por el GIL de Python bajo hilos y requieren procesos separados—los cuales exigen que cada función y argumento sea serializable con `pickle`.

En pipelines reales, los pasos evolucionan con el tiempo. Una función pura de nivel superior termina capturando un logger, un lock o un closure, convirtiendo un `ProcessPoolExecutor` funcional en un fallo en tiempo de ejecución.

---

## 2. Decisiones arquitectónicas: dos capas complementarias

En lugar de forzar una sola abstracción a adivinarlo todo en silencio, `wpipe` separa la planificación explícita del modo de ejecución del fallback ante errores de serialización:

1. **`ParallelExecutor` (`wpipe/parallel/executor.py`):** Ofrece estrategias explícitas mediante `ExecutionMode` (`SEQUENTIAL`, `IO_BOUND`, `CPU_BOUND`) con `max_workers` configurable. El desarrollador elige la primitiva exacta por paso.
2. **`Pipeline._execute_parallel` (`wpipe/pipe/pipe.py#L804-L845`):** Al orquestar un bloque `Parallel` dentro de un `Pipeline`, verifica proactivamente si cada paso es serializable mediante `pickle.dumps`. Si un objeto no puede serializarse, cambia automáticamente a `ThreadPoolExecutor` en lugar de abortar la ejecución.

---

## 3. Implementación y código ejecutable

Puedes instalar `wpipe` y ejecutar un lote I/O-bound autocontenido con `ParallelExecutor` en menos de diez segundos:

```bash
pip install wpipe
```

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor


def io_task(data):
    time.sleep(0.5)
    return {"ok": True}


executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)

results = executor.execute({})
print(results)
```

Para flujos completos de varios pasos donde un bloque `Parallel` puede capturar closures o estado no picklable, `Pipeline._execute_parallel` gestiona el fallback `pickle.dumps -> ThreadPoolExecutor` automáticamente sin ensuciar el código de negocio.

---

## 4. Trade-offs y límites honestos de ingeniería

Todo atajo de concurrencia tiene límites claros que conviene documentar antes de pasar a producción:

- **GIL de Python en fallback CPU-bound:** Cuando `Pipeline._execute_parallel` cae a `ThreadPoolExecutor` por un objeto no picklable, el bytecode Python CPU-bound en ese paso sigue sujeto al GIL. Para lograr paralelismo CPU multinúcleo real, mantén los pasos `CPU_BOUND` como funciones picklables de nivel superior.
- **Alcance de un solo nodo:** Tanto `ParallelExecutor` como `Pipeline._execute_parallel` escalan hilos y procesos dentro de un único host; no reemplazan un planificador distribuido en clúster como Celery o Ray.

---

## 5. Resultados de benchmark verificados

El benchmark de aceleración I/O es reproducible directamente desde el repositorio en `examples/20_benchmarks/phase2_benchmarks.py`:

| Estrategia de ejecución | Carga de trabajo | Tiempo medido | Resultado |
|---|---|---|---|
| Secuencial | 4 × tareas I/O simuladas de 0.5s | `2.00s` | Línea base |
| `ParallelExecutor(max_workers=4)` (`ExecutionMode.IO_BOUND`) | 4 × tareas I/O simuladas de 0.5s | `0.51s` | **Aceleración 3.9x** |

---

## 6. Conclusiones

Separar los modos explícitos de concurrencia (`ParallelExecutor`) del fallback defensivo de serialización (`Pipeline._execute_parallel`) permite a los equipos en Python obtener aceleraciones predecibles en cargas I/O-bound eliminando caídas repentinas por `PicklingError`.

¿Cómo gestionas hoy los objetos no picklables en tus pipelines paralelos en Python?

**Recursos:**
- Código fuente, ejemplos y benchmarks reproducibles (`examples/20_benchmarks/phase2_benchmarks.py`): https://github.com/wisrovi/wpipe
