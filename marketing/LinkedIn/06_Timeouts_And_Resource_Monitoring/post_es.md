Detén tareas colgadas y picos silenciosos de RAM en workers Python con TaskTimer y ResourceMonitor en wpipe.

Una sola llamada HTTP colgada o fuga de memoria en un paso del pipeline no debería congelar tu worker durante horas—sin embargo, la mayoría de ejecutores ligeros carecen de timeouts por paso y telemetría integrada de CPU y RAM.

En wpipe (v2.2.0, MIT), los timeouts y el monitoreo de recursos vienen listos de serie sin configuración compleja:

1. Timeouts deterministas (wpipe/timeout/timeout.py): timeout_sync, timeout_async y TaskTimer lanzan PipelineTimeoutError (TimeoutError) cuando un paso supera su presupuesto.
2. ResourceMonitor con carga perezosa (wpipe/__init__.py): el módulo wpipe.resource_monitor solo se importa al acceder a él, manteniendo el arranque en cero sobrecoste hasta que mides CPU y RAM con psutil.
3. Ejemplos reproducibles: suites ejecutables en examples/14_resource y examples/22_timeouts.

Instalación en 10 segundos:
pip install wpipe

Ejemplo mínimo:

from wpipe import PipelineTimeoutError, ResourceMonitor, timeout_sync

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}

with ResourceMonitor("fetch_external") as mon:
    try:
        out = fetch_external({})
    except PipelineTimeoutError as err:
        out = {"error": str(err)}
print(out, mon.peak_ram_mb)

Trade-offs honestos:
- timeout_sync usa signal.SIGALRM y signal.alarm(int(seconds)), por lo que solo aplica timeouts en el hilo principal de sistemas Unix (los hilos secundarios lo omiten; usa timeout_async para corutinas asyncio).
- ResourceMonitor mide telemetría local del proceso mediante psutil, no cuotas distribuidas entre múltiples nodos.

Desliza la guía técnica adjunta de 7 diapositivas para ver la arquitectura, patrones y antipatrones.

¿Cómo controláis los timeouts por paso y el consumo máximo de RAM en vuestros workers Python?

Código fuente y ejemplos (MIT): https://github.com/wisrovi/wpipe

#Python #SRE #Observability #DevOps #OpenSource
