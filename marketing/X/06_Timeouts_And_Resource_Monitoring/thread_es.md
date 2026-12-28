🧵 1/3 Detén tareas colgadas y picos de RAM: TaskTimer y ResourceMonitor en wpipe

Una sola llamada HTTP colgada o fuga de RAM en un paso no debería congelar tu worker durante 6 horas.

---
2/3 wpipe incluye timeout_sync, timeout_async, TaskTimer y ResourceMonitor listos para usar.

```python
from wpipe import timeout_sync, ResourceMonitor, PipelineTimeoutError

@timeout_sync(seconds=5)
def fetch_external(ctx):
    return {"status": "ok"}
```

---
3/3 Código abierto MIT · timeout_sync / timeout_async / ResourceMonitor
⭐ https://github.com/wisrovi/wpipe
📦 pip install wpipe

#Python #SRE #Observability #DevOps #WisroviSuite
