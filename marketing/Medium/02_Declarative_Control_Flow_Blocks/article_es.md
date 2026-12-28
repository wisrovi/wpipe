# Condition, For, Parallel y Background: 4 Bloques Componibles de Flujo en WPipe

## Inmersión Arquitectónica: Separar la Topología del Flujo de la Lógica de Negocio

Los flujos reales en Python nunca son solo `A -> B -> C`. Se ramifican según métricas en tiempo de ejecución, iteran sobre lotes, paralelizan llamadas I/O y lanzan notificaciones en segundo plano. Cuando mezclas árboles `if/else` anidados, bucles `while` y llamadas manuales a `threading.Thread` dentro de tus funciones de negocio, el pipeline se vuelve imposible de testear, trazar o reutilizar.

---

### 1. El Dilema de Ingeniería: Lógica Espagueti vs. YAML Pesado
Mezclar el control de flujo dentro de los pasos acopla *qué* calcula un paso con *cuándo* debe ejecutarse. Por otro lado, migrar a orquestadores basados en YAML/DSL o clústeres de Airflow/Celery añade un impuesto operativo innecesario cuando tu flujo vive dentro de un microservicio o un nodo edge.

```text
[if/else + threads manuales] -> Pasos imposibles de testear
[DAG externo / Clúster]      -> Topología limpia, pero exige Redis/Postgres
[Bloques WPipe v2.2.0]       -> Condition/For/Parallel/Background en Python
```

---

### 2. Las 4 Primitivas Componibles de Control de Flujo
En `wpipe v2.2.0` (`Python >=3.9`, licencia MIT), cuatro bloques declarativos se exportan directamente desde el paquete principal (`wpipe/__init__.py`) y viven en `wpipe/pipe/components/logic_blocks.py`:

1. **`Condition(expression, branch_true, branch_false)`:** Evalúa una expresión Python sobre el diccionario de contexto y enruta la ejecución hacia `branch_true` o `branch_false`.
2. **`For`:** Ejecuta iteraciones acotadas con validación explícita de parada, manteniendo la lógica de bucle separada de cada paso.
3. **`Parallel` y `ParallelExecutor`:** Ejecuta pasos de forma concurrente (`ExecutionMode.IO_BOUND` o `CPU_BOUND`), con fallback automático de Procesos a Hilos en la `v2.1.4` cuando el contexto incluye objetos no serializables (locks o generadores).
4. **`Background`:** Lanza tareas *fire-and-forget* sin bloquear la ruta principal de ejecución del pipeline.

Los cuatro bloques se integran con el pool SQLite WAL protegido con `RLock` (`~300ms` a `<15ms` en `v2.1.2`) y los `30` símbolos con carga diferida (`_LAZY_MAP`).

---

### 3. Plano de Implementación: Ramificación y Paralelismo `3.9x` Verificado
Pipeline ejecutable verificado usando `Condition` con `branch_true` y `branch_false`:

```python
from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

@step(name="approve")
def approve(ctx):
    return {"decision": "approved"}

@step(name="reject")
def reject(ctx):
    return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
print(res)
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}
```

Para paralelismo I/O-bound, `ParallelExecutor` (`examples/20_benchmarks/phase2_benchmarks.py`) logró una **aceleración verificada de 3.9x** (`2.00s` secuencial frente a `0.51s` paralelo en cuatro tareas de `0.5s`):

```python
import time
from wpipe.parallel import ExecutionMode, ParallelExecutor

def io_task(ctx):
    time.sleep(0.5)
    return {}

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

---

### 4. Trade-Offs y Guardarraíles Operativos
- **Bucles `For` Acotados:** Configura siempre condiciones explícitas de parada en `For` para evitar iteraciones descontroladas en producción.
- **Fallback Proceso a Hilo y el GIL:** Aunque la `v2.1.4` evita caídas por `Can't pickle` pasando a hilos, las cargas CPU-bound no serializables siguen sujetas al GIL de Python.
- **Enfoque Single-Node / Embebido:** WPipe está pensado para microservicios, servicios embebidos y nodos edge—no para scheduling multi-clúster en Kubernetes—y `PRAGMA synchronous=OFF` prioriza `<15ms` de velocidad frente a sincronización en disco ante corte eléctrico.

---

### 5. Conclusiones Clave
1. **Pasos Testeables:** Mantén tus funciones `@step` enfocadas en lógica pura mientras `Condition`, `For`, `Parallel` y `Background` gobiernan la topología.
2. **Cero Broker Externo:** Instala en un comando (`pip install wpipe`) con persistencia local SQLite WAL.
3. **30 Suites de Ejemplo:** Explora `examples/05_conditions`, `examples/17_parallel` y `examples/21_for` en el repositorio.

---

**¿Cómo mantienes testeables las ramificaciones y tareas en segundo plano en tus pipelines Python?** Comparte tu enfoque en las respuestas.

**Prueba WPipe en 10 segundos (`pip install wpipe`) y explora el código fuente:** [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) *(Autor: [wisrovi.dev](https://wisrovi.dev))*
