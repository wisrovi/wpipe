# Timeouts deterministas por paso y telemetría perezosa de recursos en workers Python

## Cómo wpipe separa timeouts por señal, timeouts asyncio y monitoreo psutil con importación diferida sin inflar tu stack

Una sola petición HTTP colgada o una fuga gradual de memoria en un paso del pipeline puede bloquear un worker Python durante horas—o provocar un OOM kill del sistema operativo sin trazabilidad por paso.

La mayoría de ejecutores ligeros obligan a elegir entre wrappers frágiles de `signal` hechos a mano o importar stacks pesados de telemetría distribuida para un servicio en un solo nodo.

En **wpipe** (`v2.2.0`, licencia MIT), los timeouts por paso y el monitoreo de recursos vienen integrados manteniendo mínimo el sobrecoste de arranque.

---

## 1. Decisiones arquitectónicas

1. **Primitivas deterministas de timeout (`wpipe/timeout/timeout.py`):** `timeout_sync`, `timeout_async` y `TaskTimer` lanzan `PipelineTimeoutError` (`wpipe.timeout.timeout.TimeoutError`) cuando un paso supera su presupuesto de tiempo, permitiendo manejar timeouts de forma determinista sin capturar `Exception` genéricas.
2. **Carga diferida del módulo (`wpipe/__init__.py` `_LAZY_MAP`):** `ResourceMonitor` vive en `wpipe.resource_monitor.monitor` (que importa `psutil` en cabecera). Al diferir la importación de `wpipe.resource_monitor` mediante `_LAZY_MAP`, los pipelines que no usan `ResourceMonitor` pagan cero coste de importación.
3. **Suites ejecutables de referencia:** El repositorio incluye ejemplos listos en `examples/14_resource` y `examples/22_timeouts`.

---

## 2. Implementación y ejemplo ejecutable

```bash
pip install wpipe
```

```python
from wpipe import PipelineTimeoutError, ResourceMonitor, timeout_sync

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}

with ResourceMonitor("fetch_external") as mon:
    try:
        result = fetch_external({})
    except PipelineTimeoutError as err:
        result = {"error": str(err)}

print("Resultado:", result, "RAM pico (MB):", mon.peak_ram_mb)
```

---

## 3. Trade-offs honestos y límites de ingeniería

- **Restricción POSIX al hilo principal (`wpipe/timeout/timeout.py#L40-L56`):** `timeout_sync` utiliza `signal.signal(signal.SIGALRM, ...)` y `signal.alarm(int(seconds))`. Si se ejecuta fuera del hilo principal (como dentro de hilos worker), devuelve el resultado sin aplicar timeout por señal. Usa `timeout_async` para corutinas `asyncio`.
- **Telemetría de proceso en un solo host:** `ResourceMonitor` muestrea CPU y memoria RSS del proceso local vía `psutil`, pensado para workers en un nodo y no para cuotas distribuidas en clúster.

---

## 4. Conclusiones

Separar el manejo explícito de `PipelineTimeoutError` de la telemetría con carga diferida en `ResourceMonitor` mantiene observables y resilientes tus workers Python sin requerir Redis, Celery ni agentes externos.

¿Cómo aplicáis timeouts por paso y límites de RAM pico en vuestros pipelines Python de un solo nodo?

**Recursos:**
- Código fuente, `examples/14_resource` y `examples/22_timeouts` (MIT): https://github.com/wisrovi/wpipe
