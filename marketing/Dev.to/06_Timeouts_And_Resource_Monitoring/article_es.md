---
title: "Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe"
published: false
tags:
  - python
  - sre
  - observability
  - spanish
---

# Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe

Una sola llamada HTTP colgada o fuga de RAM en un paso no debería congelar tu worker durante 6 horas.

```bash
pip install wpipe
```

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

### Por qué marca la diferencia
- Excepción dedicada PipelineTimeoutError para manejo determinista.
- Métricas psutil con carga perezosa: cero sobrecoste si no se usan.
- Ejemplos en examples/14_resource y examples/22_timeouts.
- Métrica verificada: `timeout_sync / timeout_async / ResourceMonitor`

Repositorio: https://github.com/wisrovi/wpipe
