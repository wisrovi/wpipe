# Condition, For, Parallel y Background: 4 bloques componibles en wpipe

## Inmersión Arquitectónica

Los flujos reales nunca son solo A -> B -> C; se ramifican, iteran, paralelizan y lanzan tareas en segundo plano.

### El Dilema de Ingeniería
Mezclar árboles if/else y threads manuales dentro de la lógica de negocio hace que el flujo sea imposible de testear.

### Plano de Implementación
wpipe exporta bloques de control componibles (Condition, For, Parallel, Background) directamente desde el paquete principal.

```python
from wpipe import Pipeline, Condition, Parallel, step

@step(name="score")
def score(ctx):
    return {"score": 0.92}

pipe = Pipeline(pipeline_name="control_flow")
pipe.set_steps([
    score,
    Condition("score > 0.8", true_steps=[], false_steps=[]),
])
```

### Trade-offs y Límites
Los bucles complejos deben usar límites explícitos en For para evitar iteraciones infinitas.

### Conclusiones Clave
1. Condition enruta ramas dinámicamente según expresiones del contexto.
2. For ofrece bucles acotados con validación explícita de parada.
3. Background ejecuta tareas fire-and-forget sin bloquear el flujo principal.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
