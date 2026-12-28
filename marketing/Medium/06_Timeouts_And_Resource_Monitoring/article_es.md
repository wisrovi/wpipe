# Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe

## Inmersión Arquitectónica

Una sola llamada HTTP colgada o fuga de RAM en un paso no debería congelar tu worker durante 6 horas.

### El Dilema de Ingeniería
La mayoría de ejecutores ligeros carecen de timeouts por paso y telemetría de RAM/CPU integrada.

### Plano de Implementación
wpipe incluye timeout_sync, timeout_async, TaskTimer y ResourceMonitor listos para usar.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

### Trade-offs y Límites
ResourceMonitor depende de la disponibilidad de telemetría del sistema.

### Conclusiones Clave
1. Excepción dedicada PipelineTimeoutError para manejo determinista.
2. Métricas psutil con carga perezosa: cero sobrecoste si no se usan.
3. Ejemplos en examples/14_resource y examples/22_timeouts.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
