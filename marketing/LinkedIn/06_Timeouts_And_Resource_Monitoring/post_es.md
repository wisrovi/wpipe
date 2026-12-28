# Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe

Una sola llamada HTTP colgada o fuga de RAM en un paso no debería congelar tu worker durante 6 horas.

La mayoría de ejecutores ligeros carecen de timeouts por paso y telemetría de RAM/CPU integrada. wpipe incluye timeout_sync, timeout_async, TaskTimer y ResourceMonitor listos para usar.

Capacidades verificadas (Día 06):
- Excepción dedicada PipelineTimeoutError para manejo determinista.
- Métricas psutil con carga perezosa: cero sobrecoste si no se usan.
- Ejemplos en examples/14_resource y examples/22_timeouts.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #SRE #Observability #DevOps #WisroviSuite
