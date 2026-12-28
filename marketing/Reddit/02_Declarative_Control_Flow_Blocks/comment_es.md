**[ES — Comentario oficial del autor]**

Para la comunidad hispanohablante: en **wpipe** (`Python >=3.9`, licencia MIT) separamos el control de flujo de las funciones de negocio mediante cuatro bloques componibles exportados en el paquete principal (`wpipe/pipe/components/logic_blocks.py`):

1. **`Condition(expression, branch_true, branch_false)`:** Enruta ramas dinámicamente evaluando expresiones sobre el contexto.
2. **`For`:** Bucles acotados con validación explícita de parada (`examples/21_for/`).
3. **`Parallel` y `ParallelExecutor`:** Ejecución concurrente (`3.9x` de aceleración I/O `2.00s -> 0.51s` en `examples/20_benchmarks/phase2_benchmarks.py`) con fallback automático Proceso a Hilo en `v2.1.4`.
4. **`Background`:** Tareas *fire-and-forget* sin bloquear el pipeline principal.

Ejemplo mínimo verificado (`pip install wpipe`):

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

**Limitaciones y trade-offs honestos:**
- Acompaña siempre los bucles `For` con condiciones explícitas de parada.
- El fallback Proceso a Hilo (`v2.1.4`) evita caídas por `Can't pickle`, pero cargas CPU no serializables quedan sujetas al GIL de Python.
- Enfoque single-node/embebido, no pensado para scheduling multi-clúster en Kubernetes.

¿Cómo mantenéis testeables las ramificaciones y tareas en segundo plano en Python? Críticas bienvenidas: https://github.com/wisrovi/wpipe
