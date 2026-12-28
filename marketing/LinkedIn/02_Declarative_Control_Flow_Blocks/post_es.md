Los flujos reales nunca son solo A -> B -> C.

Se ramifican, iteran, se ejecutan en paralelo y lanzan tareas en segundo plano—y mezclar árboles if/else o threads manuales dentro de tu lógica de negocio hace que los pipelines sean imposibles de testear o inspeccionar.

En wpipe v2.2.0 (Python >=3.9, licencia MIT), 4 bloques componibles de flujo de control se exportan directamente desde el paquete principal:

• Condition: enruta ramas dinámicamente con expresiones Python sobre el contexto (branch_true / branch_false)
• For: bucles acotados con validación explícita de parada
• Parallel: ejecución concurrente I/O o CPU con fallback automático Proceso a Hilo (v2.1.4)
• Background: tareas fire-and-forget sin bloquear el pipeline principal

Ejemplo mínimo verificado:

from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx): return {"score": 0.92}

@step(name="approve")
def approve(ctx): return {"decision": "approved"}

@step(name="reject")
def reject(ctx): return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}

Desliza la guía técnica adjunta de 7 diapositivas para ver los diagramas de flujo, los trade-offs (usar bucles For acotados y enfoque single-node/embebido frente a clústeres Kubernetes) y 30 suites de ejemplo.

¿Cómo mantienes testeables las ramificaciones y tareas en segundo plano en tus pipelines Python?

Pruébalo en 10 segundos: pip install wpipe
Código fuente y ejemplos: https://github.com/wisrovi/wpipe
Más notas de ingeniería: https://wisrovi.dev

#Python #WorkflowAutomation #ArquitecturaSoftware #CleanCode #WisroviSuite
